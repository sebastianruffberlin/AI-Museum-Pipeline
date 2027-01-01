#!/usr/bin/env python3
"""Read-only, offline cross-index GND evidence for every FULL01 mention."""
import argparse, collections, fcntl, gzip, hashlib, json, os, shutil, sqlite3, sys, time, zipfile
from pathlib import Path
from helpers import sha, boundary, normalize
from catalog import records, keynorm

INDICES = ("gnd_personen", "gnd_orte", "gnd_organisationen", "gnd_sachbegriffe")
INPUT_SHA = "fb5872c19f25efe414f99acb759d5172be43f63fe3a32eccde2fa6ff70066775"
SHARD = 50000
def log(*args): print(*args, flush=True)
def write_json(path, data):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    tmp.replace(path)
def write_jsonl(path, rows):
    tmp=path.with_suffix(".tmp")
    with tmp.open("w",encoding="utf-8") as f:
        for row in rows: f.write(json.dumps(row,ensure_ascii=False,separators=(",",":"))+"\n")
    tmp.replace(path)
def read_input(path, expected=INPUT_SHA):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z: raw=z.read("entities.jsonl")
    else: raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=expected: raise ValueError("FULL01 entities SHA mismatch")
    rows=[json.loads(line) for line in raw.splitlines() if line.strip()]
    return rows
def corpus(rows):
    counts=collections.Counter(); surfaces=set(); objects=set()
    for row in rows:
        identity=row["raw_id"]
        if identity in objects: raise ValueError("Duplicate object")
        objects.add(identity)
        for e in row["entities"]:
            if not isinstance(e["text"],str) or not e["text"].strip(): raise ValueError("Empty surface")
            counts[e["status"]]+=1
            surfaces.add(keynorm(e["text"].strip()))
    return sorted(surfaces), counts
def snapshot(root,index):
    folder=root/index
    p=folder/"catalog.jsonl.gz"; meta=json.loads((folder/"snapshot.json").read_text())
    if meta["index"]!=index or meta["documents"]<=0 or sha(p)!=meta["sha256"]: raise ValueError("Invalid snapshot "+index)
    if not {"preferred_name","gnd_id"}<=set(meta["source_fields"]): raise ValueError("Missing GND fields")
    return p,meta
def batches(path):
    with gzip.open(path,"rt",encoding="utf-8") as f:
        batch=[]
        for line in f:
            batch.append(json.loads(line))
            if len(batch)==SHARD: yield batch; batch=[]
        if batch: yield batch
def database(path):
    d=sqlite3.connect(path)
    d.executescript("""
    CREATE TABLE IF NOT EXISTS done(idx TEXT, shard INT, docs INT, PRIMARY KEY(idx,shard));
    CREATE TABLE IF NOT EXISTS matches(idx TEXT, surface TEXT, key TEXT, kind TEXT, PRIMARY KEY(idx,surface,key));
    CREATE TABLE IF NOT EXISTS witnesses(idx TEXT,key TEXT,doc_id TEXT,gnd_id TEXT,raw TEXT,variant TEXT,rule TEXT,
      PRIMARY KEY(idx,key,doc_id,raw,variant,rule));
    CREATE INDEX IF NOT EXISTS matches_surface ON matches(surface,idx);
    """)
    return d
