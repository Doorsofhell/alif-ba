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
 assert report['letters']==28 and report['guided']>0 and report['multiple']>0 and report['roads']>=5,report
 start('mm')
 assert p.locator('#mm').get_attribute('aria-label')=='La ville des lettres'
 assert p.locator('#mais').inner_text()=='La ville des lettres'
 assert p.locator('#mm>.gtl').inner_text()=='La ville des lettres'
 for w,h in [(390,844),(360,640),(844,390)]:
  p.set_viewport_size({'width':w,'height':h});p.wait_for_timeout(120)
  for count in [1,3,4]:
   p.evaluate('''n=>{const s=ABT.states.mm;s.pool=ABT.ord();s.n=n;s.i=n===1?3:0;ABT.mRound()}''',count)
   assert p.locator('#msc .hs').count()==count
   assert p.locator('#mm').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   assert p.locator('#mm .place-sign text').evaluate_all('es=>es.every(e=>e.getBoundingClientRect().height>=18)')
   boxes=[]
   for choice in p.locator('#msc .hs').all():
    choice.scroll_into_view_if_needed();box=choice.bounding_box();assert box['width']>=100 and box['height']>=100,(w,box)
   # Compare SVG coordinates, independent of scrolling.
   boxes=p.locator('#msc .hs').evaluate_all('es=>es.map(e=>({x:+e.getAttribute("x"),y:+e.getAttribute("y"),w:+e.getAttribute("width"),h:+e.getAttribute("height")}))')
   for i,a in enumerate(boxes):
    for other in boxes[i+1:]:assert a['x']+a['w']<=other['x'] or other['x']+other['w']<=a['x'] or a['y']+a['h']<=other['y'] or other['y']+other['h']<=a['y'],(w,count,'overlapping choices')
   assert p.locator('#msc .rd').evaluate_all("es=>es.every(e=>Number.isFinite(e.getTotalLength())&&e.getTotalLength()>150)")
 p.set_viewport_size({'width':390,'height':844});start('mm')
 # Nine actual rounds, including a failure, guided destinations and multiple valid destinations.
 guided=0
 for r in range(9):
  print('Round',r,flush=True)
  assert p.evaluate('ABT.states.mm.i')==r
  if r==2:p.evaluate('()=>{const s=ABT.states.mm;s.t[s.i]=ABT.ord().find(l=>l.id===24);s.pool=ABT.ord();ABT.mRound()}')
  if p.evaluate('ABT.states.mm.guided'):guided+=1
  good=p.evaluate('''()=>{const s=ABT.states.mm;return s.c.map((l,k)=>l.id===s.t[s.i].id?k:-1).filter(k=>k>=0)}''')
  if r==0:
   bad=p.evaluate('''()=>{const s=ABT.states.mm;return s.c.findIndex(l=>l.id!==s.t[s.i].id)}''');p.locator(f'#msc .hs[data-k="{bad}"]').click();p.wait_for_function('!!window.next162');p.evaluate('const fn=next162;next162=null;fn()');continue
  if r==2:assert len(good)==2,good
  k=good[-1];expected=p.evaluate('k=>ABT.states.mm.places[k].arabe',k);p.locator(f'#msc .hs[data-k="{k}"]').click();p.wait_for_selector('#mm .word-example:not([hidden])');assert p.locator('#mm .word-example b').inner_text()==expected
  # Hide the speaker: the revealed image replays its own word once, never the question.
  p.evaluate("ABT.vxStop();document.querySelector('#msp').style.display='none';window.events=[];window.held=null")
  img=p.locator('#mm .word-example img');assert img.get_attribute('data-image-replay') is not None;img.click();p.wait_for_timeout(80)
  assert p.evaluate('held?.text')==expected or p.evaluate("events.some(e=>e.n==='playing')"),(expected,p.evaluate('held?.text'))
  p.wait_for_function('!!window.next162');p.evaluate("document.querySelector('#msp').style.display='';const fn=next162;next162=null;fn()")
 assert guided==2,guided
 assert '8/9' in p.locator('#mm .level-result:visible').inner_text()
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
 print('PASS:',report,'; nine rounds, alternate valid choices, two guided rounds, word replay/keyboard/privacy/existing actions, three layouts, precache; no JS errors.')
 b.close()
s.shutdown()
