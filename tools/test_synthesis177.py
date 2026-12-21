"""Unrecorded picture names keep Arabic TTS despite empty/incomplete voice lists."""
import threading
from test_audio import *
from audit_image_audio import inventory
from test_recorded_audio157 import SYNTH

server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
missing=[r for r in inventory() if not r['available']]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,
        args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844});errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    html=(ROOT/'dist/index.html').read_text()
    a,z=html.index('function answerNext('),html.index('function mark(')
    html=html[:a]+'function answerNext(fn){window.next177=fn}\n'+html[z:]
    page.route('**/index.html',lambda r:r.fulfill(body=html,content_type='text/html'))
    page.add_init_script(INIT+SYNTH+"speechSynthesis.speak=u=>{window.lastUtterance=u;spoken.push({text:u.text,lang:u.lang,voice:u.voice?.lang||null});u.onstart?.();setTimeout(()=>u.onend?.(),40)};")
    page.goto(f'http://localhost:{server.server_port}/index.html')
    page.wait_for_function('window.ABT && !document.querySelector("#spl")')
    page.evaluate('AlifAudio.settings({enabled:false});ABT.vxStop();ABT.hideAll()')
    # Actual shared image clicks, all uncovered image names, all voice-list states.
    for voices in [[],[{'lang':'fr-FR','name':'French only'}],[{'lang':'ar-SA','name':'Arabic'}]]:
        page.evaluate('v=>testVoices=v',voices)
        count=page.evaluate('''async rows=>{const box=document.createElement('div'),image=new Image(100,100);box.append(image);document.body.append(box);
          const wait=async test=>{for(let n=0;n<300;n++){if(test())return;await new Promise(r=>setTimeout(r,10))}throw Error('Missing synthesis '+image.src)};
          for(const row of rows){ABT.vxStop();image.src=row.image;await wait(()=>image.hasAttribute('data-image-replay'));spoken=[];image.click();await wait(()=>spoken.length===1);
            const u=spoken[0];if(u.text!==row.text||!/^ar/.test(u.lang)||(u.voice&&!/^ar/.test(u.voice)))throw Error(JSON.stringify({row,u}));}
          ABT.vxStop();box.remove();return rows.length}''',missing)
        assert count==len(missing)
        print('PASS:',count,'unrecorded picture clicks request Arabic; enumerated voices:',voices,flush=True)
    # A late voice list is selected on the next request without reloading.
    page.evaluate('testVoices=[];ABT.say("بَقَّالَة");testVoices=[{lang:"ar-EG",name:"Late Arabic"}];speechSynthesis.dispatchEvent(new Event("voiceschanged"));spoken=[];ABT.say("بَقَّالَة")')
    assert page.evaluate('spoken.length===1 && spoken[0].lang==="ar-EG" && spoken[0].voice==="ar-EG"')
    # Genuine unsupported-language errors are visible; retry recovers, callbacks once.
    page.evaluate('''()=>{ABT.vxStop();window.savedSpeak=speechSynthesis.speak;speechSynthesis.speak=u=>{u.onerror?.({error:'language-unavailable'});u.onend?.()};window.done177=0;ABT.play(null,'بَقَّالَة',()=>done177++)}''')
    assert page.evaluate('done177===1 && !document.querySelector("#voice").hidden')
    page.evaluate('speechSynthesis.speak=savedSpeak;ABT.say("بَقَّالَة")')
    assert page.locator('#voice').evaluate('e=>e.hidden')
    # Visit and replay grocery in both city modes, portrait and landscape.
    for w,h in [(390,844),(844,390)]:
        page.set_viewport_size({'width':w,'height':h})
        for mode in ['mm','nb']:
            page.evaluate('''mode=>{ABT.stQuit();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.lvOpen(mode);document.querySelector('#lvp').click();ABT.helpClose();ABT.vxStop();testVoices=[];
              const m=ABT.states[mode],p=ABT.places.items.find(p=>p.id==='grocery');m.places=[p,...ABT.places.items.filter(o=>o.firstId!==p.firstId).slice(0,2)];m.c=m.places.map(p=>ABT.ord().find(l=>l.id===p.firstId));
              if(mode==='mm')m.t[0]=m.c[0];else m.t[0]={ar:'أُرِيدُ الطَّعَامَ.',audio:null,answers:['grocery']};m.awaiting=false;m.moving=false;document.querySelector('#'+mode).dataset.cityReady='1';ABT.mDraw();spoken=[]}''',mode)
            page.locator(f'#{mode} .hs[data-place=grocery]').click(force=True)
            page.wait_for_function('spoken.some(u=>u.text==="بَقَّالَة" && u.lang==="ar-SA")')
            page.wait_for_function('mode=>!ABT.states[mode].moving',arg=mode)
            assert page.evaluate('mode=>ABT.states[mode].score9.a[0]===true',mode)
            page.evaluate('spoken=[]')
            page.locator(f'#{mode} .hs[data-place=grocery]').click(force=True)
            page.wait_for_function('spoken.some(u=>u.text==="بَقَّالَة" && u.lang==="ar-SA")')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        print('PASS: grocery arrival, replay and score in both city games at',w,h,flush=True)
    assert not errors,errors
    browser.close()
server.shutdown()
