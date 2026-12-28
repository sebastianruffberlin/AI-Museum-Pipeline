#!/usr/bin/env python3
"""ENT_04A_GL03 — two GLiNER competitors; private, CPU-only, frozen TOP10."""
import argparse
import csv
import hashlib
import importlib.metadata
import json
import math
import os
import re
import shutil
import sys
import time
import warnings
from collections import Counter
from pathlib import Path
from schema import FIELDS, LABELS, EN, EN_DESC

SOURCE_SHA = '9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add'
MODELS = {
    'sauerkraut': ('VAGOsolutions/SauerkrautLM-GLiNEREL-314m', '9424e1eb432625b356ec73ea701c5d2b31cbc162'),
    'relex': ('knowledgator/gliner-relex-multi-v1.0', 'e990d9ba6f471b846f7d78bf7e4b4dab11761ada'),
}
# Alternative label text, same IDs and semantics; no examples from TOP10.
SPECIFIC = dict(zip(['named person', 'named organization or institution', 'named company',
    'named geographic place', 'named street or square', 'street address with house number',
    'named building or monument', 'specific historical event', 'named organized event',
    'date or time period', 'title of a work or publication', 'named product or object',
    'commercial brand or trade name'], EN.values()))
VARIANTS = {'en_labels': (EN, list(EN), 128, ('field','context')),
            'de_labels': (LABELS, list(LABELS), 128, ('context',)),
            'en_specific': (SPECIFIC, list(SPECIFIC), 128, ('context',)),
            'en_desc_short': (EN, EN_DESC, 64, ('context',)),
            'en_labels_short': (EN, list(EN), 64, ('context',)),
            'en_labels_long': (EN, list(EN), 256, ('context',))}
THRESHOLDS = (0.3,0.4,0.5,0.6,0.7,0.8,0.9)
FLOOR = THRESHOLDS[0]


def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()


def read_source(source):
    if sha(source)!=SOURCE_SHA: raise ValueError('TOP10 SHA256 mismatch; refusing substitute corpus')
    rows=json.loads(source.read_text(encoding='utf-8'))
    if not isinstance(rows,list) or len(rows)!=10 or len({o['inv_nr'] for o in rows})!=10:
        raise ValueError('Expected ten unique inventory IDs')
    if any(not isinstance(o[k],str) for o in rows for k in FIELDS):
        raise ValueError('Source field types differ from GL02')
    return rows


def inputs(obj,arm):
    usable=[(k,obj[k]) for k in FIELDS if obj[k] and any(c.isalnum() for c in obj[k])]
    if arm=='field':
        for k,v in usable: yield v,[(k,0,len(v))]
    elif arm=='context':
        text,mapping='',[]
        for k,v in usable:
            text+='\n'+k.replace('_',' ')+': '
            start=len(text); text+=v; mapping.append((k,start,len(text)))
        yield text,mapping
    else: raise ValueError('Unknown arm')


def windows(text,size):
    """Reversible whitespace windows. Same nominal 128/32 or 64/16 as GL02."""
    words=list(re.finditer(r'\S+',text)); step=size-size//4
    for i in range(0,len(words),step):
        last=min(i+size,len(words)); a=words[i].start(); b=words[last-1].end()
        yield a,text[a:b]
        if last==len(words): break


def normalize_hits(text,offset,window,hits,mapping,labelmap):
    keep,drop=[],[]
    if not isinstance(hits,list): raise TypeError('Expected list of entity objects')
    for hit in hits:
        a,b=hit['start'],hit['end']; label=hit['label']; score=float(hit['score'])
        if (type(a) is not int or type(b) is not int or not 0<=a<b<=len(window)
            or window[a:b]!=hit['text'] or not math.isfinite(score) or not 0<=score<=1):
            raise ValueError('Invalid native offsets or confidence (no silent repair)')
        if label not in labelmap: raise ValueError('Unexpected label: '+str(label))
        a+=offset; b+=offset
        if text[a:b]!=hit['text']: raise ValueError('Offset remapping failed')
        rec=dict(type=labelmap[label],text=hit['text'],confidence=score)
        for field,start,end in mapping:
            if start<=a<b<=end:
                keep.append(dict(rec,field=field,start=a-start,end=b-start)); break
        else: drop.append(dict(rec,input_start=a,input_end=b))
    return keep,drop


