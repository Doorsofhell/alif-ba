"""Shared place missions, real choices/paths, airy layouts and safe picture replay."""
import os,threading,ast
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i);html=html[:i]+'function answerNext(fn){window.next162=fn}\n'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+"window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};speechSynthesis.getVoices=()=>[{lang:'ar-SA',name:'Arabic'}];speechSynthesis.speak=u=>{window.held=u};speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start(g):
  p.evaluate('''g=>{ABT.vxStop();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',g);p.wait_for_timeout(120)
 report=p.evaluate('''()=>{const P=ABT.places,letters=ABT.ord(),seen=new Set();let guided=0,multiple=0;for(const l of letters){for(let r=0;r<12;r++){const m=P.mission(l,letters,4,r,1),rights=m.places.filter(p=>p.firstId===l.id);if(!rights.length)throw Error('Missing target '+l.id);if(m.guided)guided++;if(rights.length>1)multiple++;if(new Set(m.places.map(p=>p.atlas+':'+p.slot)).size!==m.places.length)throw Error('Duplicate art');for(const p of m.places){const base=p.sign.normalize('NFD').replace(/[\\u064b-\\u065f]/g,'').normalize('NFC');const normalized=base[0]==='أ'?'ا':base[0];if(normalized!==letters.find(l=>l.id===p.firstId).lettre)throw Error('Wrong initial '+p.id)}seen.add(l.id)}}const roads=letters.map(l=>P.road([260,800],[100,630],l.lettre,0));return{letters:seen.size,guided,multiple,roads:new Set(roads).size,items:P.items.length}}''')
 print('Bank checked',report,flush=True)
 assert report['letters']==28 and report['guided']==0 and report['multiple']>0 and report['roads']>=5,report
 # The city now uses direct building signs and a continuous trip; see test_city163.py.
 # Mystery picture repeats only the letter prompt. Answer images stay choice buttons.
 start('gm');p.locator('#gm .letter-hint').click();p.wait_for_timeout(80);assert p.locator('#gm .letter-hint img').get_attribute('data-image-replay') is None
 assert p.locator('#gm .gc img[data-image-replay]').count()==0
 # Standalone known images: shared exact mapping, keyboard, src updates and no hidden activation.
 p.evaluate('''()=>{ABT.hideAll();const box=document.createElement('div');box.id='replay-test';box.innerHTML='<img width="100" height="100" src="img/place-airport.svg">';document.body.append(box)}''');img=p.locator('#replay-test img');p.wait_for_function('document.querySelector("#replay-test img").hasAttribute("data-image-replay")');img.focus();p.keyboard.press('Enter');assert p.evaluate('held.text')=='مَطَار'
 img.evaluate("e=>e.src='img/place-school.svg'");p.wait_for_timeout(60);assert 'école' in img.get_attribute('aria-label');p.evaluate('window.held=null;window.events=[]');img.click();p.wait_for_timeout(120);assert p.evaluate("held?.text==='مَدْرَسَة'||events.some(e=>e.n==='playing')")
 p.evaluate("window.held=null;document.querySelector('#replay-test').hidden=true");img.dispatch_event('click');assert p.evaluate('held===null')
 # Existing image buttons retain their own action, without replay capture.
 p.evaluate('''()=>{const box=document.querySelector('#replay-test');box.hidden=false;box.innerHTML='<button onclick="window.oldClicked=(window.oldClicked||0)+1"><img src="img/place-airport.svg"></button>'}''');p.wait_for_timeout(60);assert p.locator('#replay-test img').get_attribute('data-image-replay') is None;p.locator('#replay-test button').click();assert p.evaluate('oldClicked')==1
 assert './places.js' in (ROOT/'dist/sw.js').read_text() and './image-replay.js' in (ROOT/'dist/sw.js').read_text()
 assert not errors,errors
 print('PASS:',report,'; shared word replay/keyboard/privacy/existing actions and precache; no JS errors.')
 b.close()
s.shutdown()
