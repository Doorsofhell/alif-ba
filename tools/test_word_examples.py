"""Word/image feedback, guardian variants, memory, nature and cancellation.

Build first. CHROMIUM_PATH=/path/to/chromium python3 tools/test_word_examples.py
"""
import os, threading
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from test_audio import ROOT, Quiet, INIT

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'), headless=True,
        args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    page = browser.new_page(viewport={'width':390, 'height':844})
    page.add_init_script(INIT + '''
      const originalSpeak=speechSynthesis.speak.bind(speechSynthesis);
      speechSynthesis.speak=u=>{events.push({speech:u.text,t:performance.now()});originalSpeak(u)};
    ''')
    page.emulate_media(reduced_motion='reduce')
    errors=[]
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(f'http://localhost:{server.server_port}/')
    page.wait_for_function('window.ABT && !document.querySelector("#spl")')
    page.keyboard.press('Shift')
    page.wait_for_function('AlifAudio.status.naturePlaying')
    assert not page.evaluate('AlifAudio.status.playing')
    page.evaluate('''() => {const m=document.querySelector('#map'),b=m.querySelector('[data-c="1"]');m.scrollTop=parseFloat(b.style.top)-m.clientHeight/2}''')
    page.wait_for_function('AlifAudio.status.natureTheme===1')
    for world in range(10):
        page.evaluate('w=>AlifAudio.homeWorld(w)',world)
        page.wait_for_function('w=>AlifAudio.status.natureTheme===w',arg=world)
    page.evaluate('AlifAudio.foreground("test",true)')
    page.wait_for_timeout(650)
    assert page.evaluate('AlifAudio.status.natureGain') < .001
    page.evaluate('AlifAudio.foreground("test",false)')
    page.wait_for_timeout(650)
    assert page.evaluate('AlifAudio.status.natureGain') > .01
    page.evaluate('AlifAudio.pause()')
    assert not page.evaluate('AlifAudio.status.naturePlaying')
    page.evaluate('AlifAudio.resume()')
    page.wait_for_function('AlifAudio.status.naturePlaying')
    page.evaluate('AlifAudio.settings({nature:false})')
    assert not page.evaluate('AlifAudio.status.naturePlaying')
    page.evaluate('AlifAudio.settings({nature:true})')
    page.wait_for_function('AlifAudio.status.naturePlaying')
    print('Home: nature only, world switch, speech priority, pause, independent toggle', flush=True)

    page.evaluate('ABT.lvOpen("gm");document.querySelector("#lvp").click();ABT.helpClose()')
    page.wait_for_timeout(400)
    assert not page.evaluate('AlifAudio.status.naturePlaying')
    target=page.evaluate('ABT.states.gm.t[ABT.states.gm.i].id')
    card=page.locator(f'#gch button[data-id="{target}"]')
    image=card.locator('img').get_attribute('src')
    expected=page.evaluate('i=>ABT.wordForImage(i)', image)
    card.click()
    cue=page.locator('#gm > .gtl.ex')
    page.wait_for_function('!!document.querySelector("#gm > .gtl.ex")')
    assert cue.get_attribute('data-word-image')==image
    assert cue.get_attribute('data-word-ar')==expected['arabe']
    page.wait_for_function('x=>events.some(e=>x.audio?e.n==="playing"&&e.src.endsWith(x.audio):e.speech===x.arabe)', arg=expected, timeout=10000)
    print('Letter choice: displayed picture, Arabic label and spoken word match', flush=True)
    page.keyboard.press('Escape')

    page.evaluate('ABT.store.set("mas",false);ABT.lvOpen("ym");document.querySelector("#lvp").click();ABT.helpClose()')
    pairs=page.evaluate('ABT.states.ym.c')
    index=next(i for i,v in enumerate(pairs) if v['t']=='I')
    word=pairs[index]['w']['m']
    page.locator(f'#ygr button[data-k="{index}"]').click()
    cue=page.locator('#ym > .gtl.ex')
    assert cue.is_visible()
    assert cue.get_attribute('data-word-image')==word['image']
    assert cue.get_attribute('data-word-ar')==word['arabe']
    page.keyboard.press('Escape')
    print('Memory: same component and matching word, including with fox disabled',flush=True)

    for width,height in [(360,640),(844,390),(1200,800)]:
        page.set_viewport_size({'width':width,'height':height})
        for world in range(10):
            page.evaluate('w=>ABT.bsStart(w)', world)
            # Start on a letter-choice challenge; some worlds omit pure letters.
            for _ in range(100):
                page.evaluate('w=>ABT.bsStart(w)',world)
                q=page.evaluate('ABT.states.bs.T[0]')
                if q['t'] in ('l','f','k'): break
            else: raise AssertionError('No letter-choice round')
            assert page.locator('#bs > .gtl.ex').count()==0
            index=next(i for i,v in enumerate(q['o']) if v==q['a'])
            page.locator(f'#bsq button[data-k="{index}"]').evaluate('(b)=>b.click()')
            cue=page.locator('#bs > .gtl.ex')
            page.wait_for_function('!!document.querySelector("#bs > .gtl.ex")')
            assert cue.is_visible(),(width,height,world)
            rect=cue.bounding_box()
            assert rect['x']>=0 and rect['x']+rect['width']<=width+1
            assert rect['y']>=0 and rect['y']+rect['height']<height-70
            assert cue.locator('img').count()==1,(width,world,q,cue.evaluate('(e)=>e.outerHTML'))
            if world==1: page.screenshot(path=f'/tmp/alif-ba-crocodile-{width}.png')
            # Leaving during deferred audio must cancel this scene's lesson.
            page.keyboard.press('Escape')
            page.wait_for_timeout(30)
    print('10 guardians × 3 viewports: common word-image component visible and inside viewport', flush=True)
    page.wait_for_timeout(1200)
    assert not page.locator('#bs').is_visible()
    assert not errors, errors
    print('No browser errors',flush=True)
    browser.close()
server.shutdown()
