"""cut6.py: split every ElevenLabs block into its script lines (word timings vs script), choose the better take, trim and level"""
import json, re, wave, numpy as np
from difflib import SequenceMatcher as SM
W=json.load(open('v6/words.json')); SR=44100; T={l.split('|')[0]:l.rstrip('\n').split('|')[2] for l in open('todo.txt',encoding='utf-8') if '|' in l}
S=[b.strip().split('\n') for b in open('sheets.txt',encoding='utf-8').read().split('## ')[1:]]; cnt={}; B={}; TAG={}
for b in S:
    who,_,ids=[x.strip() for x in b[0].split('|')]; cnt[who]=cnt.get(who,0)+1; n=cnt[who]
    k=(who+str(4 if who=='VO' and n==5 else 3 if who=='Kit' and n==4 else n)); ids=ids.split(); B.setdefault(k,[]).extend(ids)
    for i,t in zip(ids,re.findall(r'\[([^\]]+)\]',' '.join(b[1:]))): TAG[i]=t
NUM=[(r'11 ?,400','eleven thousand four hundred'),(r'9 ?,000','nine thousand'),(r',400','thousandfourhundred'),(r',000','thousand'),(r'\.9','pointnine'),(r'\b0\b','zero'),(r'\b9\b','nine'),(r'\b10\b','ten'),(r'\b11\b','eleven'),(r'\b8\b','eight'),(r'\b4\b','four')]
def num(s):
    for a,b in NUM: s=re.sub(a,b,s)
    return s
nz=lambda s: re.sub(r'[^a-z0-9]','',num(s.lower()).replace('vail','veil').replace('vale','veil').replace('meters','metres').replace('inez','ines'))
fil=lambda w: re.fullmatch(r'(a+h+|u+g*h+|o+h+|n?o+h+|a+r*g+h+)',nz(w)) is not None
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768
R={}
for k,ids in B.items():
    for s in 'ab':
        n='%s_%s'%(k,s)
        if n not in W: continue
        w=[x for x in W[n] if not fil(x[2])]; N=len(w); L=[nz(T[i]) for i in ids]; M=len(L); INF=9e9
        D=np.full((M+1,N+1),INF); P=np.zeros((M+1,N+1),int); D[0,0]=0
        for m in range(M):
            for j in range(N+1):
                if D[m,j]>=INF: continue
                for e in range(j+1,min(N,j+22)+1):
                    h=nz(''.join(x[2] for x in w[j:e])); c=D[m,j]+(1-SM(None,L[m],h,False).ratio())*(1+len(L[m])/20)
                    if c<D[m+1,e]: D[m+1,e]=c; P[m+1,e]=j
        e=N; C=[]
        for m in range(M,0,-1): j=P[m,e]; C.append((j,e)); e=j
        x=rd('v6/%s.wav'%n); q=int(.02*SR); en=np.sqrt((x[:len(x)//q*q].reshape(-1,q)**2).mean(1)); al=W[n]
        def cut(t0,t1):
            a=max(0,int((t0-.12)/.02)); b=min(len(en),max(a+1,int((t1+.12)/.02))); g=np.convolve(en,np.ones(3)/3,'same')[a:b]; lo=np.flatnonzero(g<=g.min()*1.6+1e-4); return (a+lo[len(lo)//2])*q
        for i,(j,e) in zip(ids,C[::-1]):
            a=al.index(w[j]); z=al.index(w[e-1]); lo=0 if a==0 else cut(al[a-1][1],al[a][0]); hi=len(x) if z==len(al)-1 else cut(al[z][1],al[z+1][0]); y=x[lo:hi]
            h=' '.join(c[2] for c in al[a:z+1]); r=SM(None,nz(T[i]),nz(h),False).ratio(); f=np.abs(np.fft.rfft(y[:SR*4])); hz=(f*np.fft.rfftfreq(len(y[:SR*4]),1/SR)).sum()/(f.sum()+1e-9)
            R.setdefault(i,[]).append((r,hz,s,y,h))
bad=[]
for i,c in R.items():
    top=max(x[0] for x in c); g=[x for x in c if x[0]>top-.06]; t=TAG.get(i,''); g.sort(key=lambda x:x[1],reverse=bool(re.search('shout|scream|excit|panic',t))); r,hz,s,y,h=g[0]; y=y.copy()
    q=441; e=np.sqrt((y[:len(y)//q*q].reshape(-1,q)**2).mean(1)); on=np.flatnonzero(e>max(.004,e.max()*.02)); a,z=max(0,on[0]-3),min(len(e),on[-1]+12); y=y[a*q:z*q]; e=e[a:z]>max(.004,e.max()*.02); keep=np.ones(len(y),bool); p=0
    while p<len(e):
        v=p
        while v<len(e) and not e[v]: v+=1
        if v-p>45 and v<len(e): keep[(p+22)*q:(v-22)*q]=False
        p=max(v,p+1)
    y=y[keep]; f=min(300,len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f*3:]*=np.linspace(1,0,f*3); y=y/np.abs(y).max()*.8
    o=wave.open('emo/%s.wav'%i,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y*32767).astype(np.int16).tobytes()); o.close()
    if r<.9: bad.append(i); print('CHECK',i,s,'%.2f'%r,'%.2fs'%(len(y)/SR),'|',T[i],'|',h)
print(len(R),'lines cut; missing',[i for i in T if i not in R])
