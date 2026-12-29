#!/bin/bash
# runs full-size renders one after another: each line of work/night/queue.txt is "VARS name samples"; stops at END
cd "$(dirname "$0")"; q=work/night/queue.txt
while true; do l=$(head -1 $q 2>/dev/null); [ -z "$l" ] && { sleep 10; continue; }; [ "$l" = END ] && break; sed -i 1d $q; set -- $l; n=${@: -2:1}; s=${@: -1}; mkdir -p work/night/$n; env ${@:1:$#-2} bash final.sh $n $s 1 local=1 con=.2 sat=1.1 grain=.2 > work/night/$n/fin.log 2>&1; echo "$(date +%H:%M) $n $(tail -n 1 work/night/$n/fin.log)" >> work/night/queue.done; done
