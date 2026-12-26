#!/bin/bash
# after the running batch: opening check without pictures, opening stills, then the last repaired clips
cd "$(dirname "$0")"; until grep -q "ALLDONE\|Traceback" ../work/r5v/log9.txt; do sleep 10; done; sleep 15; mkdir -p ../work/r5v-old ../work/o1; O="1J 1K 1L 1M 1N 1O 1P 1Q 1R 1S"
DRY=2 OPEN=1 RB=1 CINE=512x288x8 bash run.sh ../work/o1 $O > ../work/o1/dry.txt 2>&1
CAT=.12,.5,.88 OPEN=1 RB=1 CINE=512x288x8 bash run.sh ../work/o1 still $O > ../work/o1/log.txt 2>&1
