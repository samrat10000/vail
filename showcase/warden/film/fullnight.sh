#!/bin/bash
# fullnight.sh OUT WxHxSPP   new scenes first, then the rest. Can be started again: finished shots are skipped
cd "$(dirname "$0")"; O="$1"; mkdir -p "$O"
CINE=$2 bash run.sh "$O" 7B 7P 7G 9H 9I 9J 9K 9L 9M 11A 11B 11C 11E 11F 11G 11H 11I 11J 11K 11T 11L 11M 11N 11O 11P 11Q 11R 10B 10C 10F 10G 10H 10D 10I 10E 10A >> "$O.log" 2>&1
bash night.sh "$O" $2
