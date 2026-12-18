"""Longer gameplay, navigation and inactivity checks; same setup as test_audio.py."""
import json, os, threading
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from test_audio import ROOT, Quiet, INIT

server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,
       args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':390,'height':844});errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)));page.add_init_script(INIT)
    page.goto(f'http://localhost:{server.server_port}/');page.wait_for_function('window.ABT && !document.querySelector("#spl")')
    page.evaluate('ABT.lvOpen("gm")');page.locator('#lvp').click();page.evaluate('ABT.helpClose()')
    for i in range(10):
        page.wait_for_function('!ABT.states.gm.busy')
        target=page.evaluate('ABT.states.gm.t[ABT.states.gm.i].id')
        page.locator(f'#gch button[data-id="{target}"]').click()
        page.wait_for_function('i=>ABT.states.gm.i>i',arg=i)
    assert page.locator('#gend').is_visible()
    progress=page.evaluate('localStorage.getItem("alifba.niv.amir.gm")')
    assert json.loads(progress)['s']['1'][0]==3,progress
    print('Complete 10-round game: 3 stars and saved level',flush=True)
    page.locator('#gag').click();page.wait_for_function('AlifAudio.status.foreground===0')
    target=page.evaluate('ABT.states.gm.t[ABT.states.gm.i].id')
    page.evaluate('events=[]');page.locator(f'#gch button[data-id="{target}"]').click()
    # Leave during the reaction delay. Neither its lesson nor ambience may start later.
    left=page.evaluate('document.querySelector("#gcl").click();performance.now()');page.wait_for_timeout(1600)
    assert not page.evaluate('AlifAudio.status.playing || AlifAudio.status.effect'),page.evaluate('AlifAudio.status')
    assert not any(e.get('n')=='playing' and e['t']>left for e in page.evaluate('events')),page.evaluate('events')
    print('Leaving during reaction cancels deferred teaching audio',flush=True)
    page.evaluate('ABT.lvOpen("vm")');page.locator('#lvp').click();page.evaluate('ABT.helpClose()')
    page.wait_for_function('AlifAudio.status.foreground===0');page.wait_for_timeout(500)
    correct=page.evaluate('ABT.states.vm.t[ABT.states.vm.r].v.k')
    page.evaluate('events=[]');page.locator(f'#vtr button[data-k="{correct}"]').click()
    page.wait_for_timeout(150);assert page.locator('.answer-halo').count()==0
    page.wait_for_function('ABT.states.vm.r===1')
    assert any(e.get('phase')=='start' and e.get('type')=='success' for e in page.evaluate('events'))
    print('Voyelle magique: new common success cue and progression',flush=True)
    page.wait_for_timeout(17000)
    bubble=page.locator('#masb')
    assert bubble.locator('[data-o="y"]').count()==0
    assert not page.locator('#hp').is_visible()
    assert any(e.get('phase')=='start' and e.get('type')=='wait' for e in page.evaluate('events'))
    print('Idle reminder has its sound and never asks for help',flush=True)
    progress=page.evaluate('localStorage.getItem("alifba.niv.amir.gm")')
    assert json.loads(progress)['s']['1'][0]==3
    page.evaluate('AlifAudio.settings({enabled:false})')
    assert page.evaluate('localStorage.getItem("alifba.niv.amir.gm")')==progress
    assert not errors,errors
    print('Saved level unchanged by fallback; no browser errors',flush=True)
    browser.close()
server.shutdown()
