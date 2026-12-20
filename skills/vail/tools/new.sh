#!/bin/bash
# new.sh PROJECT_FOLDER REEL_NAME [sky|cliff]   Start a reel: copies only the film code (about 100 KB). Textures stay in the skill.
# sky = the flying engine of SKYBREAK (default, most flexible), cliff = the night engine of MOONFALL
set -e; D="$(cd "$(dirname "$0")/.." && pwd)"; O="$1/showcase/$2/film"; [ -e "$O" ] && { echo "$O already exists"; exit 1; }
case "${3:-sky}" in sky) F=skybreak;; cliff) F=moonfall;; *) echo "sky or cliff"; exit 1;; esac; mkdir -p "$O"
for f in "$D/engine/$F/film"/*; do [ -f "$f" ] && cp "$f" "$O/"; done
[ $F = moonfall ] && cp -r "$D/engine/moonfall/film/tex" "$O/"; echo "$O"
