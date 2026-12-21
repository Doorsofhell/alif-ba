/* One replay behavior for pedagogical pictures; answer cards keep their own actions. */
window.AlifImageReplay={create({wordForImage,play,recordingSources,question}){
 const selector='img,.word-example>svg,.gtl.ex>svg,.letter-hint',saved=new WeakMap();
 const visible=e=>e.isConnected&&!e.closest('[hidden]')&&e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden';
 function info(el){
  if(el.closest('.map-earned-rewards'))return null;
  if(el.parentElement?.closest('button,a,[role="button"]'))return null;
  if(el.matches('.letter-hint')){const scene=el.closest('.ov');return scene?{label:'Réécouter le son à trouver',run:()=>question(scene.id)}:null}
  if(el.closest('.letter-hint'))return null;
  const box=el.closest('[data-word-ar]'),word=wordForImage(el),text=box?.dataset.wordAr||word?.sign||word?.arabe;
  if(!text)return null;const audio=(word?.sign===text?word.signAudio:word?.arabe===text?word.audio:null)||recordingSources(text)[0];
  return{label:'Réécouter : '+(word?.francais||'le mot arabe'),run:()=>play(audio||null,text)}
 }
 function restore(el){const old=saved.get(el);if(!old)return;for(const [k,v] of Object.entries(old)){if(v===null)el.removeAttribute(k);else el.setAttribute(k,v)}el.removeAttribute('data-image-replay');saved.delete(el)}
 function decorate(el){const value=info(el);if(!value){restore(el);return}if(!saved.has(el))saved.set(el,Object.fromEntries(['role','tabindex','aria-label','aria-hidden','draggable'].map(k=>[k,el.getAttribute(k)])));el.setAttribute('data-image-replay','');el.setAttribute('role','button');el.setAttribute('tabindex','0');el.setAttribute('aria-label',value.label);el.removeAttribute('aria-hidden');el.setAttribute('draggable','false')}
 function scan(node){if(node.nodeType!==1)return;if(node.matches(selector))decorate(node);node.querySelectorAll(selector).forEach(decorate)}
 function activate(e){const el=e.target.closest?.('[data-image-replay]');if(!el||!visible(el)||e.defaultPrevented)return;const value=info(el);if(!value)return;e.preventDefault();e.stopImmediatePropagation();value.run()}
 document.addEventListener('click',activate,true);
 document.addEventListener('keydown',e=>{if(!e.repeat&&['Enter',' '].includes(e.key))activate(e)},true);
 new MutationObserver(changes=>{for(const c of changes){if(c.type==='attributes')scan(c.target);else c.addedNodes.forEach(scan)}}).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['src','data-word-ar']});
 scan(document.documentElement);return{refresh:()=>scan(document.documentElement)};
}};
