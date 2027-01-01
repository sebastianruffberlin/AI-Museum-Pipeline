import json,tempfile,unittest,sqlite3,gzip,hashlib
from pathlib import Path
from post01 import *

def row(doc,gnd,name,aliases=()):
    return {"doc_id":doc,"gnd_id":gnd,"preferred_name":name,"alternate_names":list(aliases)}
class PostTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.d=database(self.root/"tmp.sqlite")
    def tearDown(self):
        self.d.close();self.tmp.cleanup()
    def test_native_full_partial_and_homonyms(self):
        s=["berlin","berliner","in berlin","heinrich zille","siemens","strasse"]
        scan(self.d,"gnd_personen",0,[row("a","1","Zille, Heinrich"),row("b","2","Siemens"),row("c","3","Siemens")],s)
        scan(self.d,"gnd_orte",0,[row("d","4","Berlin"),row("e","5","Straße")],s)
        scan(self.d,"gnd_organisationen",0,[row("f","6","Siemens AG",["Siemens"])],s)
        self.assertEqual(self.d.execute("select count(*) from witnesses where key='siemens'").fetchone()[0],3)
        self.assertEqual(self.d.execute("select kind from matches where surface='in berlin'").fetchone()[0],"partial")
        self.assertIsNone(self.d.execute("select kind from matches where surface='berliner'").fetchone())
        self.assertEqual(self.d.execute("select kind from matches where surface='heinrich zille'").fetchone()[0],"full")
        self.assertEqual(self.d.execute("select kind from matches where surface='strasse'").fetchone()[0],"full")
    def test_across_shards_same_key_no_witness_loss(self):
        for i in range(2): scan(self.d,"gnd_orte",i,[row(str(i),str(i),"Berlin")],["berlin"])
        self.assertEqual(self.d.execute("select count(*) from matches").fetchone()[0],1)
        self.assertEqual(self.d.execute("select count(*) from witnesses").fetchone()[0],2)
        self.assertEqual(self.d.execute("select sum(docs) from done").fetchone()[0],2)
    def test_output_preserves_all_original_fields_and_no_match(self):
        entities=[{"text":"Berlin","status":"accepted","field":"ort","start":0,"end":6,"type":"ORT","evidence":[{"method":"sbb"}]},
                  {"text":"Berlin","status":"ambiguous","field":"text","start":2,"end":8,"type":"PERSON"},
                  {"text":"Missing","status":"candidate","type":"ORT","field":"text","start":9,"end":16}]
        rows=[{"raw_id":1,"id":"x","entities":entities}]
        surfaces,counts=corpus(rows);self.assertEqual(len(surfaces),2)
        scan(self.d,"gnd_orte",0,[row("z","7","Berlin")],surfaces)
        summary=export(self.d,rows,surfaces,self.root)
        out=json.loads((self.root/"entities_gnd_evidence.jsonl").read_text())
        for new,old in zip(out["entities"],entities):
            ev=new.pop("gnd_evidence");self.assertEqual(new,old)
            self.assertEqual(ev["full_indices"],["gnd_orte"] if old["text"]=="Berlin" else [])
        self.assertEqual(out,rows[0]);self.assertEqual(summary["coverage"]["any_full"],2);self.assertEqual(summary["coverage"]["no_full"],1)
    def test_snapshot_checksum(self):
        folder=self.root/"gnd_orte";folder.mkdir()
        p=folder/"catalog.jsonl.gz"
        with gzip.open(p,"wt") as f:f.write(json.dumps(row("a","1","Berlin"))+"\n")
        write_json(folder/"snapshot.json",{"index":"gnd_orte","documents":1,"source_fields":["preferred_name","gnd_id"],"sha256":sha(p)})
        self.assertEqual(snapshot(self.root,"gnd_orte")[0],p)
        p.write_bytes(b"bad")
        with self.assertRaises(ValueError):snapshot(self.root,"gnd_orte")
    def test_source_hash(self):
        p=self.root/"a.jsonl";p.write_text('{"raw_id":1,"entities":[]}\n')
        self.assertEqual(len(read_input(p,sha(p))),1)
        with self.assertRaises(ValueError):read_input(p)
if __name__=="__main__":unittest.main()
