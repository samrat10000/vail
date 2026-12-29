# crops.sh SCALE SAMPLES : head, sleeve, belt and leg windows of the full figure, rendered at the same time
i=0; for c in ".28,.12,.74,.50" ".04,.36,.78,.66" ".25,.58,.80,.92"; do i=$((i+1)); (CROP=$c CPU=1 bash fashion.sh $1 $2 work/fashion/c$i C full | grep -v DONE; "$PY" - $i $c <<'P'
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]; i,c=sys.argv[1:3]; import subprocess
from PIL import Image
subprocess.run([sys.executable,'fashion/card.py',f'work/fashion/c{i}','C','single',f'work/fashion/c{i}/s.png'],check=True,stdout=subprocess.DEVNULL)
m=Image.open(f'work/fashion/c{i}/s.png'); a=[float(v) for v in c.split(',')]; W,H=m.size; m.crop((int(a[0]*W),int((a[1]+.05)*H),int(a[2]*W),int((a[3]+.05)*H))).save(f'work/fashion/z{i}.png')
P
) & done; wait
