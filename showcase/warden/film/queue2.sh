#!/bin/bash
# new opening as clips, then the last repaired clips with new faces and new phone text. Old versions are kept in r5v-old
cd "$(dirname "$0")"; mkdir -p ../work/r5v-old; L="$*"; for i in $L; do mv ../work/r5v/$i.mp4 ../work/r5v-old/ 2>/dev/null; done; rm -rf ../work/r5v/raw_*
OPEN=1 RB=1 CINE=768x432x14 bash run.sh ../work/r5v $L >> ../work/r5v/logQ2.txt 2>&1
