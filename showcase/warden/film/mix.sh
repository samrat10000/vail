#!/bin/bash
# voices, subtitles and the real-sound mixes for the whole episode with the new opening. Run after any change of words or lengths
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; export OPEN=1 RB=1 NOMUSIC=1; "$PY" sound.py ../work/audio7 || exit 1
for x in "ep-a 1J 6J" "ep-b 7A 9D" "scene 9H 11R" "ep-c 10A 10E"; do set -- $x; "$PY" sfx5.py ../work/audio6o/$1.wav $2 $3; done
