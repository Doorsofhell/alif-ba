"""City fits one screen; exact connected travel survives rounds, levels and reloads."""
import os,threading,ast
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i);html=html[:i]+'function answerNext(fn){window.nextCity=fn}\n'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+"window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};speechSynthesis.getVoices=()=>[{lang:'ar-SA',name:'Arabic'}];speechSynthesis.speak=u=>{window.held=u;setTimeout(()=>u.onend?.(),40)};speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start(d=1,n=1):
  p.evaluate('''([d,n])=>{ABT.vxStop();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.mm',{d,n,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.lvOpen('mm');document.querySelector('#lvd [data-d="'+d+'"]').click();document.querySelector('#lvg [data-n="'+n+'"]').click();document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',[d,n]);p.wait_for_timeout(100)
 def check_layout():
  p.wait_for_function("document.querySelectorAll('#msc .hs').length>0 && [...document.querySelectorAll('#msc .hs')].every(e=>e.getBoundingClientRect().width>0)")
  assert p.locator('#mm').evaluate('e=>e.scrollHeight<=e.clientHeight+1&&e.scrollWidth<=e.clientWidth+1'),p.locator('#mm').evaluate('e=>[e.scrollHeight,e.clientHeight]')
  assert p.locator('#mm .letter-pair,#mm .word-example,#mm .place-journey').count()==0
  assert p.locator('#msp').is_visible()
  area=p.locator('#msc').bounding_box();w=p.viewport_size['width'];h=p.viewport_size['height']
  assert area['y']>=0 and area['y']+area['height']<=h-75,(w,h,area)
  boxes=p.locator('#msc .hs').evaluate_all('es=>es.map(e=>e.getBoundingClientRect().toJSON())')
  for a in boxes:
   assert a['width']>=95 and a['height']>=110,(w,h,a)
   assert a['x']>=-1 and a['right']<=w+1 and a['y']>=area['y']-1 and a['bottom']<=area['y']+area['height']+2,(w,h,a,area)
  for i,a in enumerate(boxes):
   for c in boxes[i+1:]:assert a['right']<=c['x']+1 or c['right']<=a['x']+1 or a['bottom']<=c['y']+1 or c['bottom']<=a['y']+1,(w,h,'overlap',a,c)
  assert p.locator('#msc .place-sign text').evaluate_all('es=>es.every(e=>e.getBoundingClientRect().height>=22)')
 for w,h in [(320,568),(360,640),(390,844),(667,375),(844,390),(1024,768)]:
  p.set_viewport_size({'width':w,'height':h});start()
  for count in [3,4]:
   p.evaluate('''n=>{const s=ABT.states.mm;s.pool=ABT.ord();s.n=n;s.i=n===1?3:0;ABT.mRound()}''',count);p.wait_for_timeout(50);check_layout()
  print('Layout',w,h,'3/4 choices fit, no scroll',flush=True)
 p.set_viewport_size({'width':390,'height':844});start();previous=[0,0]
 for r in range(9):
  p.wait_for_function('!ABT.states.mm.awaiting')
  assert p.evaluate('ABT.states.mm.c.length')>=3
  assert p.evaluate('ABT.states.mm.i')==r
  assert p.evaluate('ABT.states.mm.stage.start')==previous
  good=r!=0
  k=p.evaluate('''good=>{const s=ABT.states.mm;return s.c.findIndex(l=>(l.id===s.t[s.i].id)===good)}''',good)
  end=p.evaluate('k=>{const d=ABT.states.mm.stage.destinations[k];return[d.x,d.y]}',k)
  p.locator(f'#msc .hs[data-k="{k}"]').click();p.wait_for_function('!!window.nextCity')
  assert p.evaluate('ABT.states.mm.travel.point')==end
  assert p.evaluate('ABT.states.mm.travel.steps')==r+1
  assert p.evaluate('ABT.states.mm.travel.legs.at(-1).from')==previous
  assert p.evaluate('ABT.states.mm.travel.legs.at(-1).to')==end
  assert p.evaluate('ABT.store.get("cityJourney.amir.1").point')==end
  assert p.evaluate('ABT.store.get("cityJourney.amir.1").facing===ABT.states.mm.travel.facing')
  check_layout()
  if good:
   expected=p.evaluate('k=>ABT.states.mm.places[k].sign',k);p.evaluate('ABT.vxStop();window.held=null;window.events=[]');p.locator(f'#msc .hs[data-k="{k}"]').click();p.wait_for_timeout(120)
   assert p.evaluate('held?.text')==expected or p.evaluate("events.some(e=>e.n==='playing')"),(expected,p.evaluate('held?.text'))
  previous=end;p.evaluate('const fn=nextCity;nextCity=null;fn()')
 assert '8/9' in p.locator('#mm .level-result:visible').inner_text()
 # Next level starts exactly where level one ended; replay keeps journey but not scores.
 p.locator('#mm .lvnx').click();p.wait_for_timeout(120)
 assert p.evaluate('ABT.states.mm.cf.n')==2
 assert p.evaluate('ABT.states.mm.stage.start')==previous
 assert p.evaluate('ABT.states.mm.travel.legs.length')==9
 assert p.evaluate('ABT.states.mm.score9.a.length')==0
 p.reload();p.wait_for_function('window.ABT && !document.querySelector("#spl")');start(1,2);assert p.evaluate('ABT.states.mm.stage.start')==previous
 # Difficulties and children keep independent trips.
 start(2,1);assert p.evaluate('ABT.states.mm.stage.start')==[0,0]
 # Result controls stay on screen, too.
 for w,h in [(320,568),(360,640),(844,390)]:
  p.set_viewport_size({'width':w,'height':h});start();p.evaluate('ABT.states.mm.first=8;ABT.states.mm.stars=8;ABT.states.mm.score9.a=Array(9).fill(true);ABT.finish.mm()');p.wait_for_timeout(80)
  assert p.locator('#mm').evaluate('e=>e.scrollHeight<=e.clientHeight+1')
  for button in p.locator('#mm .level-result .row button:visible').all():
   box=button.bounding_box();assert box['x']>=0 and box['y']>=0 and box['x']+box['width']<=w+1 and box['y']+box['height']<=h,(w,h,'result button clipped',box)
 p.set_viewport_size({'width':390,'height':844})
 # A real camera transition joins exact world coordinates; reduced motion disables it.
 start(1,2);p.emulate_media(reduced_motion='no-preference');p.evaluate('ABT.states.mm.travel.camera=[ABT.states.mm.travel.camera[0]+150,ABT.states.mm.travel.camera[1]+120];ABT.mDraw(true)')
 assert p.locator('#city-world').evaluate('e=>e.getAnimations().some(a=>a.effect.getTiming().duration===420)')
 p.wait_for_function('!ABT.states.mm.moving');check_layout()
 p.emulate_media(reduced_motion='reduce');p.evaluate('ABT.mDraw(true)');assert p.locator('#city-world').evaluate('e=>e.getAnimations().length===0')
 assert not errors,errors
 print('PASS: six layouts, no scrolling or duplicate panel; nine real rounds, exact connected path after failures/successes, next level and reload; separate difficulties; building replay and reduced motion; no JS errors.')
 b.close()
s.shutdown()
