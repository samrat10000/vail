#!/bin/bash
# reelsfull.sh   the full 1080x1920, 24 fps render of both vertical reels. Run it again after a stop: finished shots and frames are kept
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; O=../work/reels/full; mkdir -p $O; S=$O/state.txt; say() { echo "$(date '+%d %H:%M') $*" | tee -a $S; }
free() { df -BG --output=avail /c | tail -1 | tr -dc 0-9; }
"$PY" -c "import reels5, json; json.dump(reels5.segs('both'), open('$O/segs.json', 'w'))"
batch() { n=$1; shift
  for try in 1 2 3; do
    miss=; for i in "$@"; do [ -f $O/$i.mp4 ] || miss="$miss $i"; done; [ -z "$miss" ] && return 0
    [ "$(free)" -ge 8 ] || { say "STOP under 8 GB free"; exit 1; }
    say "start$miss (try $try)"; SEG=both BGCOMP=1 OPEN=1 RB=1 CFPS=24 CINE=1080x1920x$n bash run.sh $O $miss >> $O/log.txt 2>&1
  done
  for i in "$@"; do [ -f $O/$i.mp4 ] || say "FAILED $i"; done; }
batch 20 1J 1K 1L; batch 20 1P 1R; batch 12 7A 7B 7F; batch 12 9H 9C 9I; batch 12 9J 9K; batch 12 9N 9L 11B; batch 12 11C 11E 11G; batch 12 11H 11I 11K; batch 12 11T 11L 11M
for r in teaser change; do W=1080 CRF=16 "$PY" join5.py $r ../work/reels/$r-FULL.mp4 $O >> $O/join.txt 2>&1 && say "joined $r" || say "JOIN FAILED $r"; done; say END
