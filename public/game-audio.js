/* Alif-ba v1.36 — independent ambience, never owns learning audio or progress. */
(() => {
  'use strict';
  const defaults={enabled:true,effects:true,music:true,nature:true,musicVolume:0.22,effectVolume:0.7,natureVolume:0.16};
  const key='alifba.audio.v1';
  let prefs;try{prefs={...defaults,...JSON.parse(localStorage.getItem(key)||'{}')}}catch(_){prefs={...defaults}}
  const legacy=new URLSearchParams(location.search).get('audio')==='legacy';
  const games=new Set('gm vm bm cm am fq zt mm lm pc ym vf sl xp xt xc xr xl xm xn xq xk xj xf xu xh xw st bs hr win'.split(' '));
  const clips={success:'success',correct:'correct',error:'error',surprise:'surprise',victory:'victory',encourage:'encourage',wait:'wait'};
  const poses={success:'ok',correct:'ok',error:'ko',surprise:'think',victory:'ok',encourage:'ok',wait:'think'};
  const ends='#gend,#gend2,#gend3,#gend4,#cend,#zend,#tbend,#mend,#lend,#yend,#kend,#vfe,#sle,.xe';
  const raw=new Map(),buffers=new Map(),loads=new Map(),speakers=new Set(),highlighted=new WeakMap(),wrong=new WeakMap();
  let pressed=null,pressedAt=0;
  let ctx,fxGain,bgmGain,musicNode=null,fxNode=null,fxEnd=0,fxTimer,fxSerial=0;
  let cueNode=null;let nativePaused=false;
  let natureGain,natureNode=null,natureTheme=-1,homeTheme=0,natureEpoch=0;
  let current='',theme=0,musicTheme=-1,epoch=0,sceneQueued=false,pending=null,reactionQueued=false;
  let lastReaction=0,lastKind='',streak=0,disposed=false;
  const enabled=()=>!legacy&&prefs.enabled;
  const master=()=>{try{return Math.max(0,Math.min(1,JSON.parse(localStorage.getItem('alifba.vol')||'1')))}catch(_){return 1}};
  const visible=e=>e&&!e.hidden&&!e.closest('[hidden]');
  const home=()=>!document.hidden&&!nativePaused&&visible(document.querySelector('#map'))&&!document.querySelector('.ov:not([hidden]),.dlg:not([hidden]),.stars-overlay:not([hidden]),#spl,#hp:not([hidden]),#pp:not([hidden])');
  function scene(){if(document.querySelector('#pp:not([hidden]),.dlg:not([hidden]),#hp:not([hidden])'))return null;const ovs=[...document.querySelectorAll('.ov')].filter(e=>!e.hidden);const top=ovs.at(-1);return top&&games.has(top.id)?top:null}
  function ended(el=scene()){return !!el&&(el.id==='win'||[...el.querySelectorAll(ends)].some(visible)||!!el.querySelector('#bgo'))}
  function emit(phase,type,duration=0){document.dispatchEvent(new CustomEvent('alifba:fox-audio',{detail:{phase,type,pose:poses[type]||'idle',duration}}))}
  function gains(){if(!ctx)return;const now=ctx.currentTime,duck=speakers.size?0.25:1;
    fxGain.gain.setTargetAtTime(master()*prefs.effectVolume*(speakers.size?0:1),now,.018);
    bgmGain.gain.setTargetAtTime(enabled()&&prefs.music&&current&&!document.hidden&&!nativePaused?master()*prefs.musicVolume*duck:0,now,.10);
    natureGain.gain.setTargetAtTime(enabled()&&prefs.nature&&home()&&!speakers.size?master()*prefs.natureVolume*2.5:0,now,.08)}
  function stopEffect(keepCue=false){if(!keepCue&&cueNode){try{cueNode.stop()}catch(_){}cueNode=null}pending=null;fxSerial++;clearTimeout(fxTimer);if(fxNode){try{fxNode.stop()}catch(_){}fxNode=null}fxEnd=0;emit('stop',lastKind)}
  function stopMusic(){if(musicNode){try{musicNode.stop()}catch(_){}musicNode=null}musicTheme=-1}
  function stopNature(){natureEpoch++;if(natureNode){try{natureNode.stop()}catch(_){}natureNode=null}natureTheme=-1}
  async function updateNature(){if(!ctx||!enabled()||!prefs.nature||!home()){if(natureNode)stopNature();gains();return}
    if(natureNode&&natureTheme===homeTheme){gains();return}
    const token=natureEpoch,selected=homeTheme,b=await load('audio/nature/world-'+selected+'.ogg');
    if(!b||token!==natureEpoch||selected!==homeTheme||!enabled()||!prefs.nature||!home())return;
    if(natureNode&&natureTheme===selected)return;
    stopNature();const s=ctx.createBufferSource();s.buffer=b;s.loop=true;s.connect(natureGain);natureNode=s;natureTheme=selected;s.start();gains()}
  async function load(path){if(buffers.has(path))return buffers.get(path);if(!ctx)return null;
    if(!loads.has(path))loads.set(path,(async()=>{try{let bytes=raw.get(path);if(!bytes)bytes=await fetch(path).then(r=>{if(!r.ok)throw Error(r.status);return r.arrayBuffer()});const b=await ctx.decodeAudioData(bytes.slice(0));buffers.set(path,b);return b}catch(_){return null}finally{loads.delete(path)}})());
    return loads.get(path)}
  function unlock(){if(disposed||!enabled())return;
    if(!ctx){try{ctx=new(window.AudioContext||window.webkitAudioContext)();fxGain=ctx.createGain();bgmGain=ctx.createGain();natureGain=ctx.createGain();fxGain.connect(ctx.destination);bgmGain.connect(ctx.destination);natureGain.connect(ctx.destination);gains();['pop','chuff'].forEach(n=>load('audio/effects/'+n+'.ogg'));Object.values(clips).forEach(n=>load('audio/fox/'+n+'.mp3'))}catch(_){return}}
    ctx.resume().catch(()=>{});updateMusic();updateNature()}
  async function updateMusic(){if(!ctx||!enabled()||!prefs.music||!current||document.hidden||nativePaused){stopMusic();gains();return}
    if(musicNode&&musicTheme===theme){gains();return}
    const token=epoch,selected=theme,b=await load('audio/music/world-'+selected+'.ogg');
    if(!b||token!==epoch||!enabled()||!prefs.music||!current||document.hidden||nativePaused)return;
    if(musicNode&&musicTheme===selected)return;
    stopMusic();const s=ctx.createBufferSource();s.buffer=b;s.loop=true;s.connect(bgmGain);musicNode=s;musicTheme=selected;s.start();gains()}
  function sync(){sceneQueued=false;const s=scene(),next=s?s.id:'';
    if(next!==current){epoch++;stopEffect();stopMusic();document.querySelectorAll('.fly').forEach(e=>e.remove());current=next;streak=0}
    if(document.hidden){stopEffect();stopMusic()}else updateMusic();updateNature();gains()}
  function scheduleSync(){if(sceneQueued)return;sceneQueued=true;queueMicrotask(sync)}
  function start(type){if(!enabled()||!prefs.effects||!current||document.hidden||nativePaused||speakers.size)return false;
    let fox=true;try{fox=JSON.parse(localStorage.getItem('alifba.mas')||'true')}catch(_){}if(!fox)return false;
    const path='audio/fox/'+clips[type]+'.mp3',b=buffers.get(path);if(!ctx||!b||ctx.state!=='running')return false;
    stopEffect(true);const s=ctx.createBufferSource(),serial=++fxSerial;s.buffer=b;s.connect(fxGain);fxNode=s;fxEnd=performance.now()+b.duration*1000;lastKind=type;gains();
    s.onended=()=>{if(serial===fxSerial){fxNode=null;fxEnd=0;emit('stop',type)}};
    s.start();emit('start',type,b.duration*1000);return true}
  async function effect(kind){if(!['pop','chuff'].includes(kind)||!ctx||!enabled()||!prefs.effects||!current||speakers.size||document.hidden||nativePaused)return;const token=epoch,selected=current,b=await load('audio/effects/'+kind+'.ogg');if(!b||token!==epoch||selected!==current||speakers.size||document.hidden||nativePaused)return;if(cueNode){try{cueNode.stop()}catch(_){}}const node=ctx.createBufferSource();node.buffer=b;node.connect(fxGain);cueNode=node;node.onended=()=>{if(cueNode===node)cueNode=null};node.start();gains();document.dispatchEvent(new CustomEvent('alifba:effect',{detail:{kind}}))}
  function flush(){reactionQueued=false;if(!pending)return;const p=pending;pending=null;if(p.epoch!==epoch||p.scene!==(scene()?.id||''))return;
    const now=performance.now();if(now-lastReaction<240&&p.type===lastKind)return;
    if(start(p.type)){lastReaction=now;lastKind=p.type}}
  function react(type='success'){if(!clips[type])return;if(!enabled())return;sync();if(!current)return;
    if(type==='success'){if(ended())type='victory';else{streak++;type=streak%4===0?'encourage':streak%2===0?'correct':'success'}}
    if(type==='error')streak=0;
    const rank={wait:0,surprise:1,correct:2,encourage:2,success:3,error:4,victory:5};
    if(!pending||rank[type]>=rank[pending.type])pending={type,epoch,scene:current};
    if(!reactionQueued){reactionQueued=true;queueMicrotask(flush)}}
  /* A single bounded delay for response audio, canceled by its existing VXT token. */
  function beforeLesson(run,valid=()=>true){setTimeout(()=>{if(!valid())return;flush();const token=epoch,delay=enabled()?Math.min(1250,Math.max(0,fxEnd-performance.now())):0;
    if(!delay)return run();setTimeout(()=>{if(token!==epoch||!valid())return;stopEffect();run()},delay+12)},0)}
  function foreground(token,on){if(on){speakers.add(token);stopEffect()}else speakers.delete(token);gains()}
  function settings(patch){prefs={...prefs,...patch};prefs.musicVolume=Math.max(0,Math.min(.5,+prefs.musicVolume||0));prefs.effectVolume=Math.max(0,Math.min(1,+prefs.effectVolume||0));prefs.natureVolume=Math.max(0,Math.min(.5,+prefs.natureVolume||0));try{localStorage.setItem(key,JSON.stringify(prefs))}catch(_){}
    if(!enabled()||!prefs.effects)stopEffect();if(!enabled()||!prefs.music)stopMusic();unlock();sync();document.dispatchEvent(new CustomEvent('alifba:audio-settings'))}
  function world(n){n=Number.isInteger(n)&&n>=0&&n<10?n:0;if(n===theme)return;theme=n;epoch++;stopMusic();updateMusic()}
  function homeWorld(n){n=Number.isInteger(n)&&n>=0&&n<10?n:0;if(n===homeTheme)return;homeTheme=n;stopNature();updateNature()}
  function highlight(){} // Success uses the existing shared flyStar animation.
  const observer=new MutationObserver(records=>{let bad=false;const changed=records.filter(m=>m.oldValue!==m.target.getAttribute(m.attributeName));if(!changed.length)return;const active=scene();for(const m of changed){if(m.type==='attributes'&&m.attributeName==='class'){
      const e=m.target;if(e.closest('#mas,#masm,#masb,#mbar')||!active?.contains(e))continue;
      const old=new Set((m.oldValue||'').split(/\s+/));
      if((e.classList.contains('no')&&!old.has('no'))||(e.classList.contains('shk')&&!old.has('shk'))||(e.classList.contains('quiz-wrong')&&!old.has('quiz-wrong'))){if(performance.now()-(wrong.get(e)||-2000)>1300){wrong.set(e,performance.now());bad=true}}
      if((e.classList.contains('yes')&&!old.has('yes'))||(e.classList.contains('ok')&&!old.has('ok')))highlight(e)}
    }scheduleSync();if(bad)react('error')});
  function init(){observer.observe(document.body,{subtree:true,attributes:true,attributeFilter:['hidden','class'],attributeOldValue:true});sync();
    for(const n of Object.values(clips)){const path='audio/fox/'+n+'.mp3';fetch(path).then(r=>r.ok?r.arrayBuffer():null).then(b=>{if(b)raw.set(path,b)}).catch(()=>{})}}
  document.addEventListener('pointerdown',e=>{pressed=e.target.closest('button,canvas');pressedAt=performance.now();unlock()},{capture:true,passive:true});document.addEventListener('keydown',unlock,true);
  document.addEventListener('visibilitychange',sync);addEventListener('pagehide',()=>{epoch++;stopEffect();stopMusic();stopNature();ctx?.suspend().catch(()=>{})});
  window.AlifAudio={enabled,pause(){nativePaused=true;epoch++;stopEffect();stopMusic();stopNature();gains()},resume(){nativePaused=false;sync()},feedback(){},react,beforeLesson,foreground,clearForeground(){speakers.clear();gains()},settings,world,homeWorld,sync,highlight,effect,get prefs(){return{...prefs}},get status(){return{enabled:enabled(),epoch,scene:current,theme,musicTheme,playing:!!musicNode,naturePlaying:!!natureNode,natureTheme,homeTheme,natureGain:natureGain?.gain.value||0,effect:fxNode?lastKind:null,foreground:speakers.size,context:ctx?.state||'locked',musicGain:bgmGain?.gain.value||0}}};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
