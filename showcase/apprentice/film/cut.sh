#!/bin/bash
# cut.sh FRAMES OUT.mp4   Joins the finished frames into the silent film, shots 1 to 7.
set -e; M=$1; O=$2; T="$(dirname "$O")/.cut"; mkdir -p "$T"; : > "$T/l.txt"
for n in 01 02 03 04 05 06 07; do
  ffmpeg -v error -y -framerate 24 -i "$M/${n}_%03d.png" -vf format=yuv420p -c:v libx264 -crf 15 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an "$T/$n.mp4"; echo "file '$n.mp4'" >> "$T/l.txt"
done
ffmpeg -v error -y -f concat -safe 0 -i "$T/l.txt" -c copy -movflags +faststart "$O"; rm -rf "${T:?}"
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,width,height,duration -of csv "$O"
