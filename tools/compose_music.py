"""Original Alif-ba score: one leitmotif, ten worlds. No samples or external service.
Composition and rendered audio: CC0-1.0. Synthesizer source follows repository license.
Render: python3 tools/compose_music.py (numpy, scipy, ffmpeg).
"""
from pathlib import Path
import subprocess, json
import numpy as np
from scipy.signal import butter, sosfilt
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'public/audio/music';OUT.mkdir(parents=True,exist_ok=True)
SR=44100;BPM=112;BEAT=60/BPM;BEATS=64;N=round(BEATS*BEAT*SR)
THEMES=[('Prairies','marimba','flute',0),('Plage','pluck','marimba',2),('Désert','pluck','flute',-3),('Forêt','pizz','flute',-2),('Neige','celesta','bell',5),('Volcan','pizz','marimba',-5),('Océan','harp','flute',0),('Nuages','flute','celesta',5),('Espace','bell','harp',2),('Friandises','marimba','celesta',3)]
MAJOR=[0,2,4,5,7,9,11];MINOR=[0,2,3,5,7,8,11]
# Four-bar original musical signature, repeated with a small answer at the end.
MELODY=[(0,0,.45),(.5,2,.4),(1,4,.9),(2.25,5,.4),(2.75,4,.85),(4,2,.45),(4.5,1,.4),(5,0,1.3),(6.75,1,.4),(7.25,2,.55),(8,4,.5),(8.75,5,.5),(9.5,4,.85),(11,2,.45),(11.5,1,.4),(12,1,.45),(12.5,2,.45),(13,4,.65),(14,1,.65),(15,0,.65)]
def note(n):return 440*2**((n-69)/12)
def instrument(kind,midi,dur,seed):
 rng=np.random.default_rng(seed);t=np.arange(round((dur+.35)*SR))/SR;f=note(midi)
 if kind in ('marimba','pizz','pluck','harp'):
  ratios={'marimba':[1,4,9.3],'pizz':[1,2,3,4,5],'pluck':[1,2,3,4,5,6],'harp':[1,2,3,4]}[kind]
  weights={'marimba':[1,.19,.035],'pizz':[1,.30,.15,.07,.03],'pluck':[1,.30,.18,.10,.04,.02],'harp':[1,.26,.12,.04]}[kind]
  y=sum(w*np.sin(2*np.pi*f*r*t)*np.exp(-t*(4+2*i)/max(dur,.15)) for i,(r,w) in enumerate(zip(ratios,weights)))
 elif kind in ('bell','celesta'):
  y=sum(w*np.sin(2*np.pi*f*r*t)*np.exp(-t*(3+i)/max(dur,.15)) for i,(r,w) in enumerate(zip([1,2,2.998,4.02],[1,.18,.08,.025])))
 else:
  breath=sosfilt(butter(2,[900,6000],fs=SR,btype='bandpass',output='sos'),rng.normal(0,.012,len(t)))
  phase=2*np.pi*f*(t+.00012*np.sin(2*np.pi*5*t));y=(np.sin(phase)+.10*np.sin(2*phase)+.035*np.sin(3*phase)+breath)
  y*=np.minimum(t/.045,1)*np.minimum(np.maximum(0,(dur+.12-t))/.16,1)
 y*=np.minimum(t/.008,1);y*=np.minimum(np.maximum(0,(len(t)/SR-t))/.04,1)
 return y

def render(k):
 name,lead,counter,transpose=THEMES[k];scale=MINOR if k==2 else MAJOR;base=72+transpose;mix=np.zeros((N,2));rng=np.random.default_rng(128+k)
 def add(y,start,gain,pan=0):
  i=round(start*SR);idx=(np.arange(len(y))+i)%N
  np.add.at(mix[:,0],idx,y*gain*np.sqrt((1-pan)/2));np.add.at(mix[:,1],idx,y*gain*np.sqrt((1+pan)/2))
 def deg(d,octave=0):return base+scale[d%7]+12*(d//7+octave)
 chords=[0,5,3,4]*4
 for b,root in enumerate(chords):
  start=b*4*BEAT
  # Warm bass and a restrained off-beat accompaniment.
  for off in [0,2]:add(instrument('pizz',deg(root,-2),.65,b*17+int(off)),start+off*BEAT,.15,-.08)
  for j,off in enumerate([.5,1.5,2.5,3.5]):
   d=root+[0,2,4,2][j];add(instrument('harp' if k in [6,7,8] else 'pluck',deg(d,-1),.6,b*31+j),start+off*BEAT,.075,.25 if j%2 else -.25)
  # Low, rounded kick; soft shaker adds movement without obscuring speech.
  for off in [0,2]:
   t=np.arange(int(.14*SR))/SR;phase=2*np.pi*(60*t+1.5*(1-np.exp(-35*t)));kick=np.sin(phase)*np.exp(-32*t);add(kick,start+off*BEAT,.07)
  for off in np.arange(.5,4,.5):
   t=np.arange(int(.055*SR))/SR;sh=sosfilt(butter(2,5000,fs=SR,btype='highpass',output='sos'),rng.normal(size=len(t)))*np.exp(-90*t)
   add(sh,start+off*BEAT,.009,.35 if off%1 else -.35)
 for phrase in range(4):
  for j,(off,d,duration) in enumerate(MELODY):
   # Same signature in every world; second half is gently varied.
   if phrase==3 and off==15:d=0
   y=instrument(lead,deg(d),duration*BEAT,1000+k*200+phrase*50+j)
   add(y,(phrase*16+off)*BEAT,.18*(.95+.08*rng.random()),-.10)
  for off,d in [(3.5,4),(7.5,2),(10.5,1),(15.5,4)]:
   add(instrument(counter,deg(d,0),.28,4000+k+int(off*10)),(phrase*16+off)*BEAT,.055,.22)
 # Quiet early reflections wrap across the bar boundary, preserving the loop.
 dry=mix.copy();mix+=np.roll(dry,int(.047*SR),axis=0)*.08;mix+=np.roll(dry[:,::-1],int(.093*SR),axis=0)*.045
 mix=sosfilt(butter(2,9500,fs=SR,output='sos'),mix,axis=0)
 mix-=np.mean(mix,axis=0);mix*=min(.14/max(np.sqrt(np.mean(mix*mix)),1e-8),.7/max(np.max(abs(mix)),1e-8))
 assert np.isfinite(mix).all() and np.max(abs(mix))<.8
 target=OUT/f'world-{k}.ogg'
 subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libvorbis','-q:a','3',str(target)],input=mix.astype('<f4').tobytes(),check=True)
 return {'world':k,'name':name,'file':target.name,'duration_seconds':round(N/SR,3),'bpm':BPM,'lead':lead,'counter':counter,'license':'CC0-1.0'}
if __name__=='__main__':
 rows=[render(k) for k in range(10)]
 (OUT/'manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 (OUT/'CREDITS.txt').write_text('Le chemin du renard — composition originale pour Alif Ba, 18 décembre 2026.\nDix arrangements d’un même motif, 112 BPM, boucles de 16 mesures.\nComposition et enregistrements synthétisés : CC0 1.0 https://creativecommons.org/publicdomain/zero/1.0/\nAucun extrait musical tiers ni échantillon de jeu existant. Aucun service payant.\nSource reproductible : tools/compose_music.py (synthèse instrumentale originale, numpy/scipy/ffmpeg).\n')
 print('10 original world themes rendered:',sum((OUT/r['file']).stat().st_size for r in rows),'bytes')
