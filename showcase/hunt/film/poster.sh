#!/bin/bash
# TAG=x VARS='[{...}]' poster.sh SCALE SAMPLES  -> work/poster/TAG/pN.exr + pN.png (quick look)
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; T="$H/../work/poster/${TAG:-a}"; mkdir -p "$T"; T="$(cd "$T" && pwd -W)"; export CPU=1
"$BLENDER" -b --factory-startup --python-exit-code 1 --python "$H/poster.py" -- "$T" $1 $2 "$H/../../../social/pinterest/night" > "$T/log.txt" 2>&1; grep -E 'Error|File .*line [0-9]+|^AT|^POSTER' "$T/log.txt" | tail -14
"$PY" - "$T" <<'P'
import sys, glob, numpy as np, OpenEXR; from PIL import Image
L=[]
for f in sorted(glob.glob(sys.argv[1]+'/p*.exr')):
    ch=OpenEXR.File(f,separate_channels=True).channels(); g=lambda q: next(v.pixels for k,v in ch.items() if k.endswith('Combined.'+q)).astype('f4')
    x=np.stack([g(q) for q in 'RGB'],-1); a=g('A')[...,None]; x=x+(1-a)*np.array([.10,.04,.22]); x=x*.8; x=np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)**(1/2.2); L.append(Image.fromarray((x*255).astype('u1')).resize((495,880),3))
o=Image.new('RGB',(500*len(L),880)); [o.paste(i,(k*500,0)) for k,i in enumerate(L)]; o.save(sys.argv[1]+'/v.jpg')
P
