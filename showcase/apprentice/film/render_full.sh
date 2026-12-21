# THE APPRENTICE full render: 648 frames, 1080x1920, resumable (frames already on disk are skipped)
cd "$(dirname "$0")"; mkdir -p ../work/full
source ~/.claude/skills/vail/tools/env.sh; W=$(cd ../work/full && pwd -W)
for c in $(seq 0 48 647); do
  todo=""; for f in $(seq $c $((c+47))); do [ $f -lt 648 ] && [ ! -s ../work/full/$(printf %04d $f).png ] && todo="$todo $f"; done
  [ -z "$todo" ] && continue
  APSHOTS=ap_reel.py "$BLENDER" -b --factory-startup --python stills.py -- $W 1 24 $todo >> ../work/full/log.txt 2>&1
  echo "chunk $c done: $(ls ../work/full/*.png | wc -l) frames"
done
cd ../work/full; n=$(ls [0-9]*.png | wc -l); echo "frames $n"
ffmpeg -y -loglevel error -framerate 24 -i %04d.png -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -movflags +faststart ../../apprentice.mp4 && ls -la ../../apprentice.mp4
