#!/bin/bash
# sheet.sh TAG OUT [HEIGHT]: the four options side by side
cd "$(dirname "$0")"; "$HOME/.cache/vail/venv/Scripts/python.exe" - "$1" "$2" "${3:-900}" <<'P'
import sys,os
from PIL import Image
t,o,h=sys.argv[1],sys.argv[2],int(sys.argv[3]);w=h*9//16;S=Image.new('RGB',(4*w,h))
for i,k in enumerate(('wyrm','ray','roc','maw')):
    p=f'../work/{k}/{t}/out.png'
    if os.path.exists(p): S.paste(Image.open(p).resize((w,h),Image.LANCZOS),(i*w,0))
S.save(o,quality=92)
P
