#!/bin/bash
# TAG=b lanes.sh SCALE SAMPLES N...   two frames at a time, then the sheet
cd "$(dirname "$0")"; sc=$1; sa=$2; shift 2; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'echo "$(timeout ${LIM:-200} bash shot.sh {} '$sc' '$sa' 2>&1 | grep -v "^$" | sed "s/^/{}: /")"'
bash board.sh 1 1
