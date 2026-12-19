"""Button-local feedback and the shared blurred image / letter question layout."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.add_init_script(INIT+"window.menuMotions=[];const nativeAnimate=Element.prototype.animate;Element.prototype.animate=function(frames,opts){const a=nativeAnimate.call(this,frames,opts);if(this.matches('#nav>button,#mbar>button')){const r={id:this.id||this.getAttribute('aria-label'),frames,started:performance.now(),busy:this.getAttribute('aria-busy'),visible:!this.closest('[hidden]')};window.menuMotions.push(r);a.finished.then(()=>r.finished=performance.now()).catch(()=>{})}return a};speechSynthesis.speak=u=>setTimeout(()=>u.onend?.(),40);speechSynthesis.cancel=()=>{};")
 # Hold question transitions while checking the reveal; use the actual selection handlers.
 html=(ROOT/'dist/index.html').read_text();i=html.index('function answerNext(');j=html.index('function mark(',i);html=html[:i]+'function answerNext(fn){window.nextQuestion=fn}\n'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def home():p.evaluate("ABT.hideAll();if(ABT.X)ABT.xClose();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.getMAS().sync()")
 def start(g):
  home();p.evaluate('''g=>{ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',g);p.wait_for_timeout(450)
 # The actual selected menu button animates, its neighbours do not move.
 for id in ['nvp','nvj','nvt','par']:
  home();p.wait_for_timeout(350);before=p.locator('#nav>button').evaluate_all('bs=>bs.map(b=>b.getBoundingClientRect().x)');p.locator('#'+id).click()
  assert p.evaluate('id=>{const r=menuMotions.at(-1);return r.id===id&&r.busy===\"true\"&&r.visible}',id),id
  assert p.locator('#nav>button:not([aria-busy])').evaluate_all('bs=>bs.every(b=>b.getAnimations().length===0)'),id
  p.wait_for_function('id=>!document.querySelector("#"+id).hasAttribute("aria-busy")',arg=id)
  # Navigation may hide the original toolbar after its animation.
  if id!='nvp':assert p.locator({'nvj':'#jx','nvt':'#tr','par':'#pq'}[id]).is_visible()
 # All four contextual buttons remain visible until their tap animation finishes.
 for i in range(4):
  start('gm');p.locator('#mas').evaluate('e=>e.click()');p.wait_for_selector('#mbar:not([hidden])');p.wait_for_timeout(700)
  label=p.locator('#mbar>button').nth(i).get_attribute('aria-label');p.locator('#mbar>button').nth(i).click();assert p.evaluate('label=>{const r=menuMotions.at(-1);return r.id===label&&r.busy===\"true\"&&r.visible}',label)
  assert p.locator('#mbar>button:not([aria-busy])').evaluate_all('bs=>bs.every(b=>b.getAnimations().length===0)')
  p.wait_for_function('!document.querySelector("#mbar button[aria-busy]")')
 home();p.emulate_media(reduced_motion='reduce');p.locator('#nvj').focus();p.keyboard.press('Enter');assert p.evaluate("menuMotions.at(-1).frames.every(k=>!k.transform||k.transform==='none')")
 p.wait_for_selector('#jx:not([hidden])');p.emulate_media(reduced_motion='no-preference')
 # Same initial image and revealed image, with fixed choices and no wrong-answer reveal.
 for w,h in [(390,844),(844,390)]:
  p.set_viewport_size({'width':w,'height':h})
  for g in ['pc','vf','vm']:
   for good in [False,True]:
    start(g);pair=p.locator('#'+g+' .letter-pair');hint=pair.locator('.letter-hint img');preview=hint.get_attribute('src');assert 'blur(' in hint.evaluate('e=>getComputedStyle(e).filter')
    assert pair.locator('.letter-question').is_visible();assert pair.locator('.word-example:visible').count()==0
    if g=='pc':selector=p.evaluate('''good=>{const s=ABT.states.pc;return '#kch [data-c="'+[...document.querySelectorAll('#kch .ko')].find(b=>(b.dataset.c===s.t[s.i].x)===good).dataset.c+'"]'}''',good);choices='#kch'
    elif g=='vf':selector=p.evaluate("good=>(ABT.states.vf.t[0].ok===good?'#vfv':'#vff')",good);choices='#vfb'
    else:selector=p.evaluate('''good=>{const s=ABT.states.vm;return '#vtr [data-k="'+[...document.querySelectorAll('#vtr .vv')].find(b=>(b.dataset.k===s.t[0].v.k)===good).dataset.k+'"]'}''',good);choices='#vtr'
    bounds=p.locator(choices).bounding_box();p.locator(selector).click(force=True)
    if good:
     p.wait_for_selector('#'+g+' .letter-pair.revealed .word-example:not([hidden])',timeout=2500)
     assert pair.locator('.word-example img').get_attribute('src')==preview,(g,'image changed after answering')
     assert pair.locator('.letter-hint').is_hidden();assert pair.locator('.word-example b').inner_text()
     if w==390:p.screenshot(path='/tmp/alif154-'+g+'-success.png')
    else:
     p.wait_for_timeout(850);assert pair.locator('.letter-question').is_visible();assert pair.locator('.word-example:visible').count()==0
     if w==390:p.screenshot(path='/tmp/alif154-'+g+'-question.png')
    after=p.locator(choices).bounding_box();assert abs(bounds['x']-after['x'])<1 and abs(bounds['y']-after['y'])<1,(g,w,bounds,after)
    r=pair.bounding_box();assert r['x']>=0 and r['x']+r['width']<=w+1,(g,w,r)
    left=pair.locator('.letter-preview').bounding_box();right=pair.locator(':scope> :last-child').bounding_box();assert left['x']<right['x'],g
 # Free vowels remain free and return to the original full display.
 p.evaluate("ABT.games.vm.free()");assert p.locator('#vm .letter-pair').count()==0;assert p.locator('#vm.libre').is_visible()
 assert not errors,errors
 print('PASS: all menu buttons, contextual navigation, keyboard/reduced motion; three shared exercises at two orientations, stable choices, blurred hints, correct-only matching reveals, free mode preserved.')
 b.close()
s.shutdown()
