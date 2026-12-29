import sys; from PIL import Image
fs = sys.argv[2:]; H = 1200; im = [Image.open(f).convert('RGB') for f in fs]; im = [i.resize((int(i.width*H/i.height), H)) for i in im]; o = Image.new('RGB', (sum(i.width for i in im), H)); x = 0
for i in im: o.paste(i, (x, 0)); x += i.width
o.save(sys.argv[1], quality=92)
