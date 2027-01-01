from PIL import Image,ImageDraw,ImageFont
import sys
r='out/'+sys.argv[1]
def sheet(suffix,keys,labels,cols):
 w,h=Image.open(r+keys[0]+'.png').size
 im=Image.new('RGB',(w*cols,(h+48)*(len(keys)//cols)))
 d=ImageDraw.Draw(im)
 for i,key in enumerate(keys):
  x=i%cols*w;y=(i//cols)*(h+48)
  a=Image.open(r+key+'.png').convert('RGBA')
  d.rectangle((x,y,x+w,y+h+48),fill=['#efe6df','#e2dcdb'][(i+i//cols)%2])
  im.paste(a,(x,y),a)
  d.text((x+w/2,y+h+16),labels[i],font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',19),fill='#34272a',anchor='mm')
 im.save('out/Girl-'+suffix+'.png')
if sys.argv[-1]=='chin':
 sheet('chin-D',['chin4','chin5'],['D   Original','D   Softer curve'],2)
else:
 for style in ['Long','Bun']:
  sheet(style+'-360',[style+str(i) for i in range(8)],['Front','45°','Side','135°','Back','225°','Side','315°'],4)
 sheet('layers',['high','back','loose','clean'],['Crown','Back layers','Long hair','Bun without curls'],2)


 sheet('poses',['pose'+str(i) for i in range(4)],['Rest','Elbows','Step','Grip'],4)
 sheet('styles',['style'+str(i) for i in range(3)],['Bun','Ponytail','Layered waves'],3)
 for n,i in [('front','Bun0'),('side','Bun2'),('back','Bun4'),('face','face')]:
  im=Image.open(r+i+'.png').convert('RGBA')
  bg=Image.new('RGB',im.size,'#efe6df');bg.paste(im,(0,0),im);bg.save('out/Girl-'+n+'.png')
