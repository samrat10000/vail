#!/bin/bash
# export.sh SCENE NUMBER-NAME : full PNG to VEIL-pins, upload JPG to refs/up
cd "$(dirname "$0")"; "$HOME/.cache/vail/venv/Scripts/python.exe" night/tojpg.py work/night/$1/fin/out.png refs/up/$1.jpg; cp work/night/$1/fin/out.png "/c/Users/cross/Downloads/VEIL-pins/$2.png"; ls -la refs/up/$1.jpg | awk '{print $5,$9}'
