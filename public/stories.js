/* Alif Ba — original mini-stories; existing levels, reading fill and flying stars. */
window.AlifStories={create(D){
 'use strict';
 const {$,data,esc,STAR,XHM,XSP,XAG,LVG,LVD,lvGet,lvCur,lvOpen,lvEnd,store,shuf,play,readFill,stop,chime,flyStar,refresh}=D;
 let state=null,serial=0,lastTheme=0,mounted=false;
 function section(id,html){const e=document.createElement('section');e.id=id;e.className='ov xg';e.hidden=true;e.innerHTML=html;document.body.appendChild(e);return e}
 const library=section('hl',`<div class="bar"><button class="rb story-games" aria-label="Retour aux jeux">←</button><button class="rb story-home" aria-label="Accueil">${XHM}</button><h2 class="hlt ar" lang="ar" dir="rtl"><span dir="ltr">Histoires et comptines</span><small>قِصَصٌ وَأَنَاشِيدُ</small></h2></div><div class="hlg story-themes"></div>`);
 const reader=section('hr',`<div class="bar"><span class="bl2"><button class="rb story-back" aria-label="Retour aux thèmes">←</button><button class="rb story-home" aria-label="Accueil">${XHM}</button><button class="rb hlp" data-h="hr" aria-label="Aide">?</button></span><h2 id="hrt" class="hlt ar" lang="ar" dir="rtl"></h2><div id="hrst" class="xst" aria-live="polite"></div></div><div class="story-play"><div class="story-meta"></div><div class="hrb"></div><div class="hra"><button class="xsp hsp" aria-label="Écouter l’histoire">${XSP}</button><button class="rb story-help" aria-pressed="false" aria-label="Afficher l’aide en français">FR</button></div><p class="story-french" hidden></p></div><div class="hch story-choice" hidden></div><div class="xe story-end" hidden><h2>Bravo !</h2><div class="stars"></div><div class="row"><button class="rb story-themes-back" aria-label="Retour aux thèmes">←</button><button class="rb again" aria-label="Rejouer">${XAG}</button></div></div>`);
 const q=s=>reader.querySelector(s),pool=data.themes.flatMap(t=>t.items.flatMap(i=>i.rows.flat().filter(w=>w.image)));
 const themeGrid=library.querySelector('.hlg');
 function drawLibrary(initial=false){themeGrid.innerHTML=data.themes.map((t,i)=>{const total=initial?0:[1,2,3].reduce((n,d)=>n+lvGet(t.id).s[d].reduce((a,b)=>a+b,0),0);return `<button class="hc" id="hst${i}" data-theme="${i}" style="--c:${LVD[i%3].c}" aria-label="${esc(t.fr)}"><span class="pic"><img src="${esc(t.image)}" alt="" width="56" height="56"></span><b class="ar" lang="ar" dir="rtl">${esc(t.ar)}</b><small>${esc(t.fr)}</small><span class="story-score">${total} / 90 ★</span></button>`}).join('')}
 function open(){stop();serial++;state=null;reader.hidden=true;drawLibrary();library.hidden=mounted;if(mounted){$('jx').hidden=false;document.dispatchEvent(new CustomEvent('alifba:games-category',{detail:{tile:'xhb'}}));$('hst'+lastTheme)?.focus({preventScroll:true})}else library.hidden=false}
 function mount(target){mounted=true;target.classList.add('story-category');target.appendChild(themeGrid);const tile=$('xhb');tile.hidden=true;library.appendChild(tile);themeGrid.addEventListener('click',e=>{const b=e.target.closest('[data-theme]');if(b){lastTheme=+b.dataset.theme;lvOpen(data.themes[lastTheme].id)}})}
 function close(){serial++;state=null;stop();library.hidden=reader.hidden=true;$('jx').hidden=true;refresh();$('nvj').focus()}
 function back(){serial++;stop();state=null;reader.hidden=true;open()}
 function start(index){lastTheme=index;serial++;stop();const theme=data.themes[index],level=lvCur(theme.id),item=theme.items[level.n-1],candidates=[];item.rows.forEach((row,r)=>row.forEach((w,c)=>{if(w.image)candidates.push({r,c})}));
  const count=Math.min(candidates.length,[2,Math.max(3,Math.ceil(candidates.length*.65)),candidates.length][level.d-1]);
  // Stable slots: repeat a level without changing the pictures or answers.
  const gaps=candidates.filter((_,i)=>Math.floor(i*count/candidates.length)!==Math.floor((i-1)*count/candidates.length)).slice(0,count).map((x,i)=>({...x,id:i,solved:false,miss:false}));
  state={index,theme,item,...level,gaps,first:0,solved:0,busy:false,active:null,voice:0};
  drawLibrary();library.hidden=true;$('jx').hidden=true;reader.hidden=false;q('.story-play').hidden=false;q('.story-end').hidden=true;q('.hch').hidden=true;
  $('hrt').textContent=item.ar;$('hrst').innerHTML=STAR+'0';q('.story-meta').textContent=`${item.kind==='comptine'?'Comptine':'Mini-histoire'} · ${LVD[level.d-1].t} · ${level.n}/10`;
  q('.story-french').textContent=item.help;q('.story-french').hidden=level.d!==1;q('.story-help').setAttribute('aria-pressed',String(level.d===1));
  q('.hrb').innerHTML=item.rows.map((row,r)=>{let at=0;const words=row.map((w,c)=>{const start=at;at+=w.text.length;const gap=gaps.find(x=>x.r===r&&x.c===c);if(gap)return `<button class="story-rebus" data-gap="${gap.id}" aria-label="Trouver le mot de l’image ${gap.id+1}"><img src="${esc(w.image)}" alt="" width="48" height="48"></button>`;
    let offset=start;return w.text.split(/(\s+)/).map(part=>{const pos=offset;offset+=part.length;return /^\s+$/.test(part)?part:`<span class="hw story-text" data-read-at="${pos}" data-word="${esc(part)}">${esc(part)}</span>`}).join('')}).join('');
   return `<div class="hrw" data-row="${r}"><button class="hem" data-listen="${r}" aria-label="Écouter la phrase ${r+1}">${XSP}</button><p class="hs ar story-line" data-preserve-reading="true" lang="ar" dir="rtl">${words}</p></div>`}).join('');
  q('.story-back').focus({preventScroll:true})
 }
 function valid(s){return state===s&&!reader.hidden&&D.pid()===s.owner}
 function readRow(r,done=()=>{}){if(!state)return;const s=state;s.owner=D.pid();s.voice++;const token=s.voice;
  const row=q(`.hrw[data-row="${r}"]`);if(!row)return done();reader.querySelectorAll('.hrw').forEach(e=>e.classList.toggle('now',e===row));
  readFill(row.querySelector('.story-line'),s.item.rows[r].map(w=>w.text).join(''),()=>{if(valid(s)&&s.voice===token){row.classList.remove('now');done()}})
 }
 function listen(){if(!state||state.busy)return;const s=state;s.owner=D.pid();const step=r=>{if(!valid(s))return;if(r<s.item.rows.length)readRow(r,()=>setTimeout(()=>step(r+1),220))};step(0)}
 function choices(id){const s=state;if(!s||s.busy)return;const gap=s.gaps[id];if(!gap||gap.solved)return;stop();s.voice++;s.active=id;const word=s.item.rows[gap.r][gap.c],seen=new Set([word.text.replace(/[ً-ْٰ]/g,'')]);
  const others=shuf(pool).filter(w=>{const key=w.text.replace(/[ً-ْٰ]/g,'');if(w.image===word.image||seen.has(key))return false;seen.add(key);return true}).slice(0,s.d);
  s.options=shuf([{...word,correct:true},...others]);
  q('.hch').innerHTML=`<button class="rb hcx" aria-label="Retour à l’histoire">✕</button><h3>Retrouve le mot</h3><img class="story-target" src="${esc(word.image)}" alt="" width="100" height="100"><button class="xsp story-hint" aria-label="Écouter le mot">${XSP}</button><div class="hco">${s.options.map((w,i)=>`<button class="xb hq" data-option="${i}" style="--c:${LVD[i%3].c}"><b class="ar" lang="ar" dir="rtl">${esc(w.text)}</b></button>`).join('')}</div>`;
  q('.hch').hidden=false;q('.hcx').focus()
 }
 function answer(index,button){const s=state;if(!s||s.busy||button.disabled)return;const gap=s.gaps[s.active],choice=s.options[index];
  if(!choice.correct){gap.miss=true;button.disabled=true;button.classList.add('no');play(null,choice.text);return}
  s.busy=true;s.owner=D.pid();gap.solved=true;s.solved++;if(!gap.miss)s.first++;
  q('.hch').hidden=true;const source=q(`[data-gap="${gap.id}"]`),word=s.item.rows[gap.r][gap.c];
  chime();flyStar(source,'hrst');const span=document.createElement('span');span.className='hw story-text story-solved';span.dataset.word=word.text;span.dataset.readAt=s.item.rows[gap.r].slice(0,gap.c).reduce((n,t)=>n+t.text.length,0);span.textContent=word.text;source.replaceWith(span);
  $('hrst').innerHTML=STAR+s.solved;
  readFill(span,word.text,()=>{if(!valid(s))return;s.busy=false;if(s.solved===s.gaps.length)finish();else span.focus?.()})
 }
 function finish(){const s=state;if(!s)return;stop();s.voice++;q('.story-play').hidden=true;q('.story-end').hidden=false;
  const o=lvGet(s.theme.id);o.d=s.d;o.n=s.n;store.set(D.lvKey(s.theme.id),o);
  lvEnd(s.theme.id,Math.round(D.rounds()*s.first/s.gaps.length),q('.story-end'));chime();refresh();
  q('.story-end .again').focus()
 }
 library.onclick=e=>{if(e.target.closest('.story-games')){close();$('jx').hidden=false;document.dispatchEvent(new CustomEvent('alifba:games-category',{detail:{tile:'xhb'}}));$('xhb').focus({preventScroll:true});return}if(e.target.closest('.story-home'))return close();const b=e.target.closest('[data-theme]');if(b)lvOpen(data.themes[+b.dataset.theme].id)};
 reader.onclick=e=>{
  if(e.target.closest('.story-home'))return close();if(e.target.closest('.story-back,.story-themes-back'))return back();
  if(e.target.closest('.again'))return state&&start(state.index);
  if(e.target.closest('.hcx')){q('.hch').hidden=true;stop();return}
  if(e.target.closest('.story-help')){q('.story-french').hidden=!q('.story-french').hidden;q('.story-help').setAttribute('aria-pressed',String(!q('.story-french').hidden));return}
  const b=e.target.closest('[data-gap]');if(b)return choices(+b.dataset.gap);
  const option=e.target.closest('[data-option]');if(option)return answer(+option.dataset.option,option);
  if(e.target.closest('.story-hint')){const s=state,gap=s.gaps[s.active];play(null,s.item.rows[gap.r][gap.c].text);return}
  const line=e.target.closest('[data-listen]');if(line)return readRow(+line.dataset.listen);
  const word=e.target.closest('.story-text');if(word&&!state?.busy)return readFill(word,word.dataset.word)
 };
 q('.hsp').onclick=listen;
 document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(!reader.hidden){e.preventDefault();e.stopImmediatePropagation();if(!q('.hch').hidden){q('.hch').hidden=true;stop()}else back()}else if(!library.hidden){e.preventDefault();e.stopImmediatePropagation();close()}},true);
 for(const [i,t] of data.themes.entries())LVG[t.id]={t:t.fr,ic:'hst'+i,screen:'hr',go:()=>start(i)};
 drawLibrary(true);$('xhb').onclick=open;
 return{library,reader,open,close,back,listen,start,drawLibrary,mount,get state(){return state},themeIds:data.themes.map(t=>t.id)}
}};
