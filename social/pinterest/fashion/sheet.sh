W=$1; for x in "A double" "B double" "C double" "C single"; do set -- $x; "$PY" fashion/card.py $W $1 $2 $W/$1-$2.png & done; wait
"$PY" -c "
from PIL import Image
n=['C-double','C-single','B-double','A-double'];I=[Image.open('$W/'+q+'.png') for q in n];w,h=I[0].size;i=Image.new('RGB',(w*4,h))
for k,q in enumerate(I): i.paste(q,(w*k,0))
i.resize((1920,720)).save('$W/sheet.png')"
