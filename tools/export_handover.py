#!/usr/bin/env python3
"""Export tracked bytes at one Git commit, not the working tree; no network."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

NAMES = ["01_PROJEKT_UND_ARCHITEKTUR.md", "02_ROADMAP_UND_STATUS.md",
         "03_FORSCHUNG_UND_EXPERIMENTE.md", "04_CODE_UND_INFRASTRUKTUR.md",
         "05_PROMPTS_UND_TESTS.md", "06_DATEIREGISTER.md"]

def group(path):
    if path.startswith(("tests/", "profiles/", "models/")) or "/skills/" in path:
        return 4
    if path.startswith(("experiments/", "delivery/")):
        return 2
    if path.startswith("docs/"):
        name = path.split("/")[-1]
        if re.search(r"(ROADMAP|STATUS|HANDOVER|DECISIONS|OPERATIONS|REGISTER|START_HERE)", name):
            return 1
        if re.search(r"(ENT_|QA|SAM3|POTENTIALS|POSE|VFM)", name):
            return 2
        return 0
    if path in ("README.md", "SECURITY.md", "CONTRIBUTING.md", "LICENSE", "THIRD_PARTY_NOTICES.md"):
        return 0
    return 3

def render(path, data):
    text = data.decode("utf-8")
    n = max([2] + [len(m.group()) for m in re.finditer(r"`+", text)]) + 1
    fence = "`"*n
    return f"\n## {path}\n\nSHA-256: {hashlib.sha256(data).hexdigest()} · {len(data)} bytes\n\n{fence}\n{text}{'' if text.endswith(chr(10)) else chr(10)}{fence}\n"

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])

def export(root, ref, out, max_bytes=200000):
    commit = git(root, "rev-parse", "--verify", ref+"^{commit}").decode().strip()
    out.mkdir(parents=True, exist_ok=False)
    bundles = [f"# Repository snapshot {commit}\n\nOriginal tracked UTF-8 bytes rendered as text; see 06_DATEIREGISTER.md.\n" for _ in NAMES]
    entries = []
    for line in git(root, "ls-tree", "-r", "-z", commit).split(b"\0"):
        if not line:
            continue
        meta, rawpath = line.split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        path = rawpath.decode("utf-8")
        entry = {"path": path, "mode": mode, "git_oid": oid}
        if kind != "blob" or mode == "120000":
            entry["excluded"] = "not_regular_file"
        else:
            data = git(root, "cat-file", "blob", oid)
            entry.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            if len(data) > max_bytes:
                entry["excluded"] = "size_limit"
            elif b"\0" in data:
                entry["excluded"] = "binary"
            else:
                try:
                    section = render(path, data)
                except UnicodeDecodeError:
                    entry["excluded"] = "not_utf8"
                else:
                    g = group(path)
                    bundles[g] += section
                    entry["bundle"] = NAMES[g]
        entries.append(entry)
    bundles[5] += f"\nTracked entries: {len(entries)}\n\n```json\n"+json.dumps(entries, ensure_ascii=False, indent=2)+"\n```\n"
    for name, body in zip(NAMES, bundles):
        (out/name).write_text(body, encoding="utf-8")
    print("EXPORTED", commit, len(entries), "included", sum("bundle" in e for e in entries))
    return entries

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, default=Path("."))
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--max-bytes", type=int, default=200000)
    a = ap.parse_args()
    export(a.repo, a.ref, a.out, a.max_bytes)

if __name__ == "__main__":
    main()
