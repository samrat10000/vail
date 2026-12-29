#!/bin/bash
# board.sh TAG OUT COLS HEIGHT
cd "$(dirname "$0")"; "$HOME/.cache/vail/venv/Scripts/python.exe" - "$@" <<'P'
import sys,os
from PIL import Image,ImageDraw,ImageFont
t,o,c,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);w=h*9//16;L=[n for n in range(1,12)];S=Image.new('RGB',(c*(w+6),-(-len(L)//c)*(h+6)),(12,12,14));f=ImageFont.truetype('C:/Windows/Fonts/impact.ttf',h//16)
for i,n in enumerate(L):
    p=f'../work/shots/{t}/{n}.png'
    if os.path.exists(p): im=Image.open(p).convert('RGB').resize((w,h),3);ImageDraw.Draw(im).text((8,4),str(n),font=f,fill='white',stroke_width=2,stroke_fill='black');S.paste(im,(i%c*(w+6),i//c*(h+6)))
S.save(o,quality=92)
P
