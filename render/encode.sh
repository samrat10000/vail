#!/bin/bash
set -eu
python render/sound.py
# Keep subtitles in the same shot manifest as the live player.
node --input-type=module <<'JS'
import {dialogue} from './dist/edit.js'
import fs from 'node:fs'
const draw=dialogue.map(([a,b,line])=>"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='"+line+"':fontcolor=white:fontsize=34:shadowx=1:shadowy=2:box=1:boxcolor=black@0.46:boxborderw=12:x=(w-tw)/2:y=h*.82:enable='between(t,"+a+","+b+")'")
fs.writeFileSync('../frames/grade',draw.join(',')+',format=yuv420p')
JS
ffmpeg -loglevel error -y -framerate 24 -i ../frames/%04d.ppm -i ../frames/audio.wav -filter_script:v ../frames/grade -t 60 -c:v libx264 -preset fast -crf 19 -maxrate 2800k -bufsize 3500k -threads 6 -c:a aac -b:a 144k -movflags +faststart dist/Red-Thread.mp4
