"""Bilingual destinations, voiced needs/replay and initial-word success in both cities."""
import threading
from test_audio import *
from test_recorded_audio157 import SYNTH
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 html=(ROOT/'dist/index.html').read_text().replace('function play(src,fallback,done){','function play(src,fallback,done){window.wordCalls.push({src,text:fallback});')
 a,z=html.index('function answerNext('),html.index('function mark(')
 html=html[:a]+'function answerNext(fn){window.next178=fn}\n'+html[z:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+SYNTH+'window.wordCalls=[];localStorage.setItem("alifba.audio.v1",JSON.stringify({enabled:false}));')
 p.goto(f'http://localhost:{server.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")');p.emulate_media(reduced_motion='reduce')
 def start(g):
  p.evaluate('''g=>{ABT.vxStop();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);wordCalls=[];spoken=[];ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',g)
  p.wait_for_function('g=>ABT.states[g]&&!ABT.states[g].awaiting',arg=g)
 for g,prefix in [('mm','m'),('nb','nd')]:
  for w,h in [(320,568),(390,844),(667,375),(844,390)]:
   p.set_viewport_size({'width':w,'height':h});start(g)
   assert p.locator('#'+g).evaluate('e=>e.scrollHeight<=e.clientHeight+1 && e.scrollWidth<=e.clientWidth+1')
   assert p.locator('#'+prefix+'sc .place-french').count()==3
   labels=p.locator('#'+prefix+'sc .hs').evaluate_all('es=>es.map(e=>({id:e.dataset.place,text:e.querySelector(".place-french").textContent}))')
   places=p.evaluate('ABT.places.items');lookup={x['id']:x for x in places}
   for x in labels:assert x['text']==lookup[x['id']]['signFr']
   sp=p.locator('#'+prefix+'sp');style=sp.evaluate('e=>{const s=getComputedStyle(e);return[s.borderRadius,s.backgroundColor,e.clientWidth,e.clientHeight,e.querySelector("svg").getBoundingClientRect().width]}')
   assert style[0]=='50%' and style[2]==style[3] and style[4]>20,style
   p.emulate_media(color_scheme='dark',reduced_motion='reduce')
   assert p.locator('#'+g+' .persistent-title').evaluate('e=>getComputedStyle(e).color==="rgb(42, 31, 61)" && getComputedStyle(e).backgroundColor==="rgb(255, 252, 245)"'),p.locator('#'+g+' .persistent-title').evaluate('e=>[getComputedStyle(e).color,getComputedStyle(e).backgroundColor,e.outerHTML]')
   p.emulate_media(color_scheme='light',reduced_motion='reduce')
   if g=='nb':
    assert p.evaluate('spoken.some(u=>u.lang==="fr-FR"&&u.text.includes("personnage doit aller"))')
    assert p.locator('#ndcue img,#ndcue .need-symbol').count()==1
    assert p.locator('#ndfr').inner_text()==p.evaluate('ABT.states.nb.t[0].fr')
    p.evaluate('wordCalls=[]');p.locator('#ndq').click();p.wait_for_function('wordCalls.length===1')
    assert p.evaluate('wordCalls[0].text===ABT.states.nb.t[0].ar')
    p.wait_for_function('!ABT.states.nb.awaiting')
   # A sign click repeats its own name without scoring/moving.
   p.evaluate('wordCalls=[]');p.locator('#'+prefix+'sc .hs .place-sign').first.click(force=True)
   p.wait_for_function('wordCalls.length===1')
   assert p.evaluate('g=>ABT.states[g].score9.a.length===0',g)
   assert p.evaluate('wordCalls[0].text===ABT.states["'+g+'"].places[0].sign')
  # Real success: arrival name completes before illustrated same-initial word.
  p.set_viewport_size({'width':390,'height':844});start(g)
  k=p.evaluate('''g=>{const m=ABT.states[g],q=m.t[m.i];return m.places.findIndex((p,k)=>g==='nb'?q.answers.includes(p.id):m.c[k].id===q.id)}''',g)
  expected=p.evaluate('([g,k])=>ABT.states[g].places[k]',[g,k]);p.evaluate('wordCalls=[]')
  p.locator(f'#{prefix}sc .hs[data-k="{k}"]').click(force=True)
  p.wait_for_function('g=>document.querySelector("#"+g+" .word-example.ex img")',arg=g,timeout=20000)
  p.wait_for_function('wordCalls.length>=2',timeout=20000)
  shown=p.locator('#'+g+' .word-example.ex').evaluate('e=>({text:e.dataset.wordAr,image:e.dataset.wordImage,fr:e.querySelector("small").textContent})')
  assert shown['image'] and shown['fr']
  first=p.evaluate('id=>ABT.ord().find(l=>l.id===id).lettre',expected['firstId'])
  initial=p.evaluate('w=>{const c=w.normalize("NFD").replace(/[\u064b-\u065f\u0670]/g,"")[0];return "أإآٱ".includes(c)?"ا":c}',shown['text'])
  assert initial==first,(expected,shown,first,initial)
  assert p.evaluate('wordCalls.slice(0,2).map(x=>x.text)')==[expected['sign'],shown['text']]
  assert p.evaluate('g=>ABT.states[g].score9.a.length===1&&ABT.states[g].score9.a[0]===true',g)
  p.screenshot(path='/tmp/city-learning-'+g+'.png')
  p.evaluate('g=>ABT.vxStop()',g)
  print('PASS:',g,'bilingual labels, prompt/replay, speaker, dark title, same-initial success and score; 4 layouts',flush=True)
 assert not errors,errors
 b.close()
server.shutdown()
