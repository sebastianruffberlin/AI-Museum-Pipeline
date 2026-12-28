#!/usr/bin/env bash
# Usage: bash run_gl03.sh /path/to/old_top10.json [private_run_root] [reference.jsonl]
set -euo pipefail
umask 077
HERE=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
if (( $# < 1 || $# > 3 )); then echo 'Usage: bash run_gl03.sh TOP10.json [new or resumed run directory] [optional canonical reference.jsonl]' >&2; exit 2; fi
SOURCE=$(realpath -- "$1")
ROOT=$(realpath -m -- "${2:-$HOME/ent_04a_gl03_$(date -u +%Y%m%dT%H%M%SZ)}")
REF=${3:-}
PYTHON=${PYTHON:-python3}
"$PYTHON" "$HERE/ent_04a_gl03.py" verify "$SOURCE"
mkdir -p "$ROOT"
chmod 700 "$ROOT"
exec 9>"$ROOT/run.lock"
flock -n 9 || { echo 'This run directory is locked'; exit 3; }
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false CUDA_VISIBLE_DEVICES='' HF_HUB_DISABLE_TELEMETRY=1 HF_HUB_DISABLE_XET=1 PYTHONUNBUFFERED=1 PYTHONNOUSERSITE=1
unset HF_HUB_OFFLINE TRANSFORMERS_OFFLINE
export HF_HOME="$ROOT/hf" PIP_CACHE_DIR="$ROOT/pip-cache"
mkdir -p "$HF_HOME" "$PIP_CACHE_DIR"
# Avoid changing the existing GL02 environment; pin the inference packages.
VENV="$ROOT/.venv"
if [[ ! -f "$ROOT/ENV_READY" ]]; then
    available=$(df -Pk "$ROOT" | awk 'NR==2 {print $4}')
    [[ "$available" =~ ^[0-9]+$ ]] && ((available >= 6291456)) || { echo 'At least 6 GiB free required before setup'; exit 4; }
    "$PYTHON" -m venv "$VENV"
    "$VENV/bin/python" -m pip install --no-input --index-url https://download.pytorch.org/whl/cpu 'torch==2.8.0+cpu'
    printf "%s\n" "torch==2.8.0+cpu" > "$ROOT/cpu-constraint.txt"
    "$VENV/bin/python" -m pip install --no-input --constraint "$ROOT/cpu-constraint.txt" --index-url https://pypi.org/simple 'gliner==0.2.31' 'glinerel-fast==0.1.1'
    "$VENV/bin/python" -m pip check
    "$VENV/bin/python" -m pip freeze > "$ROOT/packages.txt"
    touch "$ROOT/ENV_READY"
fi
"$VENV/bin/python" -m pip check
PY="$VENV/bin/python"
# Each candidate is a separate process, so its RAM is freed before the next.
# Limit the entire model download+inference process to 120 minutes each by default.
BUDGET=${GL03_TIMEOUT:-120m}
status=0
for model in sauerkraut relex; do
  if [[ -f "$ROOT/$model/COMPLETE.json" ]]; then
    echo "Already complete: $model (verified again on a resumed run)"
  fi
  echo "START $model"
  if timeout --kill-after=30s "$BUDGET" nice -n 10 "$PY" "$HERE/ent_04a_gl03.py" run --source "$SOURCE" --out "$ROOT/$model" --cache "$HF_HOME/hub" --model "$model" 2>&1 | tee -a "$ROOT/$model.log"; then
     echo "COMPLETE $model"
  else
     echo "FAILED OR TIMED OUT $model; preserve checkpoints and continue" >&2
     status=1
  fi
done
if [[ -n "$REF" ]]; then
    "$PY" "$HERE/ent_04a_gl03.py" compare "$ROOT" --reference "$REF" --source "$SOURCE" || status=1
else
    "$PY" "$HERE/ent_04a_gl03.py" compare "$ROOT" || status=1
fi
# Produce a private transfer package with predictions, logs, status and metadata only.
# No model weights, virtualenv, source corpus or credentials.
"$PY" - "$ROOT" "$status" <<'PY'
import json,sys,zipfile
from pathlib import Path
root=Path(sys.argv[1]); state={'status':'COMPLETE' if sys.argv[2]=='0' else 'PARTIAL_OR_FAILED','models':{n:(root/n/'COMPLETE.json').is_file() for n in ('sauerkraut','relex')}}
(root/'status.json').write_text(json.dumps(state,indent=2)+'\n')
files=[root/x for x in ('status.json','comparison.json','packages.txt','sauerkraut.log','relex.log')]
for n in ('sauerkraut','relex'):
    files.extend(root/n/x for x in ('run.json','predictions.jsonl','discarded.jsonl','summary.json','threshold_sweep.csv','COMPLETE.json'))
    if not state['models'][n]: files.extend((root/n/'checkpoints').glob('*/*/*.json'))
out=root/'ENT_04A_GL03_Ergebnisse.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for p in files:
        if p.is_file(): z.write(p,p.relative_to(root))
with zipfile.ZipFile(out) as z:
    if z.testzip() is not None: raise RuntimeError('ZIP error')
print('RESULT',out, state['status'])
PY
exit "$status"
