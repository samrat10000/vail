"""Stereo cue sheet with two short taps and one long pull repeated at retrieval."""
import numpy as np,wave
from scipy.signal import butter,sosfilt
sr=48000
buf=np.zeros((60*sr,2))
rng=np.random.default_rng(271)
def add(t,d,l,f,g=None,attack=.01,pan=0,decay=3,noise=False):
 a=int(sr*t);n=min(len(buf)-a,int(d*sr));u=np.arange(n)/sr
 if noise:
  v=sosfilt(butter(2,[f,g],btype='band',fs=sr,output='sos'),rng.normal(size=n))
  v/=np.std(v)+.00001
 else:v=np.sin(2*np.pi*(f*u+.5*((g or f)-f)*u*u/d))
 env=np.minimum(1,u/attack)*np.minimum(1,(d-u)/min(.18,d*.21))*np.exp(-decay*u/d)
 buf[a:a+n]+=l*(env*v)[:,None]*[1-pan,1+pan]
def felt(t,f,level=.11):
 for j in [1,2,3,5]:add(t,4,level/j,f*j,f*j+.22,.017,j*.08-.2,4+j*.42)
for t,f in [(0,196),(.24,293.66),(2.2,329.63),(3.3,246.94),(5.4,196),(5.7,293.66),(7.13,392),(8.4,164.81),(10.24,246.94),(12.1,196),(13.22,146.83),(37.56,220),(38,329.63),(39.28,196),(51,196),(52,293.66),(57.88,196),(58.12,293.66)]:
 felt(t,f)
for t in [3,3.67,4.66,51.04,51.71,52.7]:
 add(t,.24,.033,450,5200,noise=True);add(t,.22,.045,540,110)
for p in [-.68,.68]:
 add(0,14,.009,300,3600,.5,p,0,True)
 add(13.53,33.95,.031,360,5600,.56,p,.1,True)
 add(50.3,7.61,.022,350,4200,2,p,.5,True)
for t,d,f in [(15.58,7,83),(19.2,4,72),(21,3,128),(23.15,3,82),(26,5,73),(31,5.9,57),(40.93,6.51,51),(45.7,1.76,140)]:
 add(t,d,.21,f,f*.51,.1,0,1.9)
 add(t,d,.081,39,f*2,.18,0,2,True)
for j,t in enumerate([14.2,14.65,15.1,23.22,23.56,23.9,24.18,24.46,24.81,25.16,*np.arange(26.82,30.97,.34),34.57,35.23,35.77,36.29,36.86]):
 add(t,.27,.143,100,34);add(t,.23,.04,380,3100,.008,.19*(-1)**j,4,True)
 if 26<t<31:add(t+.12,.18,.028,640,4450,.007,-.27,3,True)
for t in [28.95,31.47,47.84]:
 for k,hz in enumerate([880,659]):
  for j in [1,2,3]:add(t+.32*k,1.48,.103/j,hz*j,attack=.012,decay=5)
for t in [31.23,32.52,41.65,46.71]:
 add(t,.67,.065,200,2100,.35,.33,1,True)
for t in [27,27.69,28.38,29.07,29.76,30.45,43.36,44.26,45.16,46.06]:
 add(t,.45,.15,76,36);add(t+.16,.21,.061,95,57)
add(47.37,.34,.44,120,27);add(47.43,.25,.17,51,8300,noise=True)
for j in range(5):add(53.37+j*.15,2.55,.05,143+j*74,463+j*111,.56,0,1)
add(55.03,1.72,.15,120,36)
buf[-sr//2:]*=np.linspace(1,0,sr//2)[:,None]
with wave.open('../frames/audio.wav','wb') as w:
 w.setparams((2,2,sr,0,'NONE',''));w.writeframes((np.tanh(buf*1.72)*31700).astype('<i2').tobytes())
