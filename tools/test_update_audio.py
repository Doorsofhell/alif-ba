"""Cached-code upgrade, preserved world unlocks, louder nature, and original FX."""
import os,subprocess,threading
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from test_audio import ROOT,Quiet,INIT
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 c=b.new_context(service_workers='block');c.add_init_script(INIT+'localStorage.setItem("alifba.boss.amir.0","true");');p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
 old=subprocess.check_output(['git','show','b2217eff:public/game-audio.js'],cwd=ROOT,text=True)
 c.route('**/game-audio.js*',lambda route:route.fulfill(body=old,content_type='application/javascript'))
 p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")')
 assert p.evaluate('ABT.avOpen(1,0)')
 assert p.evaluate('ABT.store.get("integration144.amir")')==[0]
 assert not err,err
 c.close()
 c=b.new_context(service_workers='block');c.add_init_script(INIT);p=c.new_page();p.goto(f'http://localhost:{s.server_port}/');p.wait_for_function('window.ABT && !document.querySelector("#spl")');p.keyboard.press('Shift')
 p.wait_for_function('AlifAudio.status.naturePlaying');p.wait_for_timeout(800)
 assert .39<=p.evaluate('AlifAudio.status.natureGain')<=.41
 p.evaluate('AlifAudio.foreground("test",true)');p.wait_for_timeout(650);assert p.evaluate('AlifAudio.status.natureGain')<.001
 p.evaluate('AlifAudio.foreground("test",false)');p.wait_for_timeout(650);assert p.evaluate('AlifAudio.status.natureGain')>.39
 decoded=p.evaluate('''async()=>{const c=new AudioContext(),d=[];for(const f of ['pop','chuff']){const r=await fetch('audio/effects/'+f+'.ogg');d.push((await c.decodeAudioData(await r.arrayBuffer())).duration)}await c.close();return d}''')
 assert .08<decoded[0]<.2 and .5<decoded[1]<.8,decoded
 p.evaluate('ABT.lvOpen("gm");document.querySelector("#lvp").click();ABT.helpClose()');p.wait_for_timeout(1800);p.wait_for_function('AlifAudio.status.foreground===0')
 p.evaluate('window.fx=[];document.addEventListener("alifba:effect",e=>fx.push(e.detail.kind));AlifAudio.effect("pop")');p.wait_for_function('fx.includes("pop")')
 p.wait_for_function('AlifAudio.status.foreground===0');p.wait_for_timeout(200)
 p.evaluate('AlifAudio.effect("chuff")');p.wait_for_function('fx.includes("chuff")')
 assert not p.evaluate('AlifAudio.status.naturePlaying')
 p.evaluate('ABT.stories.close();ABT.xClose();ABT.hideAll();document.querySelectorAll(".ov").forEach(e=>e.hidden=true)');p.keyboard.press('Shift')
 p.evaluate('history.back();setTimeout(()=>history.back(),20)');p.wait_for_selector('#quit-confirm',state='visible');p.wait_for_timeout(100)
 assert p.locator('#quit-confirm').is_visible();p.locator('#quit-no').click()

 print('PASS: stale audio code cannot block startup; completed worlds remain open; nature +8 dB with speech muting; pop and chuff decode/play',flush=True)
 b.close()
s.shutdown()
