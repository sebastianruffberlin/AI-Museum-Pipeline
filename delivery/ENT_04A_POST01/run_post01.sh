#!/usr/bin/env bash
set -euo pipefail
umask 077
HERE="$(cd "$(dirname "$0")" && pwd)"
if [[ $# != 3 ]]; then echo "Usage: bash run_post01.sh FULL01.zip DICT02_SNAPSHOT_ROOT NEW_OUTPUT_ROOT"; exit 2; fi
SOURCE="$(realpath "$1")"
SNAPSHOTS="$(realpath "$2")"
OUT="$(realpath -m "$3")"
PY="${POST01_PYTHON:-$SNAPSHOTS/.venv/bin/python}"
[[ -x "$PY" ]] || { echo "Set POST01_PYTHON to a Python with pyahocorasick==2.3.1"; exit 1; }
export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
cd "$HERE"
"$PY" -c 'from importlib.metadata import version; assert version("pyahocorasick")=="2.3.1"'
"$PY" -m unittest -v test_post01.py
"$PY" post01.py --source "$SOURCE" --snapshots "$SNAPSHOTS" --out "$OUT" --verify-only
(ulimit -v 6291456; nice -n 10 "$PY" post01.py --source "$SOURCE" --snapshots "$SNAPSHOTS" --out "$OUT")
