"""Shared result layouts, active avatar actors, train vocabulary and dedicated stories tab."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.add_init_script(INIT+"localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:true,effects:false,music:false,nature:false}));window.spoken=[];speechSynthesis.speak=u=>{spoken.push(u.text);u.onstart?.();setTimeout(()=>u.onend?.(),100)};speechSynthesis.cancel=()=>{};")
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 def leave():p.evaluate('document.querySelector("#vcl").click();if(!ABT.stories.library.hidden||!ABT.stories.reader.hidden)ABT.stories.close();ABT.xClose();ABT.hideAll();document.querySelectorAll(".ov").forEach(e=>e.hidden=true)')
 def start(g,d=1):
  leave();p.evaluate('''([g,d])=>{if(g==='xt')ABT.store.set('niv.amir.xt',{d,n:1,s:{1:Array(10).fill(0),2:Array(10).fill(0),3:Array(10).fill(0)}});ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose()}''',[g,d])
 # Every legacy and extended game's actual end function uses the same component.
 games=p.evaluate('Object.keys(ABT.games).filter(g=>!g.startsWith("hs"))')
 for w,h in ([] if os.environ.get('UX_PART')=='interaction' else [(360,640),(844,390)]):
  p.set_viewport_size({'width':w,'height':h})
  for g in games:
   start(g);p.evaluate('''g=>{const state=ABT.states[g]||ABT.X;if(state){state.first=state.t?.length||10;state.stars=10;if(g==='ym')state.miss=0}const fn=ABT.finish[g]||ABT.finish.x;fn()}''',g)
   result=p.locator('#'+g+' .level-result:visible');
   assert result.count()==1,(g,w)
   assert result.locator('.result-art svg,.result-art img').count()>0,(g,'missing tile')
   assert result.locator('.stars>svg').count()==3,(g,'rating stars')
   rect=result.bounding_box();assert rect and rect['x']>=0 and rect['x']+rect['width']<=w+1,(g,w,rect)
   for btn in result.locator('.row button:visible').all():
    r=btn.bounding_box();assert r['y']>=0 and r['y']+r['height']<=h,(g,w,'button outside screen',r)
   if g=='xt' and w==360:p.screenshot(path='/tmp/alif145-result.png')
  print(f'{len(games)} actual completion screens: tile, three stars, centered controls at {w}x{h}',flush=True)
 if os.environ.get('UX_PART')=='layout':
  assert not errors,errors
  b.close();s.shutdown();raise SystemExit(0)
 p.set_viewport_size({'width':390,'height':844})
 for d in (1,2,3):
  start('xt',d);p.wait_for_timeout(450)
  selector=p.evaluate('''()=>{const r=ABT.X.t[ABT.X.i];return ABT.X.d===1?'#xt [data-id="'+r.odd+'"]':ABT.X.d===2?'#xt [data-i="'+r.ix+'"]':'#xt [data-p="'+r.p+'"]'}''');p.evaluate('events.length=0;spoken.length=0');p.locator(selector).click()
  p.wait_for_function('!!document.querySelector("#xt .word-example.ex")');word=p.locator('#xt .word-example').get_attribute('data-word-ar');image=p.locator('#xt .word-example img').get_attribute('src');assert p.evaluate('x=>ABT.wordForImage(x).arabe',image)==word
  assert p.locator('#xt .yes').evaluate('e=>getComputedStyle(e).outlineStyle')=='none'
  audio=p.evaluate('x=>ABT.wordForImage(x).audio',image);p.wait_for_function('x=>spoken.includes(x.word)||events.some(e=>e.n==="playing"&&x.audio&&e.src.endsWith(x.audio))',arg={'word':word,'audio':audio},timeout=15000)
  p.screenshot(path='/tmp/alif145-train-'+str(d)+'.png');p.wait_for_function('ABT.X.i>0',timeout=20000);print('Train difficulty',d,'word/audio passed',flush=True)
 print('Train: matched word/image, spoken success, no green frame, all three difficulties',flush=True)
 for g in ('mm','fq','am','xp','xr','xl'):
  start(g);assert p.locator('#'+g+' .player-actor .actor-head .portrait').count()>0,g
  assert p.locator('#home').evaluate('e=>getComputedStyle(e).display')=='none'
 start('xp');target=p.evaluate('ABT.X.t[0].l.id');p.locator(f'#xp [data-id="{target}"]').click();p.wait_for_selector('#xp .bucket-catch:not([hidden])');assert p.locator('#xp .cast-line').count()==0
 start('bm');assert p.locator('#bsky .bl .asset-sprite').count()==6;assert p.locator('#bsky image[href*="play-sprites"]').count()==0
 start('xf');assert p.locator('#xf .family-card .family-portrait').count()>=3;assert p.locator('#xf .family-card svg').count()==0
 leave();p.locator('#nvj').click();p.locator('#xhb').evaluate('(b)=>b.click()');assert p.locator('#hl').is_hidden();assert p.locator('#jx .story-category [data-theme]').count()==10;p.locator('#jxh').evaluate('e=>e.click()');assert p.locator('#home').evaluate('e=>getComputedStyle(e).display')!='none'
 p.evaluate("ABT.hideAll();ABT.stGo({t:'s',c:0,i:0});ABT.helpClose();ABT.lesson.a=ABT.lesson.s.a.length;ABT.lesson.ok=ABT.lesson.tot=10;ABT.finish.st()")
 assert p.locator('#win .result-art svg').count()==1
 assert p.locator('#win .result-game').inner_text()!='Ton aventure'
 assert not errors,errors
 print('Actors, correct catch in bucket, clean balloons/family deck and dedicated stories tab; no JS errors',flush=True)
 b.close()
s.shutdown()
