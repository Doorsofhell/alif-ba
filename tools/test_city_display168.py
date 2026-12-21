"""New thumbnail/title, eager city images and visible choices while listening."""
import os,threading,json
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 # Keep the question pending to measure display separately from speech duration.
 html=(ROOT/'dist/index.html').read_text();i=html.index('function play(src,fallback,done){');j=html.index('\n}',i)+2;html=html[:i]+'function play(src,fallback,done){window.promptDone=done}'+html[j:]
 p.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
 p.add_init_script(INIT+"localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/index.html');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 p.evaluate('()=>ABT.places.warm()')
 assets={x['atlas'] for x in json.loads((ROOT/'data/places.json').read_text())['items']}
 loaded=p.evaluate('''()=>performance.getEntriesByType('resource').map(e=>e.name)''')
 assert all(any(name.endswith(asset) for name in loaded) for asset in assets)
 p.evaluate(r'''window.preloadedBytes=performance.getEntriesByType('resource').filter(e=>/illustrations\/atlas-2[0-3]\.webp$/.test(e.name)).reduce((n,e)=>n+e.transferSize,0)''')
 p.locator('#nvj').click();p.locator('#jpill').click();p.locator('#jpan button').filter(has_text='Lettres').first.click();p.locator('#need').scroll_into_view_if_needed()
 p.wait_for_function('document.querySelector("#need .pic svg").classList.contains("ab-game-art")')
 assert p.locator('#need>span').last.inner_text()=='Où aller ?'
 assert p.locator('.need-tile-mark').count()==0
 assert 'need.webp' in p.locator('#need .pic svg').evaluate('e=>getComputedStyle(e).backgroundImage')
 p.screenshot(path='/tmp/where-tile168.png')
 def start(g):
  p.evaluate('''g=>{ABT.vxStop();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''',g)
 for g,prefix in [('mm','m'),('nb','nd')]:
  for w,h in [(320,568),(390,844),(667,375),(844,390)]:
   p.set_viewport_size({'width':w,'height':h});start(g)
   assert p.evaluate('g=>ABT.states[g].awaiting',g)
   assert p.locator('#'+prefix+'sc .hs:visible').count()==3
   style='paved' if g=='nb' else 'natural'
   assert p.locator('#'+prefix+'sc .city-road-surface.'+style).count()==1
   assert p.locator('#'+prefix+'sc .city-paver-junction').count()==(1 if g=='nb' else 0)
   assert p.locator('#'+prefix+'sc .city-paver:not(.city-paver-junction)').count()>(6 if g=='nb' else -1)
   assert p.locator('#'+prefix+'sc .city-walk-path').count()==3
   assert p.locator('#'+prefix+'sc .hs').evaluate_all('es=>es.every(e=>getComputedStyle(e).pointerEvents==="none")')
   before=p.evaluate('g=>ABT.states[g].i',g);p.evaluate('ABT.mPick(0)');assert p.evaluate('g=>ABT.states[g].i',g)==before
   assert not p.evaluate('g=>ABT.states[g].busy',g)
   p.evaluate('promptDone()');assert not p.evaluate('g=>ABT.states[g].awaiting',g)
   assert p.locator('#'+prefix+'sc .hs').evaluate_all('es=>es.every(e=>getComputedStyle(e).pointerEvents!=="none")')
   assert p.locator('#'+g).evaluate('e=>e.scrollHeight<=e.clientHeight+1&&e.scrollWidth<=e.clientWidth+1')
   timing=p.evaluate('''async()=>{const t=performance.now();ABT.mRound();await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return performance.now()-t}''')
   assert timing<250,timing
   if g=='nb':
    assert p.locator('#nb .persistent-title').inner_text().strip()=='Où aller ?'
    p.screenshot(path=f'/tmp/where-game168-{w}.png')
   print(g,w,h,': buildings visible while speech pending, choices safely gated, two frames',round(timing),'ms',flush=True)
 assert p.evaluate(r'''performance.getEntriesByType('resource').filter(e=>/illustrations\/atlas-2[0-3]\.webp$/.test(e.name)).reduce((n,e)=>n+e.transferSize,0)===preloadedBytes''')
 sw=(ROOT/'dist/sw.js').read_text();assert './game-thumbnails/need.webp' in sw
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: independent thumbnail, renamed UI, precached artwork, early display in both cities, no extra atlas requests, no scroll or JS errors.')
