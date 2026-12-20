#!/bin/bash
# small.sh FILM.mp4 OUT.mp4   720p copy for the phone, under 30 MB
set -e; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1" | tr -d '\r'); B=$(awk "BEGIN{b=26*8192/$D; print int(b>6500?6500:b)}")
ffmpeg -v error -y -i "$1" -vf scale=720:1280:flags=lanczos -c:v libx264 -b:v ${B}k -maxrate $((B*3/2))k -bufsize $((B*2))k -preset slow -pix_fmt yuv420p -an -movflags +faststart "$2"; ls -lh "$2" | awk '{print $5, $9}'
