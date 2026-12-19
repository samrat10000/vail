#!/bin/bash
set -eu
python render/sound.py
ffmpeg -loglevel error -y -framerate 24 -i ../frames/%04d.ppm -i ../frames/audio.wav -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='“Now you have to come back.”':fontcolor=white:fontsize=25:shadowx=1:shadowy=2:box=1:boxcolor=black@0.48:boxborderw=10:x=(w-tw)/2:y=h*.83:enable='between(t,5.48,8.29)',format=yuv420p" -c:v libx264 -preset fast -crf 20 -maxrate 1950k -bufsize 2600k -threads 5 -c:a aac -b:a 128k -movflags +faststart dist/Red-Thread.mp4
