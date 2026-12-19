"""Navigation restored and exactly one unframed Home control across activities."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page();p.emulate_media(reduced_motion='reduce');p.add_init_script(INIT);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 assert p.locator('#nav>button').evaluate_all('(bs)=>bs.map(b=>b.id)')==['nvp','nvj','nvt','par']
 assert p.locator('#nvh').count()==0
 p.locator('#nvj').click();p.locator('#jpill').click();p.locator('#jpan button').filter(has_text='Histoires et comptines').click();p.locator('#xhb').click();assert p.locator('#hl').is_visible();assert p.locator('#hl .hc').count()==10;p.wait_for_timeout(400)
 p.locator('#hl .story-games').click();assert p.locator('#jx').is_visible();assert 'Histoires' in p.locator('#jpill').inner_text();p.locator('#xhb').click();p.wait_for_timeout(350);p.locator('#hl .home-control').click();assert p.locator('#home').evaluate('e=>getComputedStyle(e).display')!='none'
 print('Original four entries; dedicated Games tab; back to Games and Home work',flush=True)
 games=p.evaluate('Object.keys(ABT.games)')
 for w,h in [(360,640),(844,390)]:
  p.set_viewport_size({'width':w,'height':h})
  for g in games:
   p.evaluate('''g=>{document.querySelector('#vcl').click();ABT.xClose();ABT.hideAll();document.querySelectorAll('.ov').forEach(e=>e.hidden=true);ABT.lvOpen(g);document.querySelector('#lvp').click();ABT.helpClose()}''',g)
   screen=p.evaluate('g=>ABT.games[g].screen||g',g);p.wait_for_selector('#'+screen+' .home-control',state='visible')
   assert p.locator('#'+screen+' .home-control:visible').count()==1,(g,w)
   style=p.locator('#'+screen+' .home-control').evaluate('e=>{const s=getComputedStyle(e);return[s.borderRadius,s.boxShadow,s.backgroundColor]}');assert style==['0px','none','rgba(0, 0, 0, 0)'],(g,style)
   assert p.locator('#'+screen+' .home-control svg[data-game-art="mais"]').count()==1,g
   if not g.startswith('hs'):
    p.evaluate('''g=>{const state=ABT.states[g]||ABT.X;state.first=state.t?.length||10;state.stars=10;if(g==='ym')state.miss=0;(ABT.finish[g]||ABT.finish.x)()}''',g)
    assert p.locator('#'+screen+' .home-control:visible').count()==1
    assert p.locator('#'+screen+' .level-result .home-duplicate:visible').count()==0
   p.locator('#mas').click();p.wait_for_timeout(400)
   assert p.locator('#mbar button[aria-label="Accueil"]:visible,#masm button:visible').filter(has_text='Accueil').count()==0
   p.locator('#mas').click();p.wait_for_timeout(400)
   p.locator('#'+screen+' .home-control').click();p.wait_for_function('!document.querySelector(".ov:not([hidden])")')
  print(f'{len(games)} activities: single approved unframed house, results and bottom menu at {w}x{h}',flush=True)
 assert not errors,errors
 # Mascot disabled: the same Home remains usable.
 p.evaluate("ABT.lvOpen('gm');document.querySelector('#lvp').click();ABT.helpClose();ABT.store.set('mas',false);ABT.getMAS().sync()");screen='gm'
 assert p.locator('#'+screen+' .home-control:visible').count()==1
 print('Mascot disabled: Home preserved; no JavaScript errors',flush=True);b.close()
s.shutdown()
