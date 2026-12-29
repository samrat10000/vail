#!/bin/bash
# how close does it sound to the reference? (CPU only)   hear.sh FILE MAINSTART DROPSTART
S="C:/Users/cross/AppData/Local/Temp/claude/s/621387043284/scratchpad"; E=/c/Users/cross/studio/_tools/earshot/earshot_venv/Scripts/python.exe; export CUDA_VISIBLE_DEVICES="" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONIOENCODING=utf-8
ffmpeg -v error -y -ss $2 -t 11 -i "$1" "$S/$4xm.wav"; ffmpeg -v error -y -ss $3 -t 11 -i "$1" "$S/$4xd.wav"
(timeout 100 $E -m earshot ab "$S/$4xm.wav" "$S/rmain.wav" 2>/dev/null | head -4 | cut -c1-300 > "$S/$4h1") & (timeout 100 $E -m earshot ab "$S/$4xd.wav" "$S/rdrop.wav" 2>/dev/null | head -4 | cut -c1-300 > "$S/$4h2") & wait
timeout 100 $E -m earshot realness "$S/$4xm.wav" "$S/$4xd.wav" 2>/dev/null | command grep xm > "$S/$4h3"; cat "$S/$4h1" "$S/$4h2" "$S/$4h3"
