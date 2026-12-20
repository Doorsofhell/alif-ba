"""Direct story themes in Games, with working levels and return navigation."""
import os,threading
from test_audio import *
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});p.emulate_media(reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(e.stack));p.add_init_script(INIT+"localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")');p.locator('#nvj').click();p.wait_for_selector('#jx:not([hidden])')
 p.locator('#jpill').click();p.locator('#jpan button').filter(has_text='Histoires et comptines').click();p.wait_for_function("document.querySelector('#jpill').textContent.includes('Histoires et comptines')")
 assert p.locator('#jpg .story-category [data-theme]').count()==10
 assert p.locator('#xhb').is_hidden() and p.locator('#hl').is_hidden()
 assert p.locator('#nav>button').count()==4
 # All themes use the existing level picker, rather than a second library.
 for w,h in [(390,844),(844,390),(360,640)]:
  p.set_viewport_size({'width':w,'height':h});p.wait_for_timeout(150)
  assert 'Histoires et comptines' in p.locator('#jpill').inner_text()
  for i in range(10):
   card=p.locator(f'#hst{i}');card.scroll_into_view_if_needed();rect=card.bounding_box();assert rect['width']>=80 and rect['height']>=80
   card.click();p.wait_for_selector('#lv:not([hidden])');assert p.locator('#hl').is_hidden()
   p.locator('#lvx').click();p.wait_for_selector('#lv[hidden]',state='attached');assert p.locator('#jx').is_visible()
  p.locator('#jpg .story-category').evaluate('e=>e.scrollTop=0');p.screenshot(path=f'/tmp/stories160-{w}.png')
 # Reader, result/back button and Escape all return directly to the same category.
 p.locator('#hst0').scroll_into_view_if_needed();p.locator('#hst0').click();p.locator('#lvp').click();AB=p.locator('#hr');AB.wait_for(state='visible');assert p.locator('#jx').is_hidden();p.locator('#hr .story-back').click()
 assert p.locator('#jx').is_visible() and p.locator('#hl').is_hidden();assert 'Histoires et comptines' in p.locator('#jpill').inner_text()
 p.locator('#hst1').click();p.locator('#lvp').click();AB.wait_for(state='visible');p.keyboard.press('Escape');assert p.locator('#jx').is_visible() and p.locator('#hr').is_hidden()
 # Legacy entry points also lead to the direct Games category.
 p.evaluate('ABT.stories.open()');assert p.locator('#jx').is_visible() and p.locator('#hl').is_hidden()
 # A stored score remains visible on the moved card.
 p.evaluate("ABT.store.set('niv.amir.hs0',{d:1,n:1,s:{1:[3,0,0,0,0,0,0,0,0,0],2:Array(10).fill(0),3:Array(10).fill(0)}});ABT.stories.drawLibrary()")
 assert '3 / 90' in p.locator('#hst0 .story-score').inner_text()
 p.locator('#mas').evaluate('e=>e.click()');p.wait_for_selector('#mbar:not([hidden])');p.locator('#mbar [aria-label="Accueil"]').click();p.wait_for_selector('#jx[hidden]',state='attached');assert p.locator('#home').evaluate("e=>getComputedStyle(e).display!=='none'")
 assert not errors,errors
 b.close()
s.shutdown();print('PASS: ten direct themes, all level pickers at three sizes, rotation, reader return/Escape, legacy links, scores and four-entry navigation.')