def extract(adapter,text,mapping,labelmap,schema,size):
    unique={}; rejected=[]; nw=0
    for start,window in windows(text,size):
        hits=adapter(window,schema); nw+=1
        kept,disc=normalize_hits(text,start,window,hits,mapping,labelmap)
        rejected.extend(disc)
        for h in kept:
            k=(h['field'],h['type'],h['start'],h['end'])
            if k not in unique or h['confidence']>unique[k]['confidence']: unique[k]=h
    return list(unique.values()),rejected,nw


def make_adapter(name,local):
    if name=='sauerkraut':
        from glinerel_fast import GLiNERel
        model=GLiNERel.from_pretrained(str(local),device='cpu',precision='fp32',threads=1)
        def call(text,schema):
            if not isinstance(schema,list): raise TypeError('GLiNEREL supports labels, not type descriptions')
            result=model.extract(text,entities=schema,relations=[],entity_threshold=FLOOR,
                                 batch_size=1,trim_punctuation=True,merge_mentions=False)
            if result.get('relations'): raise RuntimeError('Unexpected relations')
            return result['entities']
    else:
        from gliner import GLiNER
        model=GLiNER.from_pretrained(str(local),map_location='cpu',local_files_only=True)
        model.to('cpu'); model.eval()
        def call(text,schema):
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always')
                result=model.inference(texts=[text],labels=schema,relations=[],threshold=FLOOR,
                    return_relations=False,flat_ner=False,multi_label=True,batch_size=1)
            if any(re.search(r'truncat|sequence length.*long',str(w.message),re.I) for w in caught):
                raise RuntimeError('Model reported truncation; no partial inference accepted')
            if not isinstance(result,list) or len(result)!=1 or not isinstance(result[0],list):
                raise TypeError('Unexpected entity-only result shape')
            return result[0]
    return call


