from PIL import Image,ImageDraw,ImageFont
import sys
r='out/'+sys.argv[1]
def sheet(name,prefix,labels):
 imgs=[Image.open(r+prefix+str(i+int(prefix=='action'))+'.png').convert('RGBA') for i in range(len(labels))]
 w,h=imgs[0].size
 im=Image.new('RGB',(w*len(imgs),h+54))
 d=ImageDraw.Draw(im)
 for i,(pic,label) in enumerate(zip(imgs,labels)):
  x=i*w;d.rectangle((x,0,x+w,h+54),fill=['#eee7e3','#e2dedf'][i%2])
  im.paste(pic,(x,0),pic)
  d.text((x+.5*w,h+18),label,font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',20),anchor='mm',fill='#34272c')
 im.save('out/Beret-'+name+'.png')
sheet('turnaround','turn',['Front','Three-quarter','Right','Back','Left'])
sheet('looks','wear',['01    Midnight','02    Vintage wine','03    Charcoal','04    Short layers'])
sheet('faces','exp',['Portrait','Calm','Laugh','Sad','Tears','Surprise','Brave'])
sheet('poses','action',['Portrait','Arms bent','Step','Grip'])
im=Image.open(r+'hero.png').convert('RGBA')
bg=Image.new('RGB',im.size,'#eae2df');bg.paste(im,(0,0),im);bg.save('out/Beret-portrait.png')
