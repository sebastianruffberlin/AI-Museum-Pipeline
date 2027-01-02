#!/usr/bin/env python3
"""Read-only local inventory; report is PRIVATE. No inference / database rows / env dump."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import urllib.request

INDEXES = ("gnd_personen", "gnd_organisationen", "gnd_orte", "gnd_sachbegriffe",
           "berliner_strassen", "berlin_geodaten")
SQL = """BEGIN READ ONLY;
SET LOCAL statement_timeout = '5s';
SELECT table_schema,table_name,column_name,data_type
FROM information_schema.columns WHERE table_schema IN ('museum','docs')
ORDER BY 1,2,ordinal_position;
ROLLBACK;"""

def command(args, timeout=8):
    try:
        p = subprocess.run(args, text=True, capture_output=True, timeout=timeout)
        return {"ok": p.returncode == 0, "output": p.stdout.strip() if p.returncode == 0 else None}
    except (OSError, subprocess.TimeoutExpired) as e:
        return {"ok": False, "error": type(e).__name__}

def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def artifact(p, hash_small=False):
    st = p.stat()
    r = {"path": str(p), "bytes": st.st_size, "mtime_utc": datetime.datetime.fromtimestamp(
        st.st_mtime, datetime.timezone.utc).isoformat()}
    if hash_small and st.st_size <= 16 * 1024**2:
        r["sha256"] = digest(p)
    return r

def manifest_metadata(p):
    """Only allowlisted technical fields; never return raw annotations or secrets."""
    try:
        if p.stat().st_size > 1024**2:
            return {"status": "too_large"}
        data = json.loads(p.read_text())
        if not isinstance(data, dict):
            return {"status": "not_object"}
        if p.name == "weights.json":
            return {"repo": data.get("repo"), "revision": data.get("revision"),
                    "files": [{k: f[k] for k in ("path", "size", "sha256", "rfilename") if k in f}
                              for f in data.get("files", []) if isinstance(f, dict)]}
        if p.name == "runtime.json":
            return {k: data[k] for k in ("id", "image", "build", "version") if k in data}
        if p.name == "summary.json" and "obj_qa11_16_01" in p.parts:
            return {k: data[k] for k in ("status", "states", "seconds", "findings",
                                        "complete", "objects", "source_sha",
                                        "planned_this_run", "results") if k in data}
    except (OSError, ValueError, TypeError):
        return {"status": "unreadable"}
    return None

def walk(roots, max_entries=50000):
    result, errors, count = [], [], 0
    skip = {".git", "__pycache__", "node_modules", ".venv", "site-packages", ".cache"}
    for root in roots:
        if not root.is_dir():
            errors.append({"root": str(root), "status": "missing"})
            continue
        def onerror(e):
            errors.append({"root": str(root), "status": type(e).__name__})
        for base, dirs, files in os.walk(root, followlinks=False, onerror=onerror):
            dirs[:] = sorted(d for d in dirs if d not in skip and not d.startswith("."))
            for name in sorted(files):
                count += 1
                if count > max_entries:
                    return result, errors, False
                p = Path(base) / name
                if p.is_symlink():
                    continue
                try:
                    low = name.lower()
                    if low.endswith((".gguf", ".safetensors", ".zip", ".tar.gz")) or (
                        low.endswith((".py", ".sh")) and any(
                            "_aio" in part.lower() or "repair" in part.lower() for part in p.parts)
                    ) or low.endswith((".log", ".lock")) or low in (
                        "manifest.json", "summary.json", "weights.json", "runtime.json", "config.json"):
                        row = artifact(p, hash_small=low.endswith((".py", ".sh", ".zip"))
                                       or low in ("manifest.json", "weights.json", "runtime.json"))
                        info = manifest_metadata(p) if low in ("weights.json", "runtime.json", "summary.json") else None
                        if info is not None:
                            row["metadata"] = info
                        result.append(row)
                except OSError as e:
                    errors.append({"path": str(p), "status": type(e).__name__})
    return result, errors, True

def read_local(port, path):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(f"http://127.0.0.1:{port}{path}", timeout=5) as res:
            data = res.read(2*1024**2+1)
            if len(data) > 2*1024**2:
                return {"status": "too_large"}
            return {"status": "ok", "data": json.loads(data)}
    except (OSError, ValueError) as e:
        return {"status": type(e).__name__, "http": getattr(e, "code", None)}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--host", choices=("hetzner", "netcup"), required=True)
    ap.add_argument("--root", type=Path, action="append", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--postgres", action="store_true", help="psql via existing local authentication")
    args = ap.parse_args()
    if args.out.exists():
        ap.error("output already exists: choose a new path")
    files, errors, complete = walk(args.root)
    # No command-line arguments/environment of processes (could contain credentials).
    processes = command(["ps", "-eo", "pid,etime,comm"])
    if processes.get("ok"):
        processes["output"] = "\n".join(line for line in processes["output"].splitlines()
                                         if re.search(r"python|llama|docker|tmux|postgres|java|qdrant|neo4j", line, re.I))
    report = {"host_role": args.host, "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "scope": [str(p) for p in args.root], "scan_complete": complete, "scan_errors": errors,
              "artifacts": files, "processes": processes, "disk": command(["df", "-h"]),
              "memory": command(["free", "-h"]), "cpu": command(["lscpu"]),
              "locks": command(["lslocks", "-o", "COMMAND,PID,TYPE,MODE,PATH"]),
              "tmux": command(["tmux", "list-sessions", "-F", "#{session_name} #{session_attached}"]),
              "docker": command(["docker", "ps", "--format", "{{.Names}} {{.Image}} {{.Status}}"]),
              "docker_images": command(["docker", "images", "--no-trunc", "--format", "{{.Repository}} {{.Tag}} {{.ID}}"]),
              "llama_build": command(["llama-server", "--version"]) if shutil.which("llama-server") else None,
              "log_helper": {"path": shutil.which("log"), "note": "interactive shell alias not inspected"},
              "notes": ["Private host inventory; not proof of job completion.",
                        "No model hashing on multi-GB weights; verify existing weight manifests separately."]}
    if args.host == "hetzner":
        report["opensearch"] = {idx: read_local(9200, f"/{idx}/_mapping") for idx in INDEXES}
        report["qdrant_collections"] = read_local(6333, "/collections")
        if args.postgres:
            report["pg_columns"] = command(["psql", "-X", "-w", "-At", "-F", "\t",
                                            "-v", "ON_ERROR_STOP=1", "-c", SQL], 12)
    fd = os.open(args.out, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("INVENTORY", args.host, "files", len(files), "complete", complete)
    print("RESULT", args.out, digest(args.out))

if __name__ == "__main__":
    main()
