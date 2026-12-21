/* Rewards are derived from the existing child's best results, never accumulated separately. */
'use strict';
window.AlifMapRewards={create({scenery,house,visitors,esc}){
 const seen=new Map();let layer=null,signature='',timer=null;
 const reduced=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
 function cancel(){clearTimeout(timer);timer=null;layer?.querySelectorAll('.map-visitor').forEach(e=>e.remove());layer?.querySelectorAll('.map-reward-new').forEach(e=>e.classList.remove('map-reward-new'))}
 function sprite(asset,size,cls){const grid=asset.grid||2;return `<svg class="${cls}" width="${size}" height="${size}" viewBox="${asset.slot%grid} ${Math.floor(asset.slot/grid)} 1 1" aria-hidden="true"><image href="${esc(asset.atlas)}" width="${grid}" height="${grid}"/></svg>`}
 function render(map,profile,items,points,width,nb){
  if(!profile||!map.clientHeight)return;
  const unique=[...new Map(items.map(item=>[item.key,item])).values()];
  const stamp=profile+'|'+width+'|'+map.clientHeight+'|'+JSON.stringify(points)+'|'+unique.map(o=>o.key+':'+o.tier).join(',');if(stamp===signature)return;
  cancel();signature=stamp;
  if(!layer){layer=document.createElement('div');layer.className='map-earned-rewards';layer.inert=true;layer.setAttribute('aria-hidden','true');document.getElementById('nodes').before(layer)}
  const previous=seen.get(profile),next=new Map(unique.map(o=>[o.key,o.tier])),fresh=[];
  layer.dataset.profile=profile;
  layer.innerHTML=unique.map((o,k)=>{
   const [px,py]=points[o.j],opposite=px<width/2?width-42:42;
   const candidates=[[opposite,py],[opposite,py+nb*.45],[opposite,py-nb*.45],[width-opposite,py+nb*.6]];
   const clearance=([x,y])=>Math.min(...points.map(([nx,ny])=>Math.hypot(x-nx,y-ny)));
   const [x,y]=candidates.sort((a,b)=>clearance(b)-clearance(a))[0],isNew=!!previous&&o.tier>(previous.get(o.key)||0);
   if(isNew)fresh.push(o.key);
   const main=o.tier>=3?(k%3===0?house:scenery.bench):scenery.tree;
   return `<span class="map-earned-reward${isNew&&!reduced()?' map-reward-new':''}" data-reward="${esc(o.key)}" data-tier="${o.tier}" style="left:${x}px;top:${y}px">${o.tier>=2?sprite(main,60,'map-reward-main'):''}${sprite(scenery.flower,o.tier===1?38:25,'map-reward-flower')}</span>`
  }).join('');
  seen.set(profile,next);
  if(!fresh.length||reduced()||document.hidden)return;
  requestAnimationFrame(()=>{
   if(!layer||reduced()||!map.clientHeight||document.querySelector('.ov:not([hidden])'))return;
   const bounds=map.getBoundingClientRect(),anchor=[...layer.children].find(e=>fresh.includes(e.dataset.reward)&&e.getBoundingClientRect().top>=bounds.top&&e.getBoundingClientRect().bottom<=bounds.bottom);if(!anchor)return;
   const visitor=visitors[unique.length%visitors.length];if(!visitor)return;const node=document.createElement('span');node.className='map-visitor';node.innerHTML=`<img src="${esc(visitor.image)}" alt="" width="32" height="32">`;anchor.append(node);timer=setTimeout(()=>{node.remove();timer=null},1800)
  })
 }
 document.addEventListener('visibilitychange',()=>{if(document.hidden)cancel()});
 new MutationObserver(()=>{if(document.querySelector('.ov:not([hidden])'))cancel()}).observe(document.body,{subtree:true,attributes:true,attributeFilter:['hidden']});
 matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',e=>{if(e.matches)cancel()});
 return{render};
}};
