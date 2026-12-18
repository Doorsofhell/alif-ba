"""Rapid retry regression: an obsolete delay must never cut the next reaction."""
import sys,threading,os
from test_audio import ROOT,Quiet,INIT
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);page=b.new_page();page.add_init_script(INIT);page.goto(f'http://localhost:{s.server_port}/');page.wait_for_function('window.ABT && !document.querySelector("#spl")');page.evaluate('ABT.lvOpen("gm")');page.locator('#lvp').click();page.evaluate('ABT.helpClose()');page.evaluate('events=[];ABT.play("audio/lettre_02.mp3","ب")');page.wait_for_function('events.some(e=>e.n==="ended") && AlifAudio.status.foreground===0 && AlifAudio.status.playing');page.wait_for_timeout(500)
 r=page.evaluate('''async()=>{events=[];let valid=true,calls=[];AlifAudio.react('error');AlifAudio.beforeLesson(()=>calls.push('old'),()=>valid);await new Promise(r=>setTimeout(r,600));valid=false;AlifAudio.react('success');AlifAudio.beforeLesson(()=>calls.push('new'));await new Promise(r=>setTimeout(r,1600));return {calls,events}}''');assert r['calls']==['new'],r
 starts=[e for e in r['events'] if e.get('phase')=='start' and e['type']=='success'];assert starts,r
 st=starts[0];stops=[e for e in r['events'] if e.get('phase')=='stop' and e['type']=='success' and e['t']>st['t']];assert stops and stops[0]['t']-st['t']>=st['duration']-60,r
 print('Rapid retries: obsolete callback canceled; latest reaction completed; exactly one lesson callback')
 b.close()
s.shutdown()
