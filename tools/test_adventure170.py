"""Shared visual direction: mode switch, existing categories, saved scores and motion."""
import os, threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script(INIT+"localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 p.locator('#nvj').click();p.wait_for_selector('#jx:not([hidden])')
 categories=['Lettres','Sons','Action','Malin','Monde','Boss','Expressions']
 for w,h in [(320,568),(390,844),(844,390),(1200,800)]:
  p.set_viewport_size({'width':w,'height':h});p.locator('#jmode-games').click()
  for category in categories:
   p.locator('#jpill').click();p.locator('#jpan button').filter(has_text=category).first.click()
   assert category in p.locator('#jpill').inner_text()
   assert p.locator('#jmode-games').get_attribute('aria-selected')=='true'
   assert p.locator('#jpg>.tiles[hidden]').count()==1
   assert p.locator('#jx').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  p.locator('#jmode-stories').click();assert p.locator('#jmode-stories').get_attribute('aria-selected')=='true'
  assert p.locator('#jpg>.tiles[hidden]').count()==7
  assert p.locator('#jpg').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  assert p.locator('#jpg .story-category [data-theme]').count()==10
  # Reopening an actual story retains the correct mode; returning restores games category.
  p.locator('#hst0').click();assert p.locator('#lv .level-instruction').inner_text()
  p.locator('#lvp').click();p.locator('#hr .story-back').click()
  assert p.locator('#jmode-stories').get_attribute('aria-selected')=='true'
  p.locator('#jmode-games').click();assert 'Expressions' in p.locator('#jpill').inner_text()
  assert p.locator('#nav>button').count()==4
  p.locator('#jmode-games').focus();p.keyboard.press('ArrowRight');assert p.locator('#jmode-stories').get_attribute('aria-selected')=='true'
  p.keyboard.press('ArrowLeft');assert p.locator('#jmode-games').get_attribute('aria-selected')=='true'
  print('PASS: switch, seven categories, ten themes, reader return and keyboard at',w,h,flush=True)
 # Visual reactions are silent and leave the scene, choices and saved scores intact.
 p.evaluate('''()=>{ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.lvOpen('mm');document.querySelector('#lvp').click();ABT.helpClose();ABT.getMAS().sync()}''')
 p.wait_for_selector('#mm .player-actor');p.emulate_media(reduced_motion='no-preference')
 before=p.evaluate('JSON.stringify(localStorage)');p.evaluate("AlifUX.react('success')")
 assert p.locator('#mm .actor-rig').get_attribute('data-ux-reaction')=='success'
 assert before==p.evaluate('JSON.stringify(localStorage)')
 p.wait_for_timeout(650);assert p.locator('[data-ux-reaction]').count()==0
 p.emulate_media(reduced_motion='reduce');p.evaluate("AlifUX.react('success')")
 assert p.locator('[data-ux-reaction]').count()==0
 # Both new and existing assets remain versioned and present offline.
 sw=(ROOT/'dist/sw.js').read_text();assert './adventure.css' in sw and './adventure.css?v=1.70' in sw
 assert 'adventure.css?v=1.70' in (ROOT/'dist/index.html').read_text()
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: silent avatar reactions, reduced motion, scores untouched and offline resources.')
