"""Original short non-musical game effects; no external samples."""
from pathlib import Path
import tempfile,subprocess
import numpy as np
from scipy.io.wavfile import write
R=22050;out=Path(__file__).resolve().parents[1]/'public/audio/effects';out.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(144)
t=np.arange(int(R*.12))/R
pop=.42*np.sin(2*np.pi*(380*t-1000*t*t))*np.exp(-45*t)+.06*rng.normal(size=len(t))*np.exp(-65*t)
t=np.arange(int(R*.65))/R
steam=np.zeros(len(t))
for start in [0,.28]:
 u=np.maximum(t-start,0);env=np.where(t>=start,np.exp(-u*16)*(1-np.exp(-u*150)),0);steam+=.17*rng.normal(size=len(t))*env+.12*np.sin(2*np.pi*(580*t+30*np.sin(t*8)))*env
with tempfile.TemporaryDirectory() as d:
 for name,x in [('pop',pop),('chuff',steam)]:
  x[:100]*=np.linspace(0,1,100);x[-100:]*=np.linspace(1,0,100)
  f=Path(d)/'effect.wav';write(f,R,np.int16(np.clip(x,-.8,.8)*32767));subprocess.run(['ffmpeg','-v','error','-y','-i',str(f),'-c:a','libvorbis','-q:a','4',str(out/(name+'.ogg'))],check=True)
print('Created pop and chuff effects')
