/* Semantic needs: shares the city's renderer, movement, scenery, audio and scoring. */
window.AlifNeeds={create({data,places,shuffle}){
 const byId=new Map(data.items.map(q=>[q.id,q])),recent=new Set();let lastPlace=null;
 const artKey=p=>p.atlas+':'+p.slot,groups=new Map();for(const q of data.items)for(const id of q.answers){const list=groups.get(id)||new Set();list.add(q.group);groups.set(id,list)}
 function rounds(d,n){const introduced=data.levels.slice(0,n).flatMap(l=>l.ids),current=data.levels[n-1].ids;let ids=shuffle([...current,...current,...current]).slice(0,6);const review=shuffle([...new Set(introduced)]);while(ids.length<9)ids.push(review[(ids.length-6)%review.length]);ids=shuffle(ids);for(let i=1;i<ids.length;i++)if(ids[i]===ids[i-1]){const j=ids.findIndex((id,k)=>k>i&&id!==ids[i-1]);if(j>=0)[ids[i],ids[j]]=[ids[j],ids[i]]}return ids.map(id=>{const q=byId.get(id);return{...q,ar:q.texts[d-1],audio:q.audios[d-1]}})}
 function mission(q,d){const candidates=places.filter(p=>q.answers.includes(p.id)),fresh=candidates.filter(p=>p.id!==lastPlace),target=shuffle(fresh.length?fresh:candidates)[0];lastPlace=target.id;const used=new Set([artKey(target)]),blocked=new Set([...q.answers,...q.avoid]),rest=shuffle(places.filter(p=>!blocked.has(p.id))).sort((a,b)=>Number(recent.has(artKey(a)))-Number(recent.has(artKey(b))));
  const close=rest.filter(p=>groups.get(p.id)?.has(q.group)),different=rest.filter(p=>!groups.get(p.id)?.has(q.group)),pool=d===1?[...different,...close]:[...close,...different],choices=[target];for(const p of pool){if(choices.length===3)break;if(used.has(artKey(p)))continue;used.add(artKey(p));choices.push(p)}if(choices.length!==3)throw Error('Insufficient places for '+q.id);recent.clear();choices.forEach(p=>recent.add(artKey(p)));return{places:shuffle(choices),variant:Math.random()*8|0}
 }
 return{rounds,mission,items:data.items};
}};
