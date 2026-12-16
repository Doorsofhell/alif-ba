#!/usr/bin/env python3
"""Passe « semi-réaliste » sur public/img/*.svg : volumes (dégradés), ombre portée,
contours affinés, fond doux. Idempotent (marqueur data-ab). Aucune image bitmap, aucun filtre."""
import re,sys,glob,os
def h2r(h):
    h=h.lstrip('#'); h=h*2 if False else h
    if len(h)==3:h=''.join(c*2 for c in h)
    return [int(h[i:i+2],16) for i in (0,2,4)]
def mix(c,t,a):return '#%02x%02x%02x'%tuple(round(c[i]+(t[i]-c[i])*a) for i in range(3))
SKIP={'#fff','#ffffff','#2a1f3d'}
def conv(s,pre):
    if 'data-ab' in s:return s
    defs={}
    def gid(hexc):
        k=hexc.lower()
        if len(k)==4:k='#'+''.join(c*2 for c in k[1:])
        n=pre+k[1:]
        if n not in defs:
            c=h2r(k)
            defs[n]=(f'<linearGradient id="{n}" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="{mix(c,(255,255,255),.28)}"/>'
              f'<stop offset=".55" stop-color="{k}"/><stop offset="1" stop-color="{mix(c,(42,31,61),.22)}"/></linearGradient>')
        return n
    # fond : premier cercle r=62
    m=re.search(r'<circle cx="64" cy="64" r="62" fill="(#[0-9a-fA-F]{3,6})"/>',s)
    bg=''
    if m:
        c=h2r(m.group(1)) if len(m.group(1))==7 else h2r(m.group(1))
        defs[pre+'bg']=(f'<radialGradient id="{pre}bg" cx=".4" cy=".3" r=".85"><stop offset="0" stop-color="{mix(c,(255,255,255),.55)}"/>'
                        f'<stop offset="1" stop-color="{m.group(1)}"/></radialGradient>')
        s=s.replace(m.group(0),f'<circle cx="64" cy="64" r="62" fill="url(#{pre}bg)"/><ellipse cx="64" cy="113" rx="34" ry="5.5" fill="#2a1f3d" opacity=".13"/>',1)
        body=s.split(m.group(0),1)  # noop safeguard
    def fill(mm):
        c=mm.group(1)
        if c.lower() in SKIP or len(c) not in(4,7):return mm.group(0)
        return f'fill="url(#{gid(c)})"'
    head,sep,rest=s.partition('/>')  # head = <svg..><circle ...
    # applique aux éléments après le fond uniquement (le fond est déjà converti)
    idx=s.find('<ellipse cx="64" cy="113"')
    idx=s.find('/>',idx)+2 if idx>=0 else s.find('>')+1
    pre_s,post=s[:idx],s[idx:]
    # n'applique pas aux éléments ayant opacity (ombres, joues) ni aux petits cercles (yeux/points)
    def el(mm):
        t=mm.group(0)
        if 'opacity' in t:return t
        r=re.search(r'\br="([\d.]+)"',t)
        if r and float(r.group(1))<5:return t
        return re.sub(r'fill="(#[0-9a-fA-F]{3,6})"',fill,t)
    post=re.sub(r'<(?:path|ellipse|circle|rect|polygon)\b[^>]*>',el,post)
    post=re.sub(r'stroke-width="([\d.]+)"',lambda m:'stroke-width="%g"'%round(float(m.group(1))*.78,2),post)
    post=post.replace('#2a1f3d','#3a2a55')
    out=pre_s+post
    d=''.join(defs.values())
    out=out.replace('<svg ','<svg data-ab="2" ',1)
    out=re.sub(r'(<svg[^>]*>)',lambda m:m.group(1)+'<defs>'+d+'</defs>',out,1)
    return out
if __name__=='__main__':
    for f in sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else 'public/img/*.svg')):
        s=open(f).read()
        n=conv(s,'i'+os.path.basename(f)[:-4].replace('_','x')+'-')
        if n!=s:open(f,'w').write(n)
