"""present2.py TAG : the fifteen new frames with time and one line, four to a page"""
import sys; from PIL import Image, ImageDraw, ImageFont
T = '../work/shots/'+sys.argv[1]; B = ImageFont.truetype('C:/Windows/Fonts/impact.ttf', 60); S = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 27)
L = [('0-2 s', 'Night. A gold light far away. Camera flies to it'), ('2-4 s', 'He opens his arms, all his swords come out'), ('4-6 s', 'He swings his arm and throws them'), ('6-9 s', 'Veil flies through the swords, breaks one'), ('9-12 s', 'They clash, again and again'), ('12-15 s', 'Chain on his arm. Veil swings him away'), ('15-18 s', 'The Eclipse rises alone, out of the clouds'), ('18-20 s', 'His fist drives Veil down'), ('20-24 s', 'The dive. Both enemies chase him'), ('24-29 s', 'Both hit at once. Veil fights both'), ('29-31 s', 'Trapped under the fist, swords all round'), ('31-34 s', 'RAGE AURA'), ('34-36 s', 'Punch one: the sword villain breaks'), ('36-39 s', 'Punch two: the ring of the Eclipse breaks'), ('39-44 s', 'He walks away. The portal opens')]
w, h = 648, 1152
for p in range(4):
    n_ = [n for n in range(p*4+1, min(p*4+5, 16))]; o = Image.new('RGB', (w*2+12, (h+70)*((len(n_)+1)//2)), (8, 8, 10)); d = ImageDraw.Draw(o)
    for i, n in enumerate(n_): x, y = i % 2*(w+12), i//2*(h+70); o.paste(Image.open(f'{T}/{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (x, y)); d.text((x+18, y+8), str(n), font=B, fill='white', stroke_width=5, stroke_fill='black'); d.text((x+12, y+h+6), L[n-1][0], font=S, fill=(120, 180, 255)); d.text((x+12, y+h+34), L[n-1][1], font=S, fill=(235, 235, 235))
    o.save(f'{T}/FRAMES-{p+1}.jpg', quality=92)
