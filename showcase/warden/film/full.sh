#!/bin/bash
# full.sh   the final render, 1920x1080, 24 fps. Reads work/full/ready.txt (one shot id each line, only shots that passed the check).
# Every finished frame stays on disk until its shot is joined, so after a stop it continues at the next frame. One GPU job at a time. Stops below 8 GB free disk.
cd "$(dirname "$0")"; O=../work/full; mkdir -p $O; SPP=${SPP:-12}; SPP1=${SPP1:-20}   # the opening (1J-1S) has rain and a crowd that flicker at 12
free() { df -BG --output=avail /c | tail -1 | tr -dc 0-9; }
mkdir -p $O/jobs $O/jobs-done
job() { local j; for j in $O/jobs/*.sh; do [ -f "$j" ] || return; echo "$(date +%F\ %T) check job $(basename $j)" >> $O/state.txt; bash "$j" >> $O/jobs.txt 2>&1; mv "$j" $O/jobs-done/; [ "$1" = all ] || return; done; }   # one small check job between two batches, so the card never does two things
while :; do
  L=(); while read -r i; do i=${i%$'\r'}; [ -n "$i" ] && [ ! -f $O/$i.mp4 ] && L+=("$i"); done < $O/ready.txt; [ ${#L[@]} = 0 ] && ls $O/jobs/*.sh >/dev/null 2>&1 && { job all; continue; }; [ ${#L[@]} = 0 ] && { echo "$(date +%F\ %T) all ready shots are done" >> $O/state.txt; break; }
  [ "$(free)" -lt 8 ] && { echo "$(date +%F\ %T) STOPPED: less than 8 GB free" >> $O/state.txt; exit 2; }
  o=0; [[ ${L[0]} =~ ^1[J-S]$ ]] && o=1; B=(); for i in "${L[@]}"; do k=0; [[ $i =~ ^1[J-S]$ ]] && k=1; [ $k = $o ] && B+=("$i"); [ ${#B[@]} = 2 ] && break; done; n=$SPP; [ $o = 1 ] && n=$SPP1; a=$(ls $O/*.mp4 $O/raw_*/*.png 2>/dev/null | wc -l); echo "$(date +%F\ %T) start ${B[*]} | left ${#L[@]} | free $(free) GB" >> $O/state.txt
  BGCOMP=1 OPEN=1 RB=1 CFPS=24 CINE=1920x1080x$n bash run.sh $O "${B[@]}" >> $O/log.txt 2>&1
  b=$(ls $O/*.mp4 $O/raw_*/*.png 2>/dev/null | wc -l); if [ "$a" = "$b" ]; then f=$((${f:-0}+1)); sleep 60; [ $f -ge 3 ] && { echo "$(date +%F\ %T) STOPPED: three tries without a new frame" >> $O/state.txt; exit 3; }; else f=0; fi
  job
done
