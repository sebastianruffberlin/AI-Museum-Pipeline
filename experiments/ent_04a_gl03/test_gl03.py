import json
import tempfile
import unittest
from pathlib import Path
from ent_04a_gl03 import *

class GL03(unittest.TestCase):
    def test_schema(self):
        self.assertEqual(len(EN),13); self.assertEqual(set(EN.values()),set(LABELS.values())); self.assertEqual(set(SPECIFIC.values()),set(EN.values()))
    def test_frozen_hash(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'fake.json'; p.write_text('[]')
            with self.assertRaisesRegex(ValueError,'SHA256'): read_source(p)
    def test_windows_coverage(self):
        text=' '.join('W'+str(i) for i in range(300)); spans=list(windows(text,128))
        self.assertEqual(len(spans),3)
        self.assertEqual(spans[0][1].split()[-1],'W127')
        self.assertEqual(spans[1][1].split()[0],'W96')
        self.assertEqual(spans[-1][1].split()[-1],'W299')
        for start,s in spans: self.assertEqual(text[start:start+len(s)],s)
    def test_remap_unicode(self):
        obj={k:'' for k in FIELDS}; obj['beschreibung']='Änne in Berlin'; obj['titel']='Berlin'
        text,mapping=next(inputs(obj,'context'))
        def fake(win,schema):
            return [dict(start=m.start(),end=m.end(),text=m.group(),label='geographic location',score=.8) for m in re.finditer('Berlin',win)]
        h,d,n=extract(fake,text,mapping,EN,list(EN),128)
        self.assertEqual([(x['field'],x['start'],x['end']) for x in h],[('titel',0,6),('beschreibung',8,14)])
        self.assertFalse(d); self.assertEqual(n,1)
    def test_overlap_duplicate(self):
        text=' '.join(['a']*100+['Berlin']+['b']*100)
        def fake(win,schema):
            return [dict(start=m.start(),end=m.end(),text=m.group(),label='geographic location',score=.85) for m in re.finditer('Berlin',win)]
        h,d,n=extract(fake,text,[('titel',0,len(text))],EN,list(EN),128)
        self.assertEqual(len(h),1); self.assertEqual(n,2)
    def test_bad_native_offset_rejected(self):
        with self.assertRaises(ValueError): normalize_hits('Berlin',0,'Berlin',[dict(start=0,end=5,text='Berlin',label='geographic location',score=.9)],[('titel',0,6)],EN)
    def test_outside_field(self):
        h,d=normalize_hits('titel: Berlin',0,'titel: Berlin',[dict(start=0,end=5,text='titel',label='geographic location',score=.9)],[('titel',7,13)],EN)
        self.assertFalse(h); self.assertEqual(len(d),1)
    def test_metrics(self):
        self.assertEqual(metrics({1,2},{2,3})['f1'],.5); self.assertIsNone(metrics(set(),set())['f1'])
    def test_summary_incomplete(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(RuntimeError,'Incomplete'): summarize(Path(d),'sauerkraut')
    def test_comparison_partial(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); compare(p)
            self.assertEqual(json.loads((p/'comparison.json').read_text())['complete_models'],[])
if __name__=='__main__': unittest.main()
