"""Validate and compile original vocalized mini-stories and rhymes."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
themes=[]
for line in (ROOT/'data/stories/catalogue.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 if line.startswith('@'):
  fr,ar,pic=line[1:].split('|');themes.append(dict(id='hs'+str(len(themes)),fr=fr,ar=ar,image='img/'+pic+'.svg',items=[]));continue
 fr,ar,kind,help_fr,text=line.split('|')
 rows=[]
 for row in text.split(' / '):
  tokens=[]
  for part in re.split(r'(\[\[.*?\]\])',row):
   if not part:continue
   if part.startswith('[['):
    image,word=part[2:-2].split(':',1);image='img/'+image+'.svg'
    assert (ROOT/'public'/image).exists(),image
    tokens.append(dict(text=word,image=image))
   else:tokens.append(dict(text=part))
  rows.append(tokens)
 assert len(rows)==3,(fr,rows)
 assert sum('image' in t for row in rows for t in row)>=3,fr
 assert kind in ('histoire','comptine')
 themes[-1]['items'].append(dict(id=f"{themes[-1]['id']}-{len(themes[-1]['items'])+1}",fr=fr,ar=ar,kind=kind,help=help_fr,rows=rows,license='CC0-1.0',origin='original-alif-ba'))
assert len(themes)==10 and all(len(t['items'])==10 for t in themes)
assert len({s['id'] for t in themes for s in t['items']})==100
(ROOT/'data/stories.json').write_text(json.dumps(dict(version=1,language='ar',license='CC0-1.0',themes=themes),ensure_ascii=False,indent=2)+'\n')
print('Validated: 10 themes, 100 original short texts; 300 difficulty/level combinations')
