from pathlib import Path
import numpy as np
from scipy.io.wavfile import write
D=Path(__file__).parent;sr=22050;dur=48.;N=int(sr*dur);a=np.zeros((N,2),np.float64);rng=np.random.default_rng(17)
def mix(sig,t,amp,pan):
 idx=(int(t*sr)+np.arange(len(sig)))%N;g=np.array([np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)])
 for lag,level in [(0,1),(.137,.10),(.281,.065),(.479,.04),(.713,.025)]:
  ids=(idx+int(lag*sr))%N
  for ch in range(2):np.add.at(a[:,ch],ids,sig*amp*g[ch]*level)
def key(midi,t,amp=.22,pan=0,length=4.6):
 x=np.arange(int(sr*length))/sr;f=440*2**((midi-69)/12);atk=1-np.exp(-x/.014);s=np.zeros_like(x)
 for harmonic,level,decay in [(1,1,1.9),(2,.25,.8),(3,.10,.45),(4,.027,.26)]:s+=level*np.sin(2*np.pi*f*harmonic*x)*np.exp(-x/decay)
 s*=atk*np.minimum(1,(length-x)/.35);mix(s,t,amp,pan)
chords=[[48,55,59,64],[45,52,55,60],[41,48,52,57],[43,50,55,57]]
melody=[[76,74,71,67],[72,71,69,64],[69,72,76,74],[71,69,67,62]]
for bar in range(16):
 c=chords[bar%4];t=bar*3
 key(c[0]-12,t,.17,-.08,5.1)
 for k in range(4):key(c[k]+12,t+k*.375,.10,(-.45 if k%2 else .4),4)
 for k in [0,2,3]:
  if bar%4==3 and k==3:continue
  m=melody[bar%4][k]-(12 if bar>=8 else 0)
  key(m,t+.75*k+(.045 if k%2 else 0),.13 if k==0 else .095,.22*np.sin(bar+k),4.8)
 # Airy chord, muted and slowly swelling beneath the key notes.
 x=np.arange(int(sr*5.8))/sr;env=np.sin(np.pi*np.minimum(x/5.8,1))**1.4
 pad=sum(np.sin(2*np.pi*440*2**((m-69)/12)*x+.05*np.sin(2*np.pi*.3*x)) for m in c[1:])/3
 mix(pad*env,t,.033,-.35 if bar%2 else .35)
a=np.tanh(a*.8)
# Match the loop endpoint smoothly, without a hard splice.
k=512;ramp=(1-np.cos(np.linspace(0,np.pi,k)))/2;a[-k:]-=ramp[:,None]*(a[-1]-a[0])[None,:]
peak=np.max(np.abs(a));a*=.55/peak
write(D/'evening-paper.wav',sr,(a*32767).astype(np.int16))
import json
stats={'duration_seconds':dur,'sample_rate':sr,'channels':2,'peak':float(np.max(np.abs(a))),'rms':float(np.sqrt(np.mean(a*a))),'loop_boundary_jump':float(np.max(np.abs(a[-1]-a[0]))),'description':'Original generated instrumental: soft electric-piano harmonics, sparse melody, ambient chord bed. No existing recording used.'}
(D/'audio-check.json').write_text(json.dumps(stats,indent=2));print(stats)