def scan(d,index,number,batch,surfaces,automaton_factory=None):
    if automaton_factory is None:
        import ahocorasick
        automaton_factory=ahocorasick.Automaton
    A=automaton_factory()
    for row in batch:
        for raw,v,rule in records(row,index):
            key=keynorm(v)
            if key: A.add_word(key,key)
    found=set(); hits=[]
    if len(A):
        A.make_automaton()
        for surface in surfaces:
            for end,key in A.iter(surface):
                start=end-len(key)+1
                if not boundary(surface,start,end+1): continue
                # A complete key is evidence about the entire mention; contained keys are diagnostics only.
                kind="full" if start==0 and end+1==len(surface) else "partial"
                hits.append((index,surface,key,kind));found.add(key)
    del A
    def witnesses():
        for row in batch:
            for raw,v,rule in records(row,index):
                key=keynorm(v)
                if key in found:
                    gnd=row.get("gnd_id")
                    if gnd is not None and not isinstance(gnd,(str,int)): raise ValueError("Unexpected gnd_id type")
                    if gnd is not None: gnd=str(gnd)
                    yield index,key,str(row["doc_id"]),gnd,raw,v,rule
    with d:
        d.executemany("INSERT OR IGNORE INTO matches VALUES (?,?,?,?)",hits)
        d.executemany("INSERT OR IGNORE INTO witnesses VALUES (?,?,?,?,?,?,?)",witnesses())
        d.execute("INSERT INTO done VALUES (?,?,?)",(index,number,len(batch)))
    log("SHARD",index,number,"docs",len(batch),"match_keys",len(found))
def guard(root):
    if shutil.disk_usage(root).free<2*1024**3: raise RuntimeError("Less than 2 GiB free")
    mem=Path("/proc/meminfo")
    if mem.exists():
        available=next(int(l.split()[1]) for l in mem.read_text().splitlines() if l.startswith("MemAvailable:"))
        if available<3*1024**2: raise RuntimeError("Less than 3 GiB MemAvailable")
def export(d,rows,surfaces,root):
    d.row_factory=sqlite3.Row
    # Compact join: original mention references a normalized surface; matches reference all witnesses by index + key.
    lookup={s:{i:{"full":[],"partial":[]} for i in INDICES} for s in surfaces}
    for r in d.execute("SELECT * FROM matches ORDER BY surface,idx,key"):
        lookup[r["surface"]][r["idx"]][r["kind"]].append(r["key"])
    write_jsonl(root/"surface_matches.jsonl",({"surface_key":s,"indices":v} for s,v in lookup.items()))
    write_jsonl(root/"witnesses.jsonl",(dict(r) for r in d.execute("SELECT * FROM witnesses ORDER BY idx,key,doc_id,raw,rule")))
    stats=collections.Counter(); categories=collections.defaultdict(collections.Counter)
    def annotated():
        for row in rows:
            out=dict(row); entries=[]
            for e in row["entities"]:
                s=keynorm(e["text"].strip()); v=lookup[s]
                full=[i for i in INDICES if v[i]["full"]]; partial=[i for i in INDICES if v[i]["partial"]]
                c=categories[(e["type"],e["status"])]
                c["mentions"]+=1
                if full: c["any_full"]+=1;stats["any_full"]+=1
                if partial: c["any_partial"]+=1;stats["any_partial"]+=1
                if not full: c["no_full"]+=1;stats["no_full"]+=1
                if len(full)>1: c["multi_index_full"]+=1;stats["multi_index_full"]+=1
                for i in full: c[i+"_full"]+=1;stats[i+"_full"]+=1
                for i in partial: c[i+"_partial"]+=1;stats[i+"_partial"]+=1
                entries.append(dict(e,gnd_evidence={"surface_key":s,"full_indices":full,"partial_indices":partial}))
            out["entities"]=entries;yield out
    write_jsonl(root/"entities_gnd_evidence.jsonl",annotated())
    return {"mentions":sum(len(r["entities"]) for r in rows),"unique_normalized_surfaces":len(surfaces),
            "coverage":dict(stats),"by_type_status":[{"type":t,"status":s,**dict(c)} for (t,s),c in sorted(categories.items())],
            "witness_rows":d.execute("SELECT COUNT(*) FROM witnesses").fetchone()[0],
            "distinct_gnd_ids":d.execute("SELECT COUNT(DISTINCT gnd_id) FROM witnesses WHERE gnd_id IS NOT NULL").fetchone()[0]}
