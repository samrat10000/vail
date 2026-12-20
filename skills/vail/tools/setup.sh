#!/bin/bash
# One-time setup: makes the skill's Python in ~/.cache/vail/venv. Downloads packages from PyPI, so get the user's OK first.
set -e; H="${USERPROFILE:-$HOME}"; H="${H//\\//}"; V="$H/.cache/vail/venv"; D="$(cd "$(dirname "$0")" && pwd)"
python -m venv "$V"; P="$V/Scripts/python.exe"; [ -x "$P" ] || P="$V/bin/python"
"$P" -m pip install -q -r "$D/requirements.txt"; "$P" -c "import moderngl,OpenEXR,scipy,PIL;c=moderngl.create_standalone_context();print('ok',c.info['GL_RENDERER'])"
