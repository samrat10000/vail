"""cut5.py: every line of the scene from its best ElevenLabs take, cut at the words, long inner rests shortened"""
import json, wave, numpy as np
W=json.load(open('v5/words.json')); SR=44100
A,Ab,B,Bb,K,Kb,K2,L,T,Tb,R='Callum_05_34_32 Callum_05_34_32_b Callum_05_35_39 Callum_05_35_39_b Liam_05_38_25 Liam_05_38_25_b Liam_05_39_16 Lily_05_25_38 Matilda_05_43_05 Matilda_05_43_05_b Brian_05_44_38'.split()
P=[('9H_0',Ab,'The','me.'),('9J_0',Ab,'It','home.'),('9K_0',A,'Remember','me.'),('11G_0',A,'Mountains','me.'),('11G_1',Ab,'I','them.'),('11H_0',A,'I remembered','fly.'),('11H_1',Ab,'I had','before.'),('11K_0',A,'It hit','back.'),('11K_1',Ab,'And','taps.'),
('11M_0',B,'It is','rope,'),('11M_1',B,'and','rope.'),('11O_0',B,'Closed.','Closed.'),('11Q_0',B,'It bowed','time.'),('9M_0',B,'Got','you.'),('11E_1',B,"I've",'you.'),('11L_0',B,'Still','here.'),('11R_0',B,'Mira.','Mira.'),
('9N_0',K,'Where','he?'),('9M_1',Kb,'You were','dead.+'),('11C_0',Kb,'They','Vail!'),('11C_1',K,'He','fly?'),('11F_0',Kb,'Come','on!'),('11I_0',Kb,'Go','around!+'),('11J_0',K2,'No!','No!'),('11T_0',K2,'Still','there?'),('11P_1',K2,"He's",'carrier.'),('11Q_2',K2,'Where','go?'),
('9L_0',L,'That','carrier.'),('11E_0',L,'WE','FALLING!'),('11Q_1',L,'Its','too.'),('11B_0',T,'Hold','on!+'),('11F_1',T,'Everybody','Move!'),('11P_0',T,'What','he?'),('9I_0',R,'Down!','down!'),('11A_0',R,'It','us.'),('11E_2',R,'He','lift!'),('11N_0',R,'Pull!','Pull!+')]
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768
for n,k,a,b in P:
    w=W[k]; a=a.split(); i=next(i for i in range(len(w)) if [x[2] for x in w[i:i+len(a)]]==a); m=2 if b[-1]=='+' and len(b)>2 else 1; b=b.rstrip('+'); J=[j for j in range(i,len(w)) if w[j][2]==b]; j=J[m-1]
    x=rd('v5/%s.wav'%k); lo=0 if i==0 else int(((w[i-1][1]+w[i][0])/2)*SR); hi=len(x) if j==len(w)-1 else int(((w[j][1]+w[j+1][0])/2)*SR); y=x[lo:hi].copy()
    h=441; e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1)); on=np.flatnonzero(e>.007); s,t=max(0,on[0]-2),min(len(e),on[-1]+9); y=y[s*h:t*h]; e=e[s:t]>.007; keep=np.ones(len(y),bool); q=0; cap=34 if n not in ('11N_0',) else 16
    while q<len(e):
        r=q
        while r<len(e) and not e[r]: r+=1
        if r-q>cap and r<len(e): keep[(q+cap//2)*h:(r-cap//2)*h]=False
        q=max(r,q+1)
    y=y[keep]; f=min(300,len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f*3:]*=np.linspace(1,0,f*3); y=y/np.abs(y).max()*.8
    o=wave.open('emo/%s.wav'%n,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y*32767).astype(np.int16).tobytes()); o.close(); print(n,'%.2f'%(len(y)/SR),' '.join(c[2] for c in w[i:j+1]))
