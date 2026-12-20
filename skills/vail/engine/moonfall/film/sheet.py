"""sheet.py DIR OUT HEIGHT shots...  Contact sheet, six across."""
import sys,glob
from PIL import Image
d,out,h=sys.argv[1],sys.argv[2],int(sys.argv[3]);L=[]
for n in sys.argv[4:]:
    m=Image.open(glob.glob(f'{d}/{int(n):02}-*.png')[0]);L.append(m.resize((h*9//16,h),Image.LANCZOS))
c=min(6,len(L));w=h*9//16+6;o=Image.new('RGB',(c*w-6,(len(L)+c-1)//c*(h+6)-6),(8,10,16))
for i,m in enumerate(L):o.paste(m,(i%c*w,i//c*(h+6)))
o.save(out)
