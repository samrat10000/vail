#!/bin/bash
# join.sh : approved old frames + the new ones, sound, phone copy, checks
cd "$(dirname "$0")/../work"; source ../../../skills/vail/tools/env.sh; J=chase/final3/J; mkdir -p $J; cp chase/final/R2/*.png $J/; cp chase/final3/R/[0-9][0-9][0-9].png $J/; echo "frames $(find $J -name '*.png' | wc -l) new $(find chase/final3/R -name '[0-9][0-9][0-9].png' | wc -l)"
"$PY" - <<'PY'
import numpy as np; from PIL import Image
J='chase/final3/J'; L=[np.asarray(Image.open(f'{J}/{i:03d}.png').convert('L').resize((108,192),3),float) for i in range(636)]; d=np.array([0]+[abs(L[i]-L[i-1]).mean() for i in range(1,636)]); m=np.array([x.mean() for x in L]); print('size',Image.open(J+'/200.png').size)
for a in (167,238,360): print('join',a,'steps',np.round(d[a-3:a+4],1),'light',np.round(m[a-3:a+3],1))
print('dark frames',[i for i in range(636) if m[i]<4]); o=[]
for i in range(1,635):
    if d[i]>4*max(np.median(d[max(1,i-6):i+7]),1): o.append((i,round(i/24,2),round(d[i],1)))
print('jumps',o); up=np.diff(m); s=[i for i in range(1,634) if abs(up[i])>25]; print('strong light changes',[(round(i/24,2),round(up[i])) for i in s])
ix=[*range(168,238,9),*range(362,636,17)]; w,h=216,384; sh=Image.new('RGB',(w*8,h*((len(ix)+7)//8)))
for k,i in enumerate(ix): sh.paste(Image.open(f'{J}/{i:03d}.png').convert('RGB').resize((w,h),3),(k%8*w,k//8*h))
sh.save('SHEET-v3.jpg',quality=90)
PY
ffmpeg -y -v error -framerate 24 -i $J/%03d.png -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 THE-HUNT-1080-v3-silent.mp4
ffmpeg -y -v error -i THE-HUNT-1080-v3-silent.mp4 -i THE-HUNT-sound.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 26.5 -movflags +faststart THE-HUNT-1080-FINAL.mp4
ffmpeg -y -v error -i THE-HUNT-1080-FINAL.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slow -b:v 7600k -maxrate 9000k -bufsize 14M -pix_fmt yuv420p -c:a copy -movflags +faststart THE-HUNT-FINAL-phone.mp4
ls -la THE-HUNT-*v3* THE-HUNT-*FINAL*; for f in THE-HUNT-1080-FINAL.mp4 THE-HUNT-FINAL-phone.mp4; do ffprobe -v error -show_entries format=duration:stream=codec_type,nb_frames,width,height $f | grep = | tr '\n' ' '; echo; done; echo JOINED
