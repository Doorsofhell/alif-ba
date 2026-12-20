"""Shared trident, generous route area and avatar facing in actual movement."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page();p.add_init_script(INIT+"window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};speechSynthesis.getVoices=()=>[{lang:'ar-SA',name:'Arabic'}];speechSynthesis.speak=u=>setTimeout(()=>u.onend?.(),30);speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));");errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.emulate_media(reduced_motion='reduce');p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start():
  p.evaluate("ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.lvOpen('mm');document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()")
 for w,h in [(320,568),(360,640),(390,844),(667,375),(844,390),(1024,768)]:
  p.set_viewport_size({'width':w,'height':h});start()
  for n in [3,4]:
   p.evaluate('n=>{ABT.states.mm.n=n;ABT.mRound()}',n);p.wait_for_timeout(60)
   r=p.evaluate('''()=>{const m=ABT.states.mm,s=m.stage,c=s.camera;return{middle:s.start[0]-c[0],width:s.W,rise:s.start[1]-Math.max(...s.destinations.map(p=>p.y)),forkGap:s.start[1]-s.fork[1],arms:s.destinations.every(p=>p.y<s.fork[1]-15),pieces:s.roadPieces.length,shared:s.paths.every(d=>d.startsWith(s.stem)),boxes:[...document.querySelectorAll('#msc .hs')].map(e=>e.getBoundingClientRect().toJSON())}}''')
   assert abs(r['middle']-r['width']/2)<1 and r['shared'] and r['arms'] and r['pieces']==n+1,r
   assert r['rise']>=60 and r['forkGap']>=24,(w,h,r)
   assert p.locator('#mm').evaluate('e=>e.scrollHeight<=e.clientHeight+1&&e.scrollWidth<=e.clientWidth+1')
   for a in r['boxes']:assert a['width']>=95 and a['height']>=110 and a['x']>=-1 and a['right']<=w+1 and a['top']>=0 and a['bottom']<=h-65,(w,h,a)
   p.screenshot(path=f'/tmp/trident165-{w}-{n}.png')
  print(w,h,': centered fork, raised destinations and 3/4 readable choices',flush=True)
 variants=p.evaluate('''()=>{const P=ABT.places;return new Set(Array.from({length:8},(_,i)=>P.stage(P.journey(null),390,614,['ب','م','س'],i,false).paths.join('|'))).size}''');assert variants==8,variants
 p.set_viewport_size({'width':390,'height':844});start();p.wait_for_function('!ABT.states.mm.awaiting');p.evaluate('ABT.states.mm.routeVariant=1;ABT.mDraw()')
 # Test the direction against actual adjacent points along both forward and return walks.
 checked=p.evaluate('''()=>{const s=ABT.states.mm;let count=0;for(let k=0;k<s.c.length;k++)for(const back of[false,true]){const path=document.querySelector('#mr'+k),f=ABT.places.walkFrames(path,back,1),L=path.getTotalLength();for(let i=0;i<=40;i++){const a=path.getPointAtLength(L*(back?1-Math.max(0,i-1)/40:Math.max(0,i-1)/40)),b=path.getPointAtLength(L*(back?1-Math.min(40,i+1)/40:Math.min(40,i+1)/40)),dx=b.x-a.x;if(Math.abs(dx)>.8&&f.turns[i].transform!==`scaleX(${dx<0?-1:1})`)throw Error('Backwards walk');if(f.turns[i].easing!=='steps(1,end)')throw Error('Squashing turn');count++}}return count}''');assert checked==246,checked
 left=p.evaluate('ABT.states.mm.stage.destinations.findIndex(p=>p.x<ABT.states.mm.stage.start[0]-50)');right=p.evaluate('ABT.states.mm.stage.destinations.findIndex(p=>p.x>ABT.states.mm.stage.start[0]+50)');assert left>=0 and right>=0
 p.emulate_media(reduced_motion='no-preference');p.evaluate('k=>{window.walk165=ABT.mWalk(k)}',left);p.wait_for_selector('#mm.walk')
 for _ in range(3):
  p.wait_for_timeout(200);matrix=p.locator('#city-facing').evaluate('e=>new DOMMatrix(getComputedStyle(e).transform).a');assert abs(abs(matrix)-1)<.001,matrix
 p.evaluate('()=>window.walk165');assert p.locator('#city-facing').get_attribute('transform')=='scale(-1 1)'
 p.emulate_media(reduced_motion='reduce');p.evaluate('k=>ABT.mWalk(k,true)',left);assert p.locator('#city-facing').get_attribute('transform')=='scale(1 1)'
 p.evaluate('k=>ABT.mWalk(k)',right);assert p.locator('#city-facing').get_attribute('transform')=='scale(1 1)'
 assert p.locator('#city-facing .actor-head').count()==1 and p.locator('#city-facing .actor-body').count()==1
 assert not errors,errors
 print('PASS: six layouts, shared trident, eight route variants, 246 direction frames, real left/right/return walks without squash, coherent head/body and reduced motion.')
 b.close()
s.shutdown()
