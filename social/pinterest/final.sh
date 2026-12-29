#!/bin/bash
# final.sh NAME SAMPLES [EV] [grade keys]: full size (2563x3844), one final at a time
cd "$(dirname "$0")"; n=$1; s=$2; shift 2; mkdir -p work/night
until mkdir work/night/.lock 2>/dev/null; do sleep 5; done; trap 'rmdir work/night/.lock' EXIT
TAG=fin bash poster.sh $n ${SIZE:-1.78} $s ${@:-1}
