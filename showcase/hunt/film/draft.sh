#!/bin/bash
# TAG=d1 draft.sh SCALE SAMPLES [shots]   whole reel: GPU renders shot after shot, CPU finishes the frames of the shot before
cd "$(dirname "$0")"; export TAG; for n in ${3:-1 2 3 4 5 6 7 8 9 10 11}; do TAIL=1 bash mshot.sh $n $1 $2; bash mcomp.sh $n ${JOBS:-5} > /dev/null & done; wait
