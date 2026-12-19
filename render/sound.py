"""Original stereo cue track, 48 kHz. Seeded Foley layers follow edit.js."""
import numpy as np,wave
from scipy.signal import butter,sosfilt
sr=48000
buf=np.zeros((42*sr,2))
rng=np.random.default_rng(271)
def add(t,d,l,f,g=None,attack=.01,pan=0,decay=3,noise=False):
 a=int(sr*t);n=min(len(buf)-a,int(d*sr));u=np.arange(n)/sr
 if noise:
  v=sosfilt(butter(2,[f,g],btype='band',fs=sr,output='sos'),rng.normal(size=n))
  v/=np.std(v)+.00001
 else:v=np.sin(2*np.pi*(f*u+.5*((g or f)-f)*u*u/d))
 env=np.minimum(1,u/attack)*np.minimum(1,(d-u)/min(.18,d*.21))*np.exp(-decay*u/d)
 buf[a:a+n]+=l*(env*v)[:,None]*[1-pan,1+pan]
for t,f in [(0,196),(.24,293.66),(2.2,329.63),(3.3,246.94),(5.4,196),(5.7,293.66),(7.13,392),(8.4,164.81),(35,196),(36,293.66),(39.7,196)]:
 for j in [1,2,3,5]:add(t,4,.12/j,f*j,f*j+.22,.017,j*.08-.2,4+j*.42)
for t in [2.7,3.34,4.21]:
 add(t,.24,.033,450,5200,noise=True);add(t,.22,.045,540,110)
for p in [-.68,.68]:
 add(0,10,.009,300,3600,.5,p,0,True)
 add(9.53,21.98,.031,360,5600,.56,p,.1,True)
 add(34.3,7.61,.022,350,4200,2,p,.5,True)
for t,d,f in [(11.58,7,83),(15.44,4,72),(17.6,2,128),(20,7,57),(27.7,3.88,51),(30.2,1.32,140)]:
 add(t,d,.24,f,f*.51,.1,0,1.9)
 add(t,d,.087,39,f*2,.18,0,2,True)
for t in [10.2,10.65,11.1,17.7,18.04,18.38,18.66,18.94,19.29,19.64,23.57,24.23,24.77,25.29,25.86]:
 add(t,.27,.175,100,34);add(t,.23,.042,380,3100,.008,.16,4,True)
for t in [19.47,31.83]:
 for k,hz in enumerate([880,659]):
  for j in [1,2,3]:add(t+.32*k,1.48,.127/j,hz*j,attack=.012,decay=5)
for t in [20.23,21.52,28.55,30.87]:
 add(t,.67,.065,200,2100,.35,.33,1,True)
add(31.38,.34,.44,120,27);add(31.43,.25,.17,51,8300,noise=True)
for j in range(5):add(36.72+j*.15,2.55,.05,143+j*74,463+j*111,.56,0,1)
add(38.56,1.72,.15,120,36)
with wave.open('../frames/audio.wav','wb') as w:
 w.setparams((2,2,sr,0,'NONE',''));w.writeframes((np.tanh(buf*1.72)*31700).astype('<i2').tobytes())