def main():
    a=argparse.ArgumentParser();a.add_argument("--source",type=Path,required=True);a.add_argument("--snapshots",type=Path,required=True);a.add_argument("--out",type=Path,required=True);a.add_argument("--verify-only",action="store_true");args=a.parse_args()
    os.umask(0o077)
    rows=read_input(args.source); surfaces,counts=corpus(rows)
    if len(rows)!=1898 or counts!={"accepted":46811,"candidate":24484,"ambiguous":4858}: raise ValueError("Unexpected FULL01 coverage")
    log("INPUT VERIFIED",len(rows),sum(counts.values()),"unique normalized",len(surfaces))
    if args.verify_only:return 0
    root=args.out.resolve(); snap=args.snapshots.resolve()
    if root==snap or root.is_relative_to(snap) or snap.is_relative_to(root): raise ValueError("Separate output and snapshot directories required")
    root.mkdir(exist_ok=True,parents=True)
    lock=(root/".lock").open("a");fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    guard(root)
    sources={i:snapshot(snap,i) for i in INDICES}
    cfg={"input_sha256":INPUT_SHA,"snapshots":{i:m for i,(p,m) in sources.items()},"shard":SHARD,"indices":INDICES,
         "normalization":"DICT02; full and word-boundary partial separated","script_sha256":sha(Path(__file__)),
         "helpers_sha256":sha(Path(__file__).with_name("helpers.py")),"catalog_sha256":sha(Path(__file__).with_name("catalog.py"))}
    cfg=json.loads(json.dumps(cfg))
    manifest=root/"run.json"
    if manifest.exists() and json.loads(manifest.read_text())!=cfg: raise ValueError("Resume manifest mismatch; new output directory required")
    if not manifest.exists() and (root/"scan.sqlite").exists(): raise ValueError("Missing manifest for existing DB")
    write_json(manifest,cfg);write_json(root/"status.json",{"status":"RUNNING"})
    d=database(root/"scan.sqlite")
    try:
        for i,(p,m) in sources.items():
            done=dict(d.execute("SELECT shard,docs FROM done WHERE idx=?",(i,)))
            seen=0; observed=set()
            for n,b in enumerate(batches(p)):
                observed.add(n);seen+=len(b)
                if n in done:
                    if done[n]!=len(b):raise ValueError("Resume shard size differs")
                    continue
                guard(root);scan(d,i,n,b,surfaces)
            if set(done)-observed or seen!=m["documents"]: raise ValueError("Incomplete snapshot scan "+i)
            log("INDEX COMPLETE",i,seen)
        if sum(r[0] for r in d.execute("SELECT docs FROM done"))!=sum(m["documents"] for _,m in sources.values()):raise ValueError("Total scan mismatch")
        summary=export(d,rows,surfaces,root)
        summary.update({"status":"COMPLETE","objects":len(rows),"input_status_counts":dict(counts),"catalog_documents":{i:m["documents"] for i,(_,m) in sources.items()},
                         "interpretation":"Name evidence only; no status/type or identity decisions. Partial matches are not full-mention candidates."})
        write_json(root/"SUMMARY.json",summary)
        out=root/"ENT_04A_POST01_Ergebnisse.zip";tmp=out.with_suffix(".tmp")
        with zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED) as z:
            for name in ("run.json","SUMMARY.json","entities_gnd_evidence.jsonl","surface_matches.jsonl","witnesses.jsonl"):z.write(root/name,name)
        with zipfile.ZipFile(tmp) as z:
            if z.testzip() is not None:raise ValueError("ZIP CRC failure")
        tmp.replace(out)
        write_json(root/"status.json",{"status":"COMPLETE","archive_sha256":sha(out)})
        log("RESULT",out,sha(out))
    except BaseException:
        write_json(root/"status.json",{"status":"PARTIAL_OR_FAILED"});raise
    finally:
        d.close();lock.close()
    return 0
if __name__=="__main__":sys.exit(main())
