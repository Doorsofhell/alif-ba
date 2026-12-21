"""All pedagogical image names, real arrival/replay audio and offline coverage."""
import os, threading
from test_audio import *
from audit_image_audio import inventory

rows = inventory()
assert len(rows) == 347
partial_audio = os.environ.get('IMAGE_AUDIO_PARTIAL') == '1'
if partial_audio:
    rows = [r for r in rows if r['available']]
else:
    assert all(row['available'] for row in rows), [r for r in rows if not r['available']]
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT/'dist')))
threading.Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'), headless=True,
        args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    page = browser.new_page(viewport={'width':390, 'height':844})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    html = (ROOT/'dist/index.html').read_text()
    a, z = html.index('function answerNext('), html.index('function mark(')
    html = html[:a] + 'function answerNext(fn){window.nextImage174=fn}\n' + html[z:]
    html = html.replace('window.ABT={places:PLACES', 'window.ABT={guidedCity:()=>{ST={L:order.slice(0,5)};ROUNDS=3;mStart()},mRound,places:PLACES')
    page.route('**/index.html', lambda route: route.fulfill(body=html, content_type='text/html'))
    page.add_init_script(INIT + "navigator.serviceWorker.register=()=>Promise.resolve(null);speechSynthesis.getVoices=()=>[];localStorage.setItem('alifba.audio.v1',JSON.stringify({enabled:false}));")
    page.goto(f'http://localhost:{server.server_port}/index.html')
    page.wait_for_function('window.ABT && !document.querySelector("#spl")')
    page.emulate_media(reduced_motion='reduce')
    # Decode every distinct file and detect empty/silent clips in the actual browser.
    files = sorted({row['audio'] for row in rows})
    if not os.environ.get('IMAGE_AUDIO_CITY_ONLY'):
        decoded = page.evaluate('''async files=>{const c=new AudioContext();for(const f of files){
            const r=await fetch(f);if(!r.ok)throw Error(f);const b=await c.decodeAudioData(await r.arrayBuffer());
            let peak=0;for(const x of b.getChannelData(0))peak=Math.max(peak,Math.abs(x));
            if(b.duration<.15||peak<.01)throw Error('Empty sound '+f)}await c.close();return files.length}''', files)
        print('PASS:', decoded, 'distinct recorded names decode and contain sound', flush=True)
        # Exercise the shared picture handler for ALL images. Read the actual media event,
        # not a mocked play function; system Arabic voices are deliberately unavailable.
        played = page.evaluate('''async rows=>{ABT.hideAll();const box=document.createElement('div');box.id='image-audio174';
            const image=new Image(100,100);box.append(image);document.body.append(box);let count=0;
            const wait=async test=>{for(let t=0;t<400;t++){if(test())return;await new Promise(r=>setTimeout(r,10))}throw Error('Image did not speak '+image.src)};
            for(const row of rows){ABT.vxStop();image.src=row.image;await wait(()=>image.hasAttribute('data-image-replay'));
              events=[];image.click();await wait(()=>events.some(e=>e.n==='playing'&&new URL(e.src).pathname.endsWith('/'+row.audio)));
              if(events.some(e=>e.n==='error'))throw Error(row.image);count++}
            ABT.vxStop();box.remove();return count}''', rows)
        assert played == len(rows)
        print('PASS:', played, 'image click handlers start their exact recorded names without system TTS', flush=True)
    def city(mode, ident, wrong=False):
        page.evaluate('''([mode,id,wrong])=>{if(ABT.X)ABT.xClose();ABT.stQuit();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);
          ABT.lvOpen(mode);document.querySelector('#lvp').click();ABT.helpClose();ABT.vxStop();
          const m=ABT.states[mode],p=ABT.places.items.find(p=>p.id===id);
          const other=ABT.places.items.filter(o=>o.firstId!==p.firstId).slice(0,2);m.places=[p,...other];m.c=m.places.map(p=>ABT.ord().find(l=>l.id===p.firstId));
          if(mode==='mm')m.t[0]=wrong?m.c[1]:m.c[0];else m.t[0]={ar:'أُرِيدُ الْخُبْزَ.',audio:null,answers:[wrong?other[0].id:p.id]};
          m.awaiting=false;m.moving=false;document.querySelector('#'+mode).dataset.cityReady='1';ABT.mDraw();events=[]}''', [mode, ident, wrong])
        source = next(row['audio'] for row in rows if row['image']==f'img/place-{ident}.svg')
        page.locator(f'#{mode} .hs[data-place="{ident}"]').click(force=True)
        page.wait_for_function('src=>events.some(e=>e.n==="ended"&&new URL(e.src).pathname.endsWith("/"+src))', arg=source)
        assert page.evaluate('g=>(ABT.states[g].score9.a[0])', mode) == (not wrong)
        assert page.evaluate('g=>ABT.states[g].travel.last', mode) == ident
        if not wrong:
            page.evaluate('events=[]')
            page.locator(f'#{mode} .hs[data-place="{ident}"]').click(force=True)
            page.wait_for_function('src=>events.some(e=>e.n==="ended"&&new URL(e.src).pathname.endsWith("/"+src))', arg=source)
    for w,h in [(390,844),(844,390)]:
        page.set_viewport_size({'width':w,'height':h})
        for mode in ['mm','nb']:
            for ident in (['home','airport','library','jeweller'] if partial_audio else ['grocery','bakery','pharmacy','library']):
                city(mode, ident)
            city(mode, 'library' if partial_audio else 'grocery', wrong=True)
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        print('PASS: arrival and destination replay, both city games, correct/incorrect score preserved at',w,h,flush=True)
    # A guided lesson keeps its retry and return journey; the chosen place still speaks.
    page.evaluate("ABT.stQuit();ABT.hideAll();document.querySelectorAll('.ov,.dlg').forEach(e=>e.hidden=true);ABT.guidedCity();ABT.vxStop()")
    previous=page.evaluate('ABT.states.mm.travel.point')
    page.evaluate("const m=ABT.states.mm;m.t[0]=ABT.ord().find(l=>l.id===24);m.places=['home','school','library'].map(id=>ABT.places.items.find(p=>p.id===id));m.c=m.places.map(p=>ABT.ord().find(l=>l.id===p.firstId));m.awaiting=false;m.moving=false;document.querySelector('#mm').dataset.cityReady='1';ABT.mDraw();events=[];window.nextImage174=null")
    page.locator('#mm .hs[data-place=home]').click(force=True)
    page.wait_for_function("events.some(e=>e.n==='ended'&&e.src.includes('mot_02_2.mp3'))")
    page.wait_for_function('!!nextImage174')
    assert page.evaluate('ABT.states.mm.travel.point')==previous
    page.evaluate('nextImage174()')
    assert page.evaluate('!ABT.states.mm.busy && !ABT.states.mm.score9')
    print('PASS: guided retry keeps its score rules and return journey; visited name is complete',flush=True)
    sw = (ROOT/'dist/sw.js').read_text()
    assert all('./'+f in sw for f in files)
    assert not errors, errors
    browser.close()
server.shutdown()
print('PASS: exact names, no media/JS errors, all tested recordings precached; scope:',len(rows),'images')
