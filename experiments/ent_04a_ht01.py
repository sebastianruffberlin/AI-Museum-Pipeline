"""ENT_04A_HT01. Run HeidelTime per field on the frozen review sample."""
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET

JAR = "de.unihd.dbs.heideltime.standalone.jar"


def rows(path):
    with path.open(encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)


def parse(xml, text):
    root = ET.fromstring(xml)
    if root.tag != "TimeML":
        raise ValueError("Expected TimeML")
    source = (root.text or "")
    tags = []
    for node in root:
        if node.tag != "TIMEX3" or len(node) or not node.text:
            raise ValueError("Unexpected markup")
        start = len(source)
        source += node.text
        tags.append(dict(start=start, end=len(source), text=node.text,
                         type=node.attrib["type"], value=node.attrib.get("value")))
        source += node.tail or ""
    # Only the XML wrapper may add whitespace. Never guess a span.
    offset = source.find(text)
    if (offset < 0 or source[:offset].strip() or source[offset + len(text):].strip()
            or source.find(text, offset + 1) >= 0):
        raise ValueError("Source alignment failed")
    for tag in tags:
        tag["start"] -= offset
        tag["end"] -= offset
        if tag["start"] < 0 or text[tag["start"]:tag["end"]] != tag["text"]:
            raise ValueError("Invalid span")
    return tags


def main(base, runtime):
    os.umask(0o077)
    sample = {r["obj"]: r["fields"] for r in rows(base / "review.jsonl")}
    data = [r for r in rows(base / "fields.jsonl") if r["core"] and r["obj"] in sample]
    if len(sample) != 50 or {r["obj"] for r in data} != set(sample):
        raise ValueError("Sample mismatch")
    if any(sample[r["obj"]][r["field"]] != r["text"] for r in data):
        raise ValueError("Field mismatch")
    years = [r for r in rows(base / "years.jsonl") if r["obj"] in sample]
    out = Path(tempfile.mkdtemp(dir=base, prefix="ht01_"))
    print("OUTPUT", out, "FIELDS", len(data), flush=True)
    cmd = ["java", "-Xmx768m", "-XX:ActiveProcessorCount=1", "-Dfile.encoding=UTF-8",
           "-jar", JAR, str(out / "input.txt"), "-l", "GERMAN", "-t", "NARRATIVES",
           "-pos", "NO", "-o", "TIMEML"]
    files = [runtime / JAR, runtime / "config.props", Path(__file__), base / "review.jsonl"]
    (out / "run.json").write_text(json.dumps(dict(command=cmd, sha256={
        p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files})))
    cache, ok, mentions = {}, set(), {}
    types, fields, errors = Counter(), Counter(), Counter()
    started = time.monotonic()
    with (out / "results.jsonl").open("x", encoding="utf-8") as f:
        for i, row in enumerate(data, 1):
            text = row["text"]
            key = row["obj"], row["field"]
            if text not in cache:
                (out / "input.txt").write_text(text, encoding="utf-8")
                try:
                    proc = subprocess.run(cmd, cwd=runtime, capture_output=True, timeout=45)
                    if proc.returncode:
                        raise ValueError("Java exit " + str(proc.returncode))
                    cache[text] = dict(tags=parse(proc.stdout, text))
                except (ValueError, ET.ParseError, subprocess.TimeoutExpired) as exc:
                    cache[text] = dict(error=str(exc))
                    if not isinstance(exc, subprocess.TimeoutExpired):
                        (out / f"error_{i}.log").write_bytes(proc.stderr + b"\n" + proc.stdout)
            result = cache[text]
            print(json.dumps(dict(obj=key[0], field=key[1], **result),
                             ensure_ascii=False), file=f, flush=True)
            if "error" in result:
                errors[result["error"][:80]] += 1
                if i == 3 and not ok:
                    raise RuntimeError("First three fields failed. Check local error logs.")
            else:
                ok.add(key)
                mentions[key] = result["tags"]
                types.update(t["type"] for t in result["tags"])
                fields[key[1]] += len(result["tags"])
            if i % 20 == 0:
                print("PROGRESS", i, "/", len(data), flush=True)
    (out / "input.txt").unlink()
    compare = [r for r in years if (r["obj"], r["field"]) in ok]
    covered = sum(any(t["type"] == "DATE" and t["start"] <= r["start"]
                      and t["end"] >= r["end"] for t in mentions[r["obj"], r["field"]])
                  for r in compare)
    summary = dict(objects=len(sample), fields_total=len(data), fields_ok=len(ok),
                   failed_fields=len(data)-len(ok), java_calls=len(cache),
                   tags_by_type=types, tags_by_field=fields,
                   regex_mentions_total=len(years), regex_mentions_comparable=len(compare),
                   regex_mentions_inside_DATE=covered,
                   seconds=round(time.monotonic()-started, 1))
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    print("ENT_04A_HT01", "PARTIAL" if errors else "COMPLETE", out)


if __name__ == "__main__":
    main(*(Path(x).resolve() for x in sys.argv[1:]))
