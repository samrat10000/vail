#!/bin/bash
# [GPU=1] [TAG=a] beast.sh SCALE SAMPLES N...   one picture per giant -> showcase/freefall/work/shots/TAG/N.png
H="$(cd "$(dirname "$0")" && pwd)"; a=$1; b=$2; shift 2; for n in "$@"; do SET=c TAG=${TAG:-c1} bash "$H/../../freefall/film/shot.sh" $n $a $b; done
