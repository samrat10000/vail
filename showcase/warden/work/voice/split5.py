import wave, numpy as np, sys, glob, os
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768
def segs(x, n):
    """n pieces, cut in the n-1 longest quiet places"""
    h=441; e=np.sqrt(np.convolve((x[:len(x)//h*h].reshape(-1,h)**2).mean(1),np.ones(3)/3,'same')); on=e>.008; i=np.flatnonzero(on); g=[(b-a,a,b) for a,b in zip(i,i[1:]) if b-a>12]; g=sorted(sorted(g,reverse=True)[:n-1],key=lambda k:k[1]); c=[i[0]]+[k for _,a,b in g for k in (a+1,b)]+[i[-1]+1]; return [(c[k]*h,c[k+1]*h) for k in range(0,len(c),2)], sorted([round(k[0]/100,2) for k in g]), sorted([(b-a)/100 for a,b in zip(i,i[1:]) if b-a>12],reverse=True)[n-1:n+2]
if __name__=='__main__':
    N=dict(Lily=[3],Callum=[9,8],Liam=[6,4],Matilda=[3],Brian=[4])
    for v,ns in N.items():
        t=sorted({os.path.basename(f)[:-4].replace('_b','') for f in glob.glob('v5/%s_*.wav'%v)})
        for k,n in zip(t,ns):
            for s in ('','_b'):
                p='v5/%s%s.wav'%(k,s)
                if os.path.exists(p): x=rd(p); S,g,r=segs(x,n); print(k+s,'%.1fs'%(len(x)/44100),[round((b-a)/44100,2) for a,b in S],'cuts',g,'next',r)
