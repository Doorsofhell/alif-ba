/* Exact calendar diagrams reuse the same day/month choices and game shell. */
window.AlifCalendar={
 months:[['يَنَايِر','janvier'],['فِبْرَايِر','février'],['مَارِس','mars'],['أَبْرِيل','avril'],['مَايُو','mai'],['يُونْيُو','juin'],['يُولْيُو','juillet'],['أَغُسْطُس','août'],['سِبْتَمْبَر','septembre'],['أُكْتُوبَر','octobre'],['نُوفَمْبَر','novembre'],['دِيسَمْبَر','décembre']],
 addTile($){const source=$('xjb'),tile=source.cloneNode(true);tile.id='xmb';tile.setAttribute('aria-label','Les mois de l’année');tile.lastElementChild.textContent='Les mois';source.after(tile)},
 build(d,n,shuf,rounds){const count=Math.min(12,n+2),pool=Array.from({length:count},(_,i)=>i),out=[];
 for(let i=0;i<rounds;i++){const k=i<count?shuf(pool)[0]:pool[i%count],dr=d===2?(n<3?1:(i%2?1:-1)):0,ans=d===2?(k+dr+12)%12:k;
  const choices=shuf([ans,...shuf(Array.from({length:12},(_,i)=>i).filter(x=>x!==ans)).slice(0,n<4?2:3)]);
  out.push({k,dr,ans,c:choices,s0:d===3?(ans+11)%12:0,h:d===3?1:0})}return out},
 week(r,days,d,n){const now=new Date(),year=now.getFullYear(),month=now.getMonth(),first=(new Date(year,month,1).getDay()+6)%7,total=new Date(year,month+1,0).getDate(),allowed=new Set(r.c),order=[1,2,3,4,5,6,0];
 const header=order.map((k,i)=>`<button class="cal-day" data-k="${k}" ${allowed.has(k)?'':'disabled'} style="--c:${['#ff6b5b','#2f8cff','#20b486'][i%3]}"><b class="ar" lang="ar" dir="rtl">${days[k][0]}</b>${d===1&&n<=5?`<small>${days[k][1]}</small>`:''}</button>`).join('');
 const cells=Array.from({length:Math.ceil((first+total)/7)*7},(_,i)=>{const day=i-first+1,k=order[i%7];return day<1||day>total?'<span class="cal-empty"></span>':`<button class="cal-date${day===now.getDate()?' cal-today':''}" data-k="${k}" aria-label="${days[k][1]} ${day}" ${allowed.has(k)?'':'disabled'}>${day}</button>`}).join('');
 return `<div class="cal-board"><div class="cal-title"><b class="ar" lang="ar">${this.months[month][0]}</b><span>${year}</span></div><div class="cal-week">${header}${cells}</div></div>`},
 year(r,d,n){const year=new Date().getFullYear(),allowed=new Set(r.c);return `<div class="cal-board cal-year"><div class="cal-title">${year}</div><div class="cal-months">${this.months.map((m,k)=>{const offset=(new Date(year,k,1).getDay()+6)%7,total=new Date(year,k+1,0).getDate();return `<button class="cal-month" data-k="${k}" ${allowed.has(k)?'':'disabled'}><b class="ar" lang="ar" dir="rtl">${m[0]}</b>${d===1&&n<=5?`<small>${m[1]}</small>`:''}<span class="cal-mini" aria-hidden="true">${'<i></i>'.repeat(offset)}${Array.from({length:total},(_,i)=>`<i>${i+1}</i>`).join('')}</span></button>`}).join('')}</div></div>`}
};
