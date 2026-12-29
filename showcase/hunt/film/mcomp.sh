#!/bin/bash
# TAG=m1 mcomp.sh N [JOBS]   finish every EXR of a shot to PNG (KEEP=1 keeps the EXR)
cd "$(dirname "$0")"; n=$1; D=../work/move/${TAG:-m}/$n; K="$(grep "^$n " comp.txt | cut -d' ' -f2- | tr -d '\r')"; export OPENBLAS_NUM_THREADS=1 K D n KEEP
ls $D | grep -E '^[0-9]+\.exr$' | sed 's/.exr//' | xargs -P ${2:-6} -I{} bash -c '[ -f $D/{}.png ] && exit; "$HOME/.cache/vail/venv/Scripts/python.exe" mcomp.py $n $D/{}.exr $D/{}.png $K && [ -z "$KEEP" ] && rm $D/{}.exr'
