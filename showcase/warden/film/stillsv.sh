#!/bin/bash
# stillsv.sh OUT SHOTS...   tall check stills for the reels. C=.1,.5 picks the moments
cd "$(dirname "$0")"; mkdir -p ../work/$1; CAT=${C:-.1,.35,.6,.85} OPEN=1 RB=1 CINE=360x640x10 bash run.sh ../work/$1 still "${@:2}" > ../work/$1/log.txt 2>&1
