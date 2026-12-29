from PIL import Image
o = Image.new('RGB', (2160, 1836)); D_ = '../work/foes/'
for i, f in enumerate('ABC'): o.paste(Image.open(D_+f+'-full.png').convert('RGB').resize((720, 1080)), (i*720, 0)); o.paste(Image.open(D_+f+'-face.png').convert('RGB').resize((720, 1080)).crop((0, 160, 720, 916)), (i*720, 1080))
o.save(D_+'sheet.jpg', quality=92)
