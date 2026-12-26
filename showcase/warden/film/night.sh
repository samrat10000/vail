#!/bin/bash
# night.sh OUT WxHxSPP   whole episode as moving film test. Finished shots are skipped, so it can be started again any time
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; O="$1"; mkdir -p "$O"
for n in 1 2 3 4 5; do
  [ $(df --output=avail -k /c | tail -1) -lt 3000000 ] && { echo "DISK LOW, stopped"; exit 1; }
  CINE=$2 bash run.sh "$O" >> "$O.log" 2>&1; [ $(ls "$O" | grep -c '^[0-9]*[A-Z].mp4$') -ge $($PY shots.py | head -1 | cut -d' ' -f1) ] && break; sleep 10
done
echo "clips $(ls "$O" | grep -c '^[0-9]*[A-Z].mp4$')"; grep -E "Traceback|Error" "$O.log" | sort | uniq -c | head -5
