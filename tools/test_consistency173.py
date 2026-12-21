"""Real construction/tracing controls, persistent route rewards and missing letter audio."""
import os, threading
from test_audio import *

s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i)
 html=html[:i]+'function answerNext(fn){window.nextQuestion=fn}\n'+html[j:]
 html=html.replace('window.ABT={places:PLACES','window.ABT={switchProfile:id=>{if(!PRO.find(x=>x.id===id))PRO.push({id,nom:id,age:6,avatar:8});PID=id;loadP();renderMap()},renderMap,loadP,aRound,cRound,places:PLACES')
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+"navigator.serviceWorker.register=()=>Promise.resolve(null);speechSynthesis.getVoices=()=>[];localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def start(g,d=1,n=1):
  p.evaluate('''([g,d,n])=>{if(ABT.X)ABT.xClose();ABT.stQuit();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.store.set('niv.amir.'+g,{d,n,s:{1:Array(10).fill(3),2:Array(10).fill(3),3:Array(10).fill(3)}});ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose();window.nextQuestion=null}''',[g,d,n])
 start('gm');p.locator('#gm .hlp').evaluate('e=>e.click()');assert p.locator('#hp').is_visible();p.locator('#hpc').click();assert p.locator('#hp').is_hidden()
 if os.environ.get('CHECK_PART')!='map':
  # Construction: first wrong tile, subsequent correct tiles using real pointer taps.
  start('cm')
  for i in range(9):
   good=i%2==1
   while not p.evaluate('!!nextQuestion'):
    p.evaluate('''good=>{const s=document.querySelector('#csl .cs[data-c]:not(.ok)');const t=[...document.querySelectorAll('#ctr .ct')].find(t=>(t.dataset.c===s.dataset.c)===good);t.dataset.testAnswer=''}''',good)
    p.locator('[data-test-answer]').click();p.evaluate("document.querySelectorAll('[data-test-answer]').forEach(e=>e.removeAttribute('data-test-answer'))")
    p.wait_for_function('!!nextQuestion || !ABT.states.cm.busy')
    if good:p.wait_for_timeout(500)
   p.evaluate('const fn=nextQuestion;nextQuestion=null;fn()')
  result=p.locator('#cend');assert result.locator('[data-answer=correct]').count()==4 and result.locator('[data-answer=incorrect]').count()==5
  print('PASS: construction nine real tile choices, common 4/9 ending',flush=True)
  # Tracing: use actual mask pixels to trace all required parts; wrong stroke outside.
  start('zt');p.wait_for_function('!!ABT.states.zt.ink')
  for i in range(9):
   p.wait_for_function('!!ABT.states.zt.ink && !ABT.states.zt.busy')
   if i%2:
    # Fill required ink, then evaluate through the real pointer event handler.
    p.evaluate('''()=>{const z=ABT.states.zt,c=z.ink.getContext('2d'),im=c.createImageData(128,128);for(let i=0;i<z.mk.m.length;i++)im.data[i]=z.mk.m[i];c.putImageData(im,0,0)}''')
    loc=p.evaluate('''()=>{const z=ABT.states.zt,k=z.mk.req.findIndex(Boolean),r=document.querySelector('#zu').getBoundingClientRect();return{x:r.x+(k%128+.5)/128*r.width,y:r.y+(Math.floor(k/128)+.5)/128*r.height}}''')
   else:
    r=p.locator('#zu').bounding_box();loc={'x':r['x']+35,'y':r['y']+35}
   p.mouse.click(loc['x'],loc['y']);p.wait_for_function('!!nextQuestion');p.evaluate('const fn=nextQuestion;nextQuestion=null;fn()')
   if i<8:p.wait_for_timeout(100)
  assert p.locator('#zend [data-answer=correct]').count()==4 and p.locator('#zend [data-answer=incorrect]').count()==5
  print('PASS: tracing wrong ink advances; required body/dots produce 4/9 ending',flush=True)
 # Existing route and saved scores are the only source of new decorations.
 p.evaluate("ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.renderMap()")
 before=p.locator('#mpath').inner_html();buttons=p.locator('#nodes button').count()
 p.evaluate("ABT.store.set('p.amir',{s:{'0':{d:true,st:1}},it:{},cf:{},vu:[],son:0,aide:0,pg:0});ABT.loadP();ABT.renderMap()")
 reward=p.locator('[data-reward="lesson.0.0"]');assert reward.count()==1 and reward.get_attribute('data-tier')=='1'
 count=p.locator('.map-earned-reward').count();p.evaluate('ABT.renderMap();ABT.renderMap()');assert p.locator('.map-earned-reward').count()==count
 assert before==p.locator('#mpath').inner_html() and buttons==p.locator('#nodes button').count()
 for w,h in [(320,568),(390,844),(844,390)]:
  p.set_viewport_size({'width':w,'height':h});p.wait_for_timeout(100)
  assert p.locator('.map-earned-rewards').evaluate("e=>e.inert&&getComputedStyle(e).pointerEvents==='none'")
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 p.reload();p.wait_for_function('window.ABT && !document.querySelector("#spl")');assert p.locator('[data-reward="lesson.0.0"]').count()==1
 p.evaluate("ABT.store.set('p.amir',{s:{'0':{d:true,st:3}},it:{},cf:{},vu:[],son:0,aide:0,pg:0});ABT.loadP();ABT.renderMap()")
 assert p.locator('[data-reward="lesson.0.0"]').get_attribute('data-tier')=='3'
 p.emulate_media(reduced_motion='reduce');p.wait_for_timeout(50);assert p.locator('.map-visitor').count()==0
 p.evaluate("ABT.switchProfile('sarah')");assert p.locator('.map-earned-reward').count()==0
 p.evaluate("ABT.switchProfile('amir')");assert p.locator('[data-reward=\"lesson.0.0\"]').get_attribute('data-tier')=='3'
 p.screenshot(path='/tmp/alif-map173.png')
 print('PASS: original map paths/controls unchanged; rewards persist once and follow best score',flush=True)
 # Both previously silent names play at opening and from the speaker, with no system voice.
 p.set_viewport_size({'width':390,'height':844});start('am')
 for ident in [3,4]:
  p.evaluate('''id=>{ABT.vxStop();ABT.states.am.t[0]=ABT.ord().find(l=>l.id===id);events=[];ABT.aRound()}''',ident)
  p.wait_for_function('events.some(e=>e.n==="ended"&&e.src.includes("letter-"))')
  p.evaluate('events=[]');p.locator('#asp').click();p.wait_for_function('events.some(e=>e.n==="ended"&&e.src.includes("letter-"))')
 for l in p.evaluate('ABT.ord().map(l=>({id:l.id,src:l.audio.lettre}))'):
  assert l['src'],l
 p.evaluate('''async()=>{const a=new AudioContext();for(const l of ABT.ord()){const r=await fetch(l.audio.lettre);if(!r.ok)throw Error(l.id);const b=await a.decodeAudioData(await r.arrayBuffer());if(!b.duration)throw Error(l.id)}await a.close()}''')
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: 28 letter names decode; ت/ث opening and speaker work without Arabic system TTS; no JS errors')
