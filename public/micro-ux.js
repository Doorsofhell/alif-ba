/* Small, silent feedback. Never owns answers, audio playback, navigation or scores. */
(() => {
  'use strict';
  const reduced=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
  const visible=e=>!!e&&e.isConnected&&!e.closest('[hidden]')&&!!e.getClientRects().length;
  const cards='.gc,.ko,.lc,.family-card,.phrase-choice,.hc,.tile,.train-wagon,.xb';
  const listen='button.audio-listen,button.phrase-hero,button.hsp,button.xsp,button.say,button[aria-label*="coute" i],#gsp,#bsp,#asp,#tsp,#msp,#lsp,#ksp,#vsp,#slsp';
  const top=()=>[...document.querySelectorAll('.ov')].filter(e=>!e.hidden).at(-1);
  let press=null,voice=null;
  const rounds=new Map();
  function release(){if(press)press.el.removeAttribute('data-ux-press');press=null}
  function begin(el,id,x,y){release();if(!el.classList.contains('ux-tactile')){el.style.transition=getComputedStyle(el).transition+', scale 90ms ease-out, translate 90ms ease-out';el.classList.add('ux-tactile')}press={el,id,x,y};el.setAttribute('data-ux-press','')}
  document.addEventListener('pointerdown',e=>{
    const el=e.target.closest?.('button');
    if(e.isPrimary===false||e.button!==0||!el?.matches(cards)||el.disabled||el.getAttribute('aria-disabled')==='true'||el.closest('#nav,#mbar')||el.matches('.fish,.bl,.fl,.tf,.ct,.vv'))return;
    begin(el,e.pointerId,e.clientX,e.clientY)
  },true);
  document.addEventListener('pointermove',e=>{if(press?.id===e.pointerId&&Math.hypot(e.clientX-press.x,e.clientY-press.y)>10)release()},true);
  for(const name of ['pointerup','pointercancel','lostpointercapture'])document.addEventListener(name,e=>{if(press?.id===e.pointerId)release()},true);
  document.addEventListener('keydown',e=>{if(e.repeat||!['Enter',' '].includes(e.key))return;const el=e.target.closest?.('button');if(el?.matches(cards)&&!el.disabled&&!el.matches('.fish,.bl,.fl,.tf,.ct,.vv'))begin(el,'key',0,0)},true);
  document.addEventListener('keyup',e=>{if(['Enter',' ','Escape'].includes(e.key))release()},true);
  window.addEventListener('blur',release);
  function stopVoice(){if(!voice)return;const {el,icon,busy}=voice;el.removeAttribute('data-ux-speaking');if(busy===null)el.removeAttribute('aria-busy');else el.setAttribute('aria-busy',busy);icon?.classList.remove('ux-voice-icon');voice=null}
  function voiceState(source,on){
    if(!on){if(voice?.source===source)stopVoice();return}
    stopVoice();if(document.hidden||document.querySelector('.dlg:not([hidden]),#lv:not([hidden])'))return;
    const root=top();if(!root)return;
    const el=[...root.querySelectorAll(listen)].find(visible);if(!el)return;
    const icon=el.querySelector('.phrase-listen svg')||el.querySelector('.pqs svg')||el.querySelector('svg');
    voice={source,el,icon,busy:el.getAttribute('aria-busy')};el.setAttribute('data-ux-speaking','');el.setAttribute('aria-busy','true');icon?.classList.add('ux-voice-icon')
  }
  function cancelRound(id){const old=rounds.get(id);if(!old)return;cancelAnimationFrame(old.frame);old.animations.forEach(a=>a.cancel());old.nodes.forEach(n=>n.remove());rounds.delete(id)}
  function round(id){
    cancelRound(id);if(reduced()||document.hidden)return;
    const job={frame:0,animations:[],nodes:[]};rounds.set(id,job);
    job.frame=requestAnimationFrame(()=>{
      const root=document.getElementById(id);if(!visible(root)||reduced()){cancelRound(id);return}
      const animate=(el,frames,duration)=>{if(!el)return;const a=el.animate(frames,{duration,easing:'ease-out'});job.animations.push(a);a.finished.catch(()=>{}).then(()=>{if(rounds.get(id)!==job)return;if(job.animations.every(a=>a.playState==='finished'||a.playState==='idle')){job.nodes.forEach(n=>n.remove());rounds.delete(id)}})};
      if(id==='xt')animate(root.querySelector('.locomotive'),[{transform:'translateX(-16px)',opacity:.65},{transform:'translateX(0)',opacity:1}],280);
      else if(id==='xp')animate(root.querySelector('.wave'),[{backgroundPosition:'0px 0px'},{backgroundPosition:'40px 0px'}],600);
      else if(id==='xr'){
        const track=root.querySelector('.rtk');if(track)for(let i=0;i<3;i++){const dot=document.createElement('i');dot.className='ux-sand-puff';dot.style.left=(17+i*3)+'%';dot.style.bottom=(5+i%2*4)+'px';dot.setAttribute('aria-hidden','true');track.append(dot);job.nodes.push(dot);animate(dot,[{transform:'translate(0,0) scale(.5)',opacity:0},{opacity:.5,offset:.3},{transform:'translate(-18px,-6px) scale(1.3)',opacity:0}],380+i*45)}
      }else animate(root.querySelector('.letter-hint'),[{opacity:.55},{opacity:1}],220);
      if(!job.animations.length)rounds.delete(id)
    })
  }
  document.addEventListener('visibilitychange',()=>{if(document.hidden){release();stopVoice();[...rounds.keys()].forEach(cancelRound)}});
  new MutationObserver(()=>{if(press&&!visible(press.el))release();if(voice&&!visible(voice.el))stopVoice();for(const id of rounds.keys())if(!visible(document.getElementById(id)))cancelRound(id)}).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden']});
  const motion=matchMedia('(prefers-reduced-motion: reduce)');motion.addEventListener('change',()=>{if(motion.matches)[...rounds.keys()].forEach(cancelRound)});
  const reactions=new Map();
  function react(kind){
    const root=top();if(!root||document.hidden)return;
    document.dispatchEvent(new CustomEvent('alifba:visual-reaction',{detail:{kind}}));
    if(reduced())return;
    root.querySelectorAll('.player-actor .actor-rig').forEach(el=>{
      clearTimeout(reactions.get(el));el.removeAttribute('data-ux-reaction');void el.getBoundingClientRect();el.setAttribute('data-ux-reaction',kind);
      reactions.set(el,setTimeout(()=>{el.removeAttribute('data-ux-reaction');reactions.delete(el)},550))
    })
  }
  document.addEventListener('visibilitychange',()=>{if(document.hidden)for(const [el,timer] of reactions){clearTimeout(timer);el.removeAttribute('data-ux-reaction');reactions.delete(el)}});
  window.AlifUX={voice:voiceState,stopVoice,round,react};
})();
