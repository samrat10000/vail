#!/bin/bash
# sheet.sh OUT.jpg W [TAG]   the four giants side by side
/c/Users/cross/.cache/vail/venv/Scripts/python.exe - "$@" <<'PY'
import sys; from PIL import Image; w=int(sys.argv[2]); t=sys.argv[3] if len(sys.argv)>3 else 'c1'; h=w*16//9; im=Image.new('RGB',(4*w,h))
for k in range(4): im.paste(Image.open(f'freefall/work/shots/{t}/{k+1}.png').convert('RGB').resize((w-4,h),3),(k*w,0))
im.save(sys.argv[1],quality=92)
PY