def atomic_json(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    tmp.replace(path)


def meta_for(name,revision,local):
    cfg=local/('config.json' if name=='sauerkraut' else 'gliner_config.json')
    weights=local/'model.safetensors'
    if not weights.is_file() or not cfg.is_file(): raise RuntimeError('Incomplete checkpoint')
    packages={}
    for p in ['torch','gliner','glinerel-fast','transformers','huggingface_hub','tokenizers','safetensors']:
        try: packages[p]=importlib.metadata.version(p)
        except importlib.metadata.PackageNotFoundError: pass
    return dict(model=MODELS[name][0],revision=revision,source_sha256=SOURCE_SHA,
        script_sha256=sha(Path(__file__)),schema_sha256=sha(Path(__file__).with_name('schema.py')),
        checkpoint_sha256=sha(weights),checkpoint_config=json.loads(cfg.read_text()),packages=packages,
        fields=FIELDS,threshold_floor=FLOOR,threshold_sweep=THRESHOLDS,threads=1,precision='fp32',
        chunking='whitespace 128/32, 64/16 or 256/64; native boundaries/decoding may differ',
        variants={k:VARIANTS[k] for k in variants(name)},overlap='relex flat_ner=False multi_label=True; sauerkraut native decoder',
        model_native_punctuation='sauerkraut trim_punctuation=True; relex native')


def variants(name):
    return ['en_labels','de_labels','en_specific','en_labels_short']+(['en_desc_short'] if name=='relex' else ['en_labels_long'])


def write_jsonl(path,records):
    with path.open('w',encoding='utf-8') as f:
        for row in records: f.write(json.dumps(row,ensure_ascii=False)+'\n')


def key(hit): return (hit['obj'],hit['field'],hit['type'],hit['start'],hit['end'])


def metrics(p,r):
    tp=len(p&r); precision=tp/len(p) if p else 0; recall=tp/len(r) if r else 0
    return dict(predictions=len(p),reference=len(r),exact_matches=tp,precision=precision,recall=recall,
                f1=2*tp/(len(p)+len(r)) if p or r else None)


def summarize(out,name):
    pred=[]; disc=[]; sums={}; sweeps=[]
    for v in variants(name):
        sums[v]={}
        for arm in VARIANTS[v][3]:
            paths=[out/'checkpoints'/v/arm/f'{i:02}.json' for i in range(1,11)]
            if not all(p.is_file() for p in paths): raise RuntimeError(f'Incomplete {v}/{arm}')
            blobs=[json.loads(p.read_text()) for p in paths]
            hits=[h for b in blobs for h in b['predictions']]; drops=[h for b in blobs for h in b['discarded']]
            pred.extend(hits); disc.extend(drops)
            counts=Counter(h['type'] for h in hits)
            sums[v][arm]=dict(calls=sum(b['calls'] for b in blobs),windows=sum(b['windows'] for b in blobs),
              mentions=len(hits),by_type=dict(counts),outside_fields=len(drops),seconds=round(sum(b['seconds'] for b in blobs),2),objects=10)
            for t in THRESHOLDS:
                counts=Counter(h['type'] for h in hits if h['confidence']>=t)
                for k in ['ALL',*EN.values()]:
                    sweeps.append(dict(variant=v,arm=arm,threshold=t,type=k,mentions=sum(counts.values()) if k=='ALL' else counts[k]))
    write_jsonl(out/'predictions.jsonl',pred); write_jsonl(out/'discarded.jsonl',disc)
    atomic_json(out/'summary.json',sums)
    with (out/'threshold_sweep.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(sweeps[0])); w.writeheader(); w.writerows(sweeps)
    return sums


def download(name,cache):
    from huggingface_hub import snapshot_download
    model,revision=MODELS[name]
    if shutil.disk_usage(cache).free<2300*2**20: raise RuntimeError('Less than 2300 MiB free in model cache')
    local=Path(snapshot_download(model,revision=revision,cache_dir=str(cache),
        allow_patterns=['*.json','*.model','model.safetensors','encoder_config/*','LICENSE']))
    if local.name!=revision: raise RuntimeError('Snapshot revision mismatch')
    return local


def run(args):
    rows=read_source(args.source); name=args.model; out=args.out
    out.mkdir(parents=True,exist_ok=True); args.cache.mkdir(parents=True,exist_ok=True)
    import torch
    torch.set_num_threads(1); torch.set_num_interop_threads(1)
    if torch.version.cuda is not None: raise RuntimeError('CPU-only PyTorch required')
    local=download(name,args.cache)
    # No external model requests from inference; all source data remains local.
    os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
    meta=meta_for(name,MODELS[name][1],local)
    if (out/'run.json').exists():
        if json.loads((out/'run.json').read_text())!=json.loads(json.dumps(meta)):
            raise RuntimeError('Cannot resume: model/config/code/dependency mismatch')
    else: atomic_json(out/'run.json',meta)
    adapter=make_adapter(name,local)
    smoke='Die Fotografin Maria Beispiel besuchte 1929 das Rathaus in Hamburg.'
    for v in variants(name):
        labelmap,schema,size,arms=VARIANTS[v]
        with torch.inference_mode():
            h,_,_=extract(adapter,smoke,[('smoke',0,len(smoke))],labelmap,schema,size)
        if not h: raise RuntimeError('Empty smoke test '+v)
        print('SMOKE',name,v,len(h),flush=True)
        for arm in arms:
            for i,obj in enumerate(rows,1):
                dest=out/'checkpoints'/v/arm/f'{i:02}.json'
                if dest.exists(): continue
                began=time.monotonic(); unique={}; drops=[]; calls=nw=0
                for text,mapping in inputs(obj,arm):
                    with torch.inference_mode():
                        kept,disc,n=extract(adapter,text,mapping,labelmap,schema,size)
                    calls+=1; nw+=n
                    for hit in kept:
                        if obj[hit['field']][hit['start']:hit['end']]!=hit['text']: raise ValueError('Field offsets invalid')
                        k=(hit['field'],hit['type'],hit['start'],hit['end'])
                        if k not in unique or hit['confidence']>unique[k]['confidence']: unique[k]=hit
                    drops.extend(disc)
                prefix=dict(obj=obj['inv_nr'],arm=arm,variant=v)
                atomic_json(dest,dict(predictions=[dict(prefix,**h) for h in unique.values()],
                    discarded=[dict(prefix,**h) for h in drops],calls=calls,windows=nw,seconds=time.monotonic()-began))
                print('PROGRESS',name,v,arm,f'{i}/10',len(unique),flush=True)
    summarize(out,name); atomic_json(out/'COMPLETE.json',dict(status='COMPLETE',model=name,objects=10))


def compare(root,reference=None,source=None):
    datasets={}
    for name in MODELS:
        p=root/name/'predictions.jsonl'
        if (root/name/'COMPLETE.json').is_file() and p.is_file():
            datasets[name]=[json.loads(line) for line in p.read_text().splitlines() if line.strip()]
    report={'note':'Exact span/type agreement, not human-validated F1. Threshold sweep is post-filtered native output.', 'complete_models':list(datasets),'pairwise':[]}
    if len(datasets)==2:
        for arm in ['field','context']:
            for t in THRESHOLDS:
                def select(name,typ): return {key(h) for h in datasets[name] if h['variant']=='en_labels' and h['arm']==arm and h['confidence']>=t and (typ=='ALL' or h['type']==typ)}
                for typ in ['ALL',*EN.values()]:
                    report['pairwise'].append(dict(arm=arm,threshold=t,type=typ,**metrics(select('sauerkraut',typ),select('relex',typ))))
    if reference:
        if source is None: raise ValueError('Reference comparison requires the frozen source')
        corpus={o['inv_nr']:o for o in read_source(source)}
        ref=[json.loads(l) for l in reference.read_text().splitlines() if l.strip()]
        for h in ref:
            if h['obj'] not in corpus or h['field'] not in FIELDS or not 0<=h['start']<h['end']<=len(corpus[h['obj']][h['field']]):
                raise ValueError('Reference does not map to the frozen source')
            if 'text' in h and corpus[h['obj']][h['field']][h['start']:h['end']]!=h['text']:
                raise ValueError('Reference text/offset mismatch')
        # Reference must use exactly same field offsets/type IDs and obj; not raw text guessed.
        rows={key(h) for h in ref}
        if len(rows)!=len(ref) or not rows or any(k[2] not in EN.values() for k in rows): raise ValueError('Invalid reference records')
        report['reference_sha256']=sha(reference); report['reference_comparison']=[]
        for name,hits in datasets.items():
            for v in variants(name):
                for arm in VARIANTS[v][3]:
                    for t in THRESHOLDS:
                        for typ in ['ALL',*EN.values()]:
                            p={key(h) for h in hits if h['variant']==v and h['arm']==arm and h['confidence']>=t and (typ=='ALL' or h['type']==typ)}
                            r={k for k in rows if typ=='ALL' or k[2]==typ}
                            report['reference_comparison'].append(dict(model=name,variant=v,arm=arm,threshold=t,type=typ,**metrics(p,r)))
    atomic_json(root/'comparison.json',report)


def main():
    os.umask(0o077)
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    v=sub.add_parser('verify'); v.add_argument('source',type=Path)
    r=sub.add_parser('run'); r.add_argument('--source',type=Path,required=True); r.add_argument('--out',type=Path,required=True); r.add_argument('--cache',type=Path,required=True); r.add_argument('--model',choices=MODELS,required=True)
    c=sub.add_parser('compare'); c.add_argument('root',type=Path); c.add_argument('--reference',type=Path); c.add_argument('--source',type=Path)
    args=p.parse_args()
    if args.cmd=='verify': read_source(args.source); print('SOURCE VERIFIED: ten frozen objects')
    elif args.cmd=='run': run(args)
    else: compare(args.root,args.reference,args.source)

if __name__=='__main__': main()
