#!/bin/bash
# setup-cloud.sh: day-zero setup for a cloud machine with no graphics card (tested 2026-12-24 on 4 CPU cores, 15 GB RAM, Ubuntu).
# blender.org downloads were blocked from that machine, so Blender 4.5 LTS comes as the bpy module from PyPI (Python 3.11).
# Makes ~/.cache/vail/venv (the PY that tools/env.sh expects) and ~/bin/blender, a stand-in for "blender -b --factory-startup --python X -- args".
set -e
command -v python3.11 >/dev/null || { echo "needs python3.11 for bpy 4.5"; exit 1; }
V="$HOME/.cache/vail/venv"; [ -x "$V/bin/python" ] || python3.11 -m venv "$V"
"$V/bin/pip" install -q bpy==4.5.18 numpy scipy pillow moderngl OpenEXR
# software OpenGL for the shader passes (moderngl): Mesa EGL, no X display
if ! ldconfig -p | grep -q libEGL.so.1; then (apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq libegl1 libgl1-mesa-dri libegl-mesa0 libgles2) >/dev/null; fi
SP=$("$V/bin/python" -c "import site;print(site.getsitepackages()[0])")
cat > "$SP/vail_egl.py" <<'PYEOF'
# headless: moderngl standalone contexts use EGL (Mesa llvmpipe) instead of X11
try:
    import moderngl as _m
    _o = _m.create_standalone_context
    def _c(*a, **k):
        k.setdefault('backend', 'egl'); return _o(*a, **k)
    _m.create_standalone_context = _c
except Exception: pass
PYEOF
echo "import vail_egl" > "$SP/vail_egl.pth"
mkdir -p "$HOME/bin"; cat > "$HOME/bin/blender" <<'SHEOF'
#!/bin/bash
PY=~/.cache/vail/venv/bin/python; S=""; R=()
while [ $# -gt 0 ]; do case "$1" in -b|--background|--factory-startup) shift;; --python) S="$2"; shift 2;; --) R=("$@"); break;; *) R+=("$1"); shift;; esac; done
exec "$PY" "$S" "${R[@]}"
SHEOF
chmod +x "$HOME/bin/blender"
"$V/bin/python" -c "import bpy, moderngl; c = moderngl.create_standalone_context(); print('ok', bpy.app.version_string, c.info['GL_RENDERER'])"
echo "Now: export BLENDER=~/bin/blender CPU=1; source skills/vail/tools/env.sh"
