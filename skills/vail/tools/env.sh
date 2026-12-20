# source this first:  source ~/.claude/skills/vail/tools/env.sh
# Finds Blender, ffmpeg and the skill's own Python (kept outside temp folders so it survives clean-ups).
export VAIL="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -W 2>/dev/null || pwd)"
export VAIL_ENGINE="$VAIL/engine"
_u="${USERPROFILE:-$HOME}"; _u="${_u//\\//}"; _v="$_u/.cache/vail/venv"
if [ -x "$_v/Scripts/python.exe" ]; then PY="$_v/Scripts/python.exe"; else PY="$_v/bin/python"; fi; export PY
if [ -z "$BLENDER" ]; then for _b in "/c/Program Files/Blender Foundation/Blender 4.5/blender.exe" "/c/Program Files/Blender Foundation"/Blender*/blender.exe "$(command -v blender)" /Applications/Blender.app/Contents/MacOS/Blender; do [ -x "$_b" ] && { BLENDER="$_b"; break; }; done; fi; export BLENDER
[ -x "$PY" ] || echo "vail: Python not set up. Run tools/setup.sh (it downloads about 120 MB of Python packages, so ask first)."
[ -n "$BLENDER" ] || echo "vail: Blender 4.2 or newer not found. Set BLENDER=path."
command -v ffmpeg >/dev/null || echo "vail: ffmpeg not found."
