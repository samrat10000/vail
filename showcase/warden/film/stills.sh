#!/bin/bash
cd "$(dirname "$0")"; mkdir -p ../work/$1; CAT=${C:-.12,.5,.88} OPEN=1 RB=1 CINE=640x360x10 bash run.sh ../work/$1 still "${@:2}" > ../work/$1/log.txt 2>&1
