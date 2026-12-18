"""Family setup integration checks. Build first; uses installed Chromium and Playwright."""
import json, os, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*_): pass

def run():
 server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
 threading.Thread(target=server.serve_forever,daemon=True).start()
 url=f'http://127.0.0.1:{server.server_port}/'
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
  context=browser.new_context(viewport={'width':390,'height':844},service_workers='block')
  page=context.new_page();errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
  page.goto(url);page.locator('#family-title').get_by_text('Bienvenue').wait_for()
  assert page.locator('header #gdb').count()==0
  assert page.evaluate('localStorage.getItem("alifba.profils")') is None
  page.wait_for_function('!document.querySelector("#spl")');page.screenshot(path='/tmp/alif-family-welcome.png')
  page.locator('[data-action=more]').click();page.locator('[data-action=begin]').click()
  page.locator('#family-name').fill('Lina');page.locator('[data-action=younger]').click()
  assert page.locator('#family-name').input_value()=='Lina'
  page.locator('[data-sex=garcon]').click()
  assert page.locator('#family-name').input_value()=='Lina'
  page.locator('.family-preview button').click();assert page.locator('[data-avatar]').count()==8
  assert all(int(v)>=8 for v in page.locator('[data-avatar]').evaluate_all('(els)=>els.map(e=>e.dataset.avatar)'))
  page.locator('[data-action=back]').click();page.locator('[data-sex=fille]').click()
  page.locator('.family-preview button').click();assert page.locator('[data-avatar]').count()==8
  assert all(int(v)<8 for v in page.locator('[data-avatar]').evaluate_all('(els)=>els.map(e=>e.dataset.avatar)'))
  page.screenshot(path='/tmp/alif-family-avatars.png')
  page.locator('[data-avatar="7"]').click();page.locator('[data-action=use-avatar]').click()
  page.locator('#family-form button[type=submit]').click()
  assert '2 sur 2' in page.locator('#family-title').inner_text()
  page.locator('#family-name').fill('Adam');page.locator('[data-sex=garcon]').click();page.locator('#family-form button[type=submit]').click()
  assert page.locator('#pf').is_visible()
  profiles=json.loads(page.evaluate('localStorage.getItem("alifba.profils")'))
  assert len(profiles)==2 and profiles[0]['nom']=='Lina' and profiles[0]['age']==5 and profiles[0]['avatar']==7
  assert profiles[0]['sexe']=='fille' and profiles[1]['sexe']=='garcon' and profiles[1]['avatar']>=8
  lina,adam=[p['id'] for p in profiles]
  page.locator(f'#pfl button[data-id="{lina}"]').click()
  page.evaluate('(id)=>localStorage.setItem("alifba.p."+id,JSON.stringify({s:{},it:{},cf:{},vu:[2],son:0,aide:0,pg:0}))',lina)
  page.reload();page.wait_for_timeout(500)
  assert not page.locator('#family').is_visible() and not page.locator('#pf').is_visible()
  assert page.locator('#pnm').inner_text()=='Lina'
  page.locator('#prof').click();assert page.locator('#pq').is_visible() and not page.locator('#pf').is_visible()
  page.locator('#pqa button[data-ok=""]').first.click();assert page.locator('#pq').is_visible()
  page.locator('#pqc').click();assert page.locator('#pnm').inner_text()=='Lina'
  page.locator('#prof').click();page.locator('#pqa button[data-ok="1"]').click()
  page.locator(f'#pfl button[data-id="{adam}"]').click();assert page.locator('#pnm').inner_text()=='Adam',(page.locator('#pnm').inner_text(),errors)
  page.locator('#prof').click();page.locator('#pqa button[data-ok="1"]').click()
  page.locator(f'#pfl button[data-edit="{adam}"]').click()
  page.locator('#family-name').fill('Adam test')
  # A synthetic local picture is uploaded through the same file input as the gallery.
  with page.expect_file_chooser() as picker: page.locator('[data-action=photo]').click()
  picker.value.set_files(str(ROOT/'public/images/family-avatars.png'))
  page.locator('#family-canvas').wait_for();page.locator('#family-zoom').fill('2')
  c=page.locator('#family-canvas');box=c.bounding_box()
  page.mouse.move(box['x']+160,box['y']+160);page.mouse.down();page.mouse.move(box['x']+190,box['y']+180);page.mouse.up()
  page.screenshot(path='/tmp/alif-family-crop.png')
  page.locator('[data-action=use-photo]').click()
  page.locator('[data-sex=fille]').click();assert page.locator('.family-preview img').count()==1
  page.locator('.family-preview button').click();assert page.locator('[data-avatar]').count()==8
  page.locator('[data-action=back]').click();assert page.locator('.family-preview img').count()==1
  page.locator('#family-form button[type=submit]').click()
  profiles=json.loads(page.evaluate('localStorage.getItem("alifba.profils")'))
  assert profiles[1]['photo'].startswith('data:image/jpeg;base64,') and profiles[1]['nom']=='Adam test'
  assert json.loads(page.evaluate('(id)=>localStorage.getItem("alifba.p."+id)',lina))['vu']==[2]
  # Add several children from the protected selection.
  page.locator('#family-add').click();page.locator('[data-action=more]').click();page.locator('[data-action=begin]').click()
  for name in ['Nour','Sami']:
   page.locator('#family-name').fill(name);page.locator('#family-form button[type=submit]').click()
  assert len(json.loads(page.evaluate('localStorage.getItem("alifba.profils")')))==4
  # Cancellation never adds a partial child; parent entry still uses the shared gate.
  page.locator('#family-add').click();page.locator('[data-action=begin]').click()
  page.locator('#family-name').fill('Annulé');page.locator('[data-action=cancel]').click()
  assert len(json.loads(page.evaluate('localStorage.getItem("alifba.profils")')))==4
  page.keyboard.press('Escape');page.locator('#par').click()
  assert page.locator('#pq').is_visible()
  page.locator('#pqa button[data-ok="1"]').click();assert page.locator('#pp').is_visible()
  page.locator('#ppc').click()
  # The atlas is a real bundled asset, and the assistant fits phone/landscape/tablet.
  assert page.request.get(url+'images/family-avatars.png').status==200
  page.locator('#prof').click();page.locator('#pqa button[data-ok="1"]').click()
  page.locator('#family-add').click()
  for w,h in [(320,568),(844,390),(1200,800)]:
   page.set_viewport_size({'width':w,'height':h})
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
   page.locator('[data-action=begin]').click()
   assert page.locator('#family-name').is_visible()
   page.locator('[data-action=back]').click()
  page.locator('[data-action=cancel]').click()
  # Old profiles are completed without changing their IDs or progress.
  legacy=browser.new_context(viewport={'width':390,'height':844},service_workers='block')
  old=legacy.new_page();old.add_init_script('''localStorage.setItem('alifba.profils',JSON.stringify([{id:'amir',nom:'Amir',c:0},{id:'iyed',nom:'Iyed',c:1}]));localStorage.setItem('alifba.profil',JSON.stringify('amir'));localStorage.setItem('alifba.p.amir',JSON.stringify({s:{},it:{},cf:{},vu:[2,3],son:0,aide:0,pg:0}));''')
  old.goto(url);old.locator('[data-action=begin]').wait_for();old.locator('[data-action=begin]').click()
  for _ in range(2): old.locator('#family-form button[type=submit]').click()
  assert json.loads(old.evaluate('localStorage.getItem("alifba.profils")'))[0]['id']=='amir'
  assert json.loads(old.evaluate('localStorage.getItem("alifba.p.amir")'))['vu']==[2,3]
  assert not errors,errors
  browser.close()
 server.shutdown();print('PASS: clickable portrait, sex selection and filtered avatars, personal photo preserved, setup, persistence, math gate, additions, legacy progress; no JS errors')
if __name__=='__main__': run()
