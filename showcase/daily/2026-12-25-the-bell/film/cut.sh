#!/bin/bash
# cut.sh FRAMES OUTDIR   Joins the finished frames into the silent 8-second film, makes the 720p phone copy and the cover.
set -e; M=$1; O=$2; mkdir -p "$O"; T="$O/.seq"; rm -rf "$T"; mkdir -p "$T"; i=0
for n in 01 02 03 04 05; do for f in $(ls "$M" | grep "^${n}_" | sort); do ln -s "$(cd "$M" && pwd)/$f" "$T/$(printf %04d $i).png"; i=$((i+1)); done; done
echo "frames: $i"
ffmpeg -v error -y -framerate 24 -i "$T/%04d.png" -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart "$O/reel.mp4"
ffmpeg -v error -y -i "$O/reel.mp4" -vf scale=720:1280:flags=lanczos -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -an -movflags +faststart "$O/reel-720p.mp4"
rm -rf "$T"; ls -la "$O"/reel*.mp4
