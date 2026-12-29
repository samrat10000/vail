#!/bin/bash
# story.sh TAG OUT   numbered storyboard sheet with time codes and one line per shot
cd "$(dirname "$0")"; "$HOME/.cache/vail/venv/Scripts/python.exe" - "$@" <<'P'
import sys
from PIL import Image, ImageDraw, ImageFont
t, o = sys.argv[1:3]
S = [('0-2 s', 'He races at us. Eyes open behind him.'), ('2-5 s', 'From above: it rises under him.'), ('5-7.5 s', 'Wall run. The jaws snap.'), ('7.5-9.5 s', 'From inside its mouth.'), ('9.5-12 s', 'Down on the water, full speed.'), ('12-14 s', 'He stops. Silence.'),
     ('14-16 s', 'One fist. The chain drops.'), ('16-19 s', 'The chain takes the snout.'), ('19-22 s', 'He pulls it out of the sky.'), ('22-25 s', 'It hits the river.'), ('25-27 s', 'Town safe behind. The eye opens.')]
w, h, g, b = 540, 960, 18, 96; c = 4; f = lambda n, z: ImageFont.truetype('C:/Windows/Fonts/'+n, z)
I = Image.new('RGB', (c*(w+g)+g, 130+3*(h+b+g)), (12, 13, 16)); d = ImageDraw.Draw(I)
d.text((g+4, 26), 'THE HUNT', font=f('impact.ttf', 76), fill='white'); d.text((340, 60), '27 seconds, 11 shots', font=f('segoeui.ttf', 40), fill=(150, 190, 220))
for i, (a, s) in enumerate(S):
    x = g+i%c*(w+g); y = 130+i//c*(h+b+g); I.paste(Image.open(f'../work/shots/{t}/{i+1}.png').convert('RGB').resize((w, h), 3), (x, y))
    d.text((x+4, y+h+6), f'{i+1}   {a}', font=f('segoeuib.ttf', 32), fill=(140, 205, 255)); d.text((x+4, y+h+46), s, font=f('segoeui.ttf', 30), fill='white')
I.save(o, quality=92)
P
