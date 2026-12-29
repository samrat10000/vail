"""present.py TAG : shot frames with number, second and one line, four to a page"""
import sys; from PIL import Image, ImageDraw, ImageFont
T = '../work/shots/'+sys.argv[1]; B = ImageFont.truetype('C:/Windows/Fonts/impact.ttf', 60); S = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 27)
L = [('0-2 s', 'A sword drops on him from space. He catches it.'), ('2-5 s', 'The Seraph opens all her swords'), ('5-9 s', 'He runs along her sword'), ('9-12 s', 'Storm. They clash in the dark'), ('12-15 s', 'His chain takes a sword from her'), ('15-18 s', 'The sky opens. The Eclipse is here'), ('18-21 s', 'A stone fist drives him down'), ('21-26 s', 'Through a tower, floor after floor'), ('26-29 s', 'He runs down the glass'), ('29-32 s', 'Two against one, above the street'), ('32-34 s', 'Her swords go into the giant'), ('34-37 s', 'He drives the giant into the street'), ('37-41 s', 'Everything hangs. He walks through'), ('41-44 s', 'All falls. A third light opens')]
w, h = 648, 1152
for p in range(4):
    n_ = [n for n in range(p*4+1, min(p*4+5, 15))]; o = Image.new('RGB', (w*2+12, (h+70)*((len(n_)+1)//2)), (8, 8, 10)); d = ImageDraw.Draw(o)
    for i, n in enumerate(n_): x, y = i % 2*(w+12), i//2*(h+70); o.paste(Image.open(f'{T}/{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (x, y)); d.text((x+18, y+8), str(n), font=B, fill='white', stroke_width=5, stroke_fill='black'); d.text((x+12, y+h+6), L[n-1][0], font=S, fill=(120, 180, 255)); d.text((x+12, y+h+34), L[n-1][1], font=S, fill=(235, 235, 235))
    o.save(f'{T}/FRAMES-{p+1}.jpg', quality=92)
