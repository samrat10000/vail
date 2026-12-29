#!/bin/bash
# cuts.sh TAG [N...] : renders only the start and the end of each shot, then cuts.py puts both sides of every cut together
export SET=2 TAG=$1 FPS=12; shift; TT=(0 2.2 2.0 1.8 3.0 3.4 3.0 3.2 2.0 3.6 5.0 2.2 3.0 2.0 3.2 4.4); export H="$(cd "$(dirname "$0")" && pwd)"
one() { n=$1; e=$2; a=$(awk "BEGIN{print $e-.46}"); SPAN=0:.42 bash "$H/move.sh" .22 5 $n; [ $n = 15 ] || SPAN=$a:9 bash "$H/move.sh" .22 5 $n; }; export -f one
for n in "${@:-1 2 3 4 5 6 7 8 9 10 11 12 13 14 15}"; do for m in $n; do echo "$m ${TT[$m]}"; done; done | xargs -P 3 -L 1 bash -c 'one $0 $1' 2>&1 | grep -v MOVED
