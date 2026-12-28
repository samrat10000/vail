#!/bin/bash
# reelsextra.sh   the extra full-quality frames for the beat-matched teaser. Run again after a stop
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; O=../work/reels/full2
go() { n=$1; shift; for t in 1 2 3; do m=; for i in "$@"; do [ -f $O/$i.mp4 ] || m="$m $i"; done; [ -z "$m" ] && return; echo "$(date +%H:%M) start$m"; SEG=extra BGCOMP=1 OPEN=1 RB=1 CFPS=24 CINE=1080x1920x$n bash run.sh $O $m; done; }
go 20 1J 1K 1L 1P; go 12 7A 7B 9N; go 12 11C 11L; echo "$(date +%H:%M) END"
