"""Touch, actual speech lifetime and scene-only transitions; no answer movement."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(e.stack))
 p.add_init_script(INIT+"window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};speechSynthesis.getVoices=()=>[{lang:'ar-SA',name:'Arabic'}];speechSynthesis.speak=u=>{window.held=u};speechSynthesis.cancel=()=>{};localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && window.AlifUX && !document.querySelector("#spl")')
 def start(g,settle=True):
  p.evaluate('''g=>{ABT.vxStop();if(ABT.X)ABT.xClose();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',g)
  if settle:p.wait_for_timeout(350)
 def cancel():p.evaluate("document.dispatchEvent(new PointerEvent('pointercancel',{bubbles:true,pointerId:7}))")
 def pointer(selector,name='pointerdown',**kwargs):
  p.locator(selector).first.evaluate('(el,args)=>el.dispatchEvent(new PointerEvent(args.name,{bubbles:true,button:0,pointerId:7,isPrimary:true,clientX:100,clientY:100,...args}))',dict(name=name,**kwargs))
 start('gm');card=p.locator('#gch .gc').first
 original=card.bounding_box();pointer('#gch .gc');p.wait_for_timeout(120)
 assert card.get_attribute('data-ux-press') is not None
 assert card.evaluate("e=>getComputedStyle(e).scale!=='none'")
 assert p.evaluate('!ABT.states.gm.busy'), 'press must not answer before click'
 cancel();p.wait_for_timeout(120);after=card.bounding_box();assert abs(original['x']-after['x'])<1 and abs(original['width']-after['width'])<1
 r=card.bounding_box();p.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);p.mouse.down();assert card.evaluate("e=>getComputedStyle(e).transform==='none'"), 'legacy active movement stacked with the new press';p.mouse.move(2,2);p.mouse.up()
 pointer('#gch .gc');pointer('#gch .gc','pointermove',clientX=125);assert card.get_attribute('data-ux-press') is None
 pointer('#gch .gc');p.evaluate("window.dispatchEvent(new Event('blur'))");assert card.get_attribute('data-ux-press') is None
 card.evaluate('e=>e.disabled=true');pointer('#gch .gc');assert card.get_attribute('data-ux-press') is None;card.evaluate('e=>e.disabled=false')
 card.focus();p.keyboard.down(' ');assert card.get_attribute('data-ux-press') is not None;p.keyboard.up(' ');assert card.get_attribute('data-ux-press') is None
 start('bm');pointer('#bsky .bl');assert p.locator('#bsky [data-ux-press]').count()==0;cancel()
 # Actual TTS start, rather than queueing, starts the indicator; stale callbacks cannot clear a newer voice.
 start('gm');p.evaluate("ABT.play(null,'غُرْفَتِي الْجَدِيدَةُ');window.outdated=held;ABT.vxStop();outdated.onstart()");assert p.locator('[data-ux-speaking]').count()==0
 p.evaluate("ABT.play(null,'غُرْفَتِي الْجَدِيدَةُ');window.first=held");assert p.locator('[data-ux-speaking]').count()==0
 p.evaluate('first.onstart()');assert p.locator('#gm [data-ux-speaking]').count()==1;assert p.locator('#gm [data-ux-speaking]').get_attribute('aria-busy')=='true'
 p.evaluate("ABT.play(null,'غُرْفَتِي الْجَدِيدَةُ');held.onstart();first.onend()");assert p.locator('#gm [data-ux-speaking]').count()==1
 p.evaluate('held.onend()');assert p.locator('[data-ux-speaking]').count()==0
 # Recorded speech uses playing/ended and clears on a hidden scene.
 p.evaluate("ABT.play('audio/lettre_02.mp3','بَاء')");p.wait_for_selector('#gm [data-ux-speaking]');p.wait_for_function('!document.querySelector("[data-ux-speaking]")',timeout=8000)
 p.evaluate("ABT.play(null,'غُرْفَتِي الْجَدِيدَةُ');held.onstart();ABT.hideAll()");p.wait_for_function('!document.querySelector("[data-ux-speaking]")')
 start('gm');p.evaluate("window.held=null;ABT.play('audio/missing-ux-test.mp3','غُرْفَتِي الْجَدِيدَةُ')");p.wait_for_function("held&&held.text==='غُرْفَتِي الْجَدِيدَةُ'");assert p.locator('[data-ux-speaking]').count()==0;p.evaluate('held.onstart();held.onerror()');assert p.locator('[data-ux-speaking]').count()==0
 for w,h in [(390,844),(844,390)]:
  p.set_viewport_size({'width':w,'height':h})
  for game,target,duration in [('xt','.locomotive',280),('xp','.wave',600),('xr','.ux-sand-puff',380)]:
   start(game,False);p.wait_for_function('''([g,target,d])=>document.querySelector('#'+g+' '+target)?.getAnimations().some(a=>a.effect.getTiming().duration===d)''',arg=[game,target,duration])
   choices=p.locator('#'+game+' .xa button');before=choices.evaluate_all('es=>es.map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})');p.wait_for_timeout(80);after=choices.evaluate_all('es=>es.map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})')
   if game!='xp':assert all(abs(a-b)<1 for r,s in zip(before,after) for a,b in zip(r,s)),(game,w)
   if game=='xp':assert p.locator('#xp .fish').first.evaluate('e=>e.getAnimations().length>0')
   if game=='xr':
    p.evaluate("for(let i=0;i<5;i++)AlifUX.round('xr')");p.wait_for_timeout(80);assert p.locator('.ux-sand-puff').count()==3;p.wait_for_timeout(600);assert p.locator('.ux-sand-puff').count()==0
 # Reduced motion has static touch feedback, a readable busy state and no scene entrance.
 p.emulate_media(reduced_motion='reduce');start('gm');pointer('#gch .gc');assert p.locator('#gch .gc').first.evaluate("e=>getComputedStyle(e).scale==='none'&&getComputedStyle(e).translate==='none'");cancel()
 p.evaluate("ABT.play(null,'غُرْفَتِي الْجَدِيدَةُ');held.onstart()");assert p.locator('.ux-voice-icon').evaluate('e=>e.getAnimations({subtree:true}).length===0');p.evaluate('ABT.vxStop()');assert p.locator('[data-ux-speaking]').count()==0
 start('xt',False);p.wait_for_timeout(80);assert p.locator('#xt .locomotive').evaluate('e=>e.getAnimations().length===0')
 assert './micro-ux.js' in (ROOT/'dist/sw.js').read_text();assert 'micro-ux.js?v=1.61' in (ROOT/'dist/index.html').read_text()
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: touch/cancel/scroll/keyboard, moving-target exclusion, recorded and synthesized speech, replay/fallback/close, stable choices, three scene transitions, two orientations and reduced motion.')
