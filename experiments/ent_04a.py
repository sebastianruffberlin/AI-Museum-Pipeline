"""ENT_04A, Roadmap 2.4a. Offline corpus and literal year baseline, Python 3.10+."""
import argparse
import hashlib
import json
import os
import re
import shutil
import tempfile
from collections import Counter
from pathlib import Path

FIELDS = """sammlung sammlungsbereich objektbezeichnung titel kurztitel ort
materialien techniken material_technik_bemerkungen personen funktionen_der_personen
ereignisse_zu_personen datierung datierung_von datierung_bis ereignisse_zur_datierung
ort_zeit_bemerkung schlagworte beschreibung kontext""".split()
CORE = {"titel", "kurztitel", "beschreibung", "kontext", "ort_zeit_bemerkung",
        "material_technik_bemerkungen", "schlagworte", "objektbezeichnung"}
DATES = ("datierung", "datierung_von", "datierung_bis")
YEAR = re.compile(r"(?<!\w)[12][0-9]{3}(?!\w)")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dump(data):
    return json.dumps(data, ensure_ascii=False)


def prepare(src, root, expected=None):
    raw = src.read_bytes()
    sha = digest(raw)
    if expected and sha != expected:
        raise ValueError("Unexpected input SHA-256")
    rows = [json.loads(line) for line in raw.splitlines() if line.strip()]
    ids = [row["inv_nr"] for row in rows]
    if not ids or len(ids) != len(set(ids)) or any(not x or not x.strip() for x in ids):
        raise ValueError("Missing or duplicate inventory numbers")
    root.mkdir(parents=True, exist_ok=True)
    out = Path(tempfile.mkdtemp(prefix="run_", dir=root))
    sample = set(sorted(ids, key=lambda x: digest(("ENT04A/v1|" + x).encode()))[:50])
    counts, chars, stats = Counter(), Counter(), Counter()
    with (out / "fields.jsonl").open("x", encoding="utf8") as corpus, \
            (out / "years.jsonl").open("x", encoding="utf8") as years, \
            (out / "review.jsonl").open("x", encoding="utf8") as review:
        for row in rows:
            values = {k: row[k] for k in FIELDS}
            if any(v is not None and not isinstance(v, str) for v in values.values()):
                raise ValueError("Unexpected non-text field")
            if row["inv_nr"] in sample:
                print(dump(dict(obj=row["inv_nr"], fields=values, mentions=[])), file=review)
            known = {y for key in DATES for y in YEAR.findall(values[key] or "")}
            found = set()
            for field, value in values.items():
                if not value or not any(c.isalnum() for c in value):
                    continue
                counts[field] += 1
                chars[field] += len(value)
                rec = dict(obj=row["inv_nr"], field=field, core=field in CORE)
                print(dump(dict(rec, text=value)), file=corpus)
                if field not in CORE:
                    continue
                for m in YEAR.finditer(value):
                    y = m.group()
                    print(dump(dict(rec, start=m.start(), end=m.end(), text=y,
                                    in_date_fields=y in known)), file=years)
                    stats["year_mentions"] += 1
                    found.add(y)
            stats["objects_with_year"] += bool(found)
            stats["distinct_object_year_pairs"] += len(found)
            stats["pairs_without_literal_date_match"] += len(found - known)
    summary = dict(input_sha256=sha, script_sha256=digest(Path(__file__).read_bytes()),
                   objects=len(rows), review_objects=len(sample),
                   fields={k: [counts[k], chars[k]] for k in FIELDS},
                   core_chars=sum(chars[k] for k in CORE), baseline=dict(stats),
                   free_mib=shutil.disk_usage(out).free // 2**20)
    (out / "summary.json").write_text(dump(summary) + "\n", encoding="utf8")
    return out, summary


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output_root", type=Path)
    parser.add_argument("--sha256")
    args = parser.parse_args()
    directory, result = prepare(args.source, args.output_root, args.sha256)
    print(json.dumps(result, indent=2))
    print("ENT_04A PREPARED", directory)

