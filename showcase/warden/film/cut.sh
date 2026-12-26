#!/bin/bash
# cut.sh CLIPS AUDIO OUT   joins the shots in story order, burns subtitles and slot labels, adds the mix
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; C="$(cd "$1" && pwd -W)"; A="$(cd "$2" && pwd -W)"; O="$3"
"$PY" -c "import shots,sys;[print(\"file '%s/%s.mp4'\"%(sys.argv[1],q['id'])) for q in shots.SH]" "$C" | tr -d '\r' > "$A/list.txt"; O="$(cd "$(dirname "$O")" && pwd -W)/$(basename "$O")"; cd "$2"
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i mix.wav -vf "scale=1280:720:flags=lanczos,ass=rough.ass" -r 24 -c:v h264_nvenc -preset p5 -cq 27 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "$O"; ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$O"
