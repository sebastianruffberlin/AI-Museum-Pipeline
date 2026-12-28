"""ENT_04A_GL01: local CPU pilot on ten frozen source objects."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
from collections import Counter

FIELDS = """objektbezeichnung titel kurztitel ort masse materialien techniken
material_technik_bemerkungen personen funktionen_der_personen ereignisse_zu_personen
datierung datierung_von datierung_bis ereignisse_zur_datierung ort_zeit_bemerkung
schlagworte beschreibung kontext""".split()
LABELS = {
    "Person": "PERSON",
    "Organisation oder Institution": "ORGANISATION",
    "Unternehmen": "UNTERNEHMEN",
    "geografischer Ort": "ORT",
    "Straße oder Platz": "STRASSE_PLATZ",
    "Adresse": "ADRESSE",
    "benanntes Bauwerk oder Denkmal": "BAUWERK",
    "historisches Ereignis": "EREIGNIS",
    "Veranstaltung": "VERANSTALTUNG",
    "Datum oder Zeitraum": "ZEIT",
    "benanntes Werk oder Publikation": "WERK",
    "benanntes Produkt oder Objekt": "PRODUKT",
    "Marke oder Handelsname": "MARKE",
}
MODEL = "fastino/gliner2-multi-v1"
SOURCE_SHA = "9da16a54a8ad147e936d9ac874cdca5f82dc51529989b83edc8df8110a5d9add"
PARAMS = dict(threshold=0.3, chunk_size=128, chunk_overlap=32,
              batch_size=1, include_spans=True, include_confidence=True,
              overlap_policy="allow")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def inputs(obj, arm):
    usable = [(k, obj[k]) for k in FIELDS if obj[k] and any(c.isalnum() for c in obj[k])]
    if arm == "field":
        for key, value in usable:
            yield value, [(key, 0, len(value))]
    else:
        text, mapping = "", []
        for key, value in usable:
            text += "\n" + key.replace("_", " ") + ": "
            start = len(text)
            text += value
            mapping.append((key, start, len(text)))
        yield text, mapping


def map_result(text, mapping, result):
    if not isinstance(result.get("entities"), dict):
        raise ValueError("Unexpected GLiNER2 output")
    accepted, discarded = [], []
    for label, values in result["entities"].items():
        if label not in LABELS:
            raise ValueError("Unknown schema label " + label)
        for hit in values:
            a, b = hit["start"], hit["end"]
            if not (0 <= a < b <= len(text) and text[a:b] == hit["text"]):
                raise ValueError("Invalid source offsets")
            rec = dict(type=LABELS[label], text=hit["text"], confidence=float(hit["confidence"]))
            for field, start, end in mapping:
                if start <= a < b <= end:
                    accepted.append(dict(rec, field=field, start=a-start, end=b-start))
                    break
            else:
                discarded.append(dict(rec, input_start=a, input_end=b))
    return accepted, discarded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    if sha(args.source) != SOURCE_SHA:
        raise ValueError("TOP10 input differs from reviewed source")
    rows = json.loads(args.source.read_text())
    if len(rows) != 10 or len({o["inv_nr"] for o in rows}) != 10:
        raise ValueError("Expected ten unique objects")
    import torch
    from gliner2 import AutoExtractor
    from huggingface_hub import HfApi, snapshot_download
    from importlib.metadata import version
    import shutil
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    if torch.version.cuda is not None:
        raise ValueError("Expected CPU-only torch")
    args.root.mkdir(parents=True, exist_ok=True)
    out = Path(tempfile.mkdtemp(prefix="gl01_", dir=args.root))
    print("OUTPUT", out, flush=True)
    # Resolve and record one revision; only the checkpoint and tokenizer files.
    rev = HfApi().model_info(MODEL).sha
    if not rev:
        raise ValueError("Missing model revision")
    print("MODEL", MODEL, rev, flush=True)
    if shutil.disk_usage(out).free < 2400 * 2**20:
        raise RuntimeError("Less than 2400 MiB free before checkpoint download")
    local = snapshot_download(MODEL, revision=rev,
                              allow_patterns=["*.json", "*.safetensors", "*.model", "encoder_config/*"])
    os.environ["HF_HUB_OFFLINE"] = "1"
    model = AutoExtractor.from_pretrained(local)
    if hasattr(model, "eval"):
        model.eval()
    meta = dict(model=MODEL, revision=rev, source_sha256=SOURCE_SHA,
                script_sha256=sha(Path(__file__)), packages={p:version(p) for p in
                    ["gliner2","torch","transformers","huggingface_hub"]},
                labels=LABELS, fields=FIELDS, parameters=PARAMS,
                arms=["field","context"], context_chunked=True)
    (out/"run.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    t = "Max Mustermann besuchte 1928 die Reimann-Schule in Berlin."
    with torch.inference_mode():
        smoke = model.extract_entities_long(t, list(LABELS), **PARAMS)
    hits, _ = map_result(t, [("smoke",0,len(t))], smoke)
    if not hits:
        raise RuntimeError("Smoke test yielded no entities")
    print("SMOKE", len(hits), flush=True)
    summaries = {}
    with (out/"predictions.jsonl").open("x", encoding="utf-8") as f, \
         (out/"discarded.jsonl").open("x", encoding="utf-8") as discarded:
        for arm in ["field", "context"]:
            began = time.monotonic()
            counts, calls, rejected = Counter(), 0, 0
            for i, obj in enumerate(rows, 1):
                unique = {}
                for text, mapping in inputs(obj, arm):
                    with torch.inference_mode():
                        result = model.extract_entities_long(text, list(LABELS), **PARAMS)
                    calls += 1
                    keep, drop = map_result(text, mapping, result)
                    for hit in drop:
                        print(json.dumps(dict(obj=obj["inv_nr"], arm=arm, **hit),
                                         ensure_ascii=False), file=discarded)
                    rejected += len(drop)
                    for hit in keep:
                        assert obj[hit["field"]][hit["start"]:hit["end"]] == hit["text"]
                        key = (hit["field"], hit["type"], hit["start"], hit["end"])
                        if key not in unique or hit["confidence"] > unique[key]["confidence"]:
                            unique[key] = hit
                for hit in unique.values():
                    print(json.dumps(dict(obj=obj["inv_nr"], arm=arm, **hit),
                                     ensure_ascii=False), file=f, flush=True)
                    counts[hit["type"]] += 1
                print("PROGRESS", arm, i, "/10", len(unique), flush=True)
            summaries[arm] = dict(calls=calls, mentions=sum(counts.values()), by_type=counts,
                                  outside_fields=rejected, seconds=round(time.monotonic()-began,2))
    (out/"summary.json").write_text(json.dumps(summaries, indent=2))
    print(json.dumps(summaries, indent=2))
    print("ENT_04A_GL01 COMPLETE", out)


if __name__ == "__main__":
    main()
