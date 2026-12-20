#!/bin/bash
# cut.sh FRAMES OUT.mp4   Joins the finished frames into the silent 30-second film. 13 opens out of the white of the cloud he falls into.
set -e; M=$1; O=$2; T="$(dirname "$O")/.cut"; mkdir -p "$T"; : > "$T/l.txt"
for n in 01 02 03 90 60 70 12 80 13; do
  V="format=yuv420p"; [ $n = 13 ] && V="fade=t=in:st=0:d=0.35:color=white,$V"
  ffmpeg -v error -y -framerate 24 -i "$M/${n}_%03d.png" -vf "$V" -c:v libx264 -crf 15 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an "$T/$n.mp4"; echo "file '$n.mp4'" >> "$T/l.txt"
done
ffmpeg -v error -y -f concat -safe 0 -i "$T/l.txt" -c copy -movflags +faststart "$O"; rm -rf "${T:?}"
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,width,height,duration -of csv "$O"
