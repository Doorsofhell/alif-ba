"""Phrase curriculum, non-revealing replay, real quiz choices and responsive art/text."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(e.stack));p.emulate_media(reduced_motion='reduce')
 p.add_init_script(INIT+"window.spoken=[];window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};speechSynthesis.getVoices=()=>[{lang:'ar-SA',name:'Arabic'},{lang:'fr-FR',name:'French'}];speechSynthesis.speak=u=>{spoken.push({text:u.text,lang:u.lang});u.onstart?.();setTimeout(()=>u.onend?.(),40)};speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i);html=html[:i]+'function answerNext(fn){window.nextPhraseQuestion=fn}\n'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'));p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 report=p.evaluate('''()=>{const out=[];for(let d=1;d<=3;d++)for(let n=1;n<=10;n++){const allowed=new Set(ABT.phrases.levels.slice(0,n).flatMap(l=>l.ids));for(const r of ABT.xuBuild(d,n)){if(!allowed.has(r.k)||!r.c.includes(r.k)||new Set(r.c).size!==r.c.length||new Set(r.c.map(k=>ABT.phrases.items[k].group)).size!==r.c.length)throw Error('Invalid choices');}out.push([d,n])}return out}''');assert len(report)==30
 def start(d,n=10):
  p.evaluate('''([d,n])=>{if(ABT.X)ABT.xClose();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.xu',{d,n,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.lvOpen('xu');document.querySelector('#lvd [data-d="'+d+'"]').click();document.querySelector('#lvg [data-n="'+n+'"]').click();document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',[d,n]);p.wait_for_timeout(350)
 for w,h in [(360,640),(390,844),(844,390)]:
  p.set_viewport_size({'width':w,'height':h})
  for d in [1,2,3]:
   start(d)
   over=p.evaluate('''()=>{const failures=[];for(let k=0;k<55;k++){const s=ABT.X,r=s.t[0];s.i=0;r.k=k;r.revealed=false;r.c=[k,...ABT.phrases.items.filter(p=>p.group!==ABT.phrases.items[k].group).slice(0,3).map(p=>p.id)];ABT.phraseDraw();for(const el of document.querySelectorAll('#xu .phrase-choice')){const a=el.getBoundingClientRect(),t=el.querySelector('b,.phrase-caption'),r=t.getBoundingClientRect();if(a.width<48||a.height<48||a.x<0||a.right>innerWidth+1||a.bottom>innerHeight-65||r.bottom>a.bottom+1||r.top<a.top-1||t.scrollWidth>t.clientWidth+2)failures.push({k,a:a.toJSON(),r:r.toJSON(),text:t.textContent})}const hero=document.querySelector('#xu .phrase-hero').getBoundingClientRect();const choices=document.querySelector('#xu .xa').getBoundingClientRect();if(hero.right>choices.left+1&&hero.left<choices.right-1&&hero.bottom>choices.top+1&&hero.top<choices.bottom-1)failures.push({k,hero:'overlap'})}return failures}''')
   assert not over,(w,d,over[:3])
   # Use an unrecorded expression for deterministic speech hooks, and real buttons.
   p.evaluate('''()=>{const r=ABT.X.t[0];r.k=10;r.c=[10,0,1,7];r.revealed=false;ABT.phraseDraw();spoken.length=0}''')
   if d==2:
    p.locator('#xu .phrase-hero').click();p.wait_for_timeout(150)
    assert p.evaluate("spoken.length&&spoken.every(x=>x.lang.startsWith('fr'))"),'Arabic answer leaked in situation mode'
    assert p.locator('#xu .phrase-translation').is_hidden()
   p.locator('#xu [data-k="10"]').click(force=True);p.wait_for_timeout(150)
   assert p.locator('#xu .phrase-translation').inner_text()=='Excuse-moi'
   assert p.locator('#xu .phrase-learned').count()==1
   p.wait_for_function("spoken.some(x=>x.lang.startsWith('ar'))",timeout=4000)
   p.locator('#xu .phrase-hero').click();p.wait_for_timeout(100)
   assert p.locator('#xu>.persistent-title').inner_text()=="Phrases d'usage"
   if w in [390,844]:p.screenshot(path=f'/tmp/phrases159-checked-{w}-{d}.png')
   start(d,1);p.locator('#xu .phrase-translation').wait_for(state='hidden')
   wrong=p.evaluate('ABT.X.t[0].c.find(k=>k!==ABT.X.t[0].k)');p.locator(f'#xu [data-k="{wrong}"]').click(force=True)
   assert p.locator('#xu .phrase-translation').is_hidden()
 # Reduced motion keeps Arabic text visible without paint boxes.
 assert p.locator('#xu .phrase-reading .pfw').count()==0 or p.locator('#xu .phrase-reading .pfw').first.evaluate("e=>getComputedStyle(e).backgroundImage==='none'")
 # Speech events control the shared word fill; new media must decode in the browser.
 p.emulate_media(reduced_motion='no-preference');start(1,1)
 p.evaluate("ABT.X.t[0].k=10;ABT.phraseDraw();window.held=null;speechSynthesis.speak=u=>{held=u};document.querySelector('#xu .phrase-hero').click()")
 p.wait_for_function('window.held')
 assert p.locator('#xu .pfw').first.evaluate("e=>getComputedStyle(e).backgroundClip==='text'&&getComputedStyle(e).animationPlayState==='paused'")
 p.evaluate('held.onstart()');assert p.locator('#xu .phrase-reading.reading').count()==1
 p.evaluate('held.onend()');assert p.locator('#xu .phrase-reading.read-done').count()==1
 durations=p.evaluate("""async()=>{const c=new AudioContext();return Promise.all(['00','01','05','07','17','43','44'].map(async n=>{const r=await fetch('audio/speech/phrases159/'+n+'.mp3'),b=await c.decodeAudioData(await r.arrayBuffer());return b.duration}))}""");assert all(.15<d<8 for d in durations)
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: 55 scenes/texts × 3 modes × 3 sizes; 30 level curricula; replay privacy, correct-only translation, Arabic playback, wrong answers, stable title and reduced motion.')
