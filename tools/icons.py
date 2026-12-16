"""Famille d'icônes « volume doux » : pictos des tuiles de jeux (viewBox 48) et sprite de dégradés partagés.
Appliqué une fois au source : python3 tools/icons.py  (idempotent : remplace le contenu des .pic des tuiles listées)
"""
import re, pathlib

G = {  # dégradés partagés (sprite injecté après <body>)
    "coral": ("#ff9a86", "#e5483a"), "sky": ("#8cc0ff", "#2f6fe0"), "grape": ("#c3a0f5", "#7b4a8c"),
    "leaf": ("#6fe6cb", "#12a98c"), "sun": ("#ffe58f", "#f4a31f"), "rose": ("#ff9ac6", "#e03a85"),
    "cream": ("#fffdf6", "#ecd9b8"), "brown": ("#d19a62", "#8a5420"), "ink": ("#6a4678", "#351b3e"),
    "water": ("#a8dcff", "#3f9be6"),
}
def sprite():
    d = "".join(f'<linearGradient id="ig-{k}" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>' for k, (a, b) in G.items())
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>{d}</defs></svg>'

u = lambda k: f'url(#ig-{k})'
HL = 'fill="#fff" opacity=".55"'

I = {
"lets": f'<rect x="6" y="6" width="36" height="36" rx="11" fill="{u("cream")}"/><path d="M14 22c0 8 5 12 10 12s10-4 10-12" fill="none" stroke="{u("grape")}" stroke-width="5.5" stroke-linecap="round"/><circle cx="24" cy="39" r="0"/><circle cx="24" cy="40" r="2.8" fill="{u("coral")}"/><ellipse cx="14" cy="11" rx="6" ry="2.4" {HL}/>',
"play": f'<path d="M7 19h8l10-8v26l-10-8H7z" fill="{u("sky")}"/><path d="M30 17a9 9 0 010 14M35 12a16 16 0 010 24" fill="none" stroke="{u("sun")}" stroke-width="4.2" stroke-linecap="round"/><path d="M9 21h5l7-5.5v4z" {HL}/>',
"play2": f'<path d="M24 41c-1 2 2 3 0 6" fill="none" stroke="#8a6b9a" stroke-width="1.8" stroke-linecap="round"/><ellipse cx="24" cy="19" rx="13" ry="15.5" fill="{u("rose")}"/><path d="M24 34l-3.6 5h7.2z" fill="#d12f78"/><ellipse cx="18.5" cy="12" rx="3.2" ry="5.5" transform="rotate(20 18.5 12)" {HL}/>',
"play3": f'<rect x="5" y="26" width="17" height="17" rx="5" fill="{u("sky")}"/><rect x="25" y="26" width="17" height="17" rx="5" fill="{u("sun")}"/><rect x="14" y="6" width="17" height="17" rx="5" fill="{u("coral")}"/><rect x="34" y="7" width="8" height="8" rx="3" fill="none" stroke="#b9a5c8" stroke-width="2.4" stroke-dasharray="3 3"/><path d="M8 29h9M28 29h9M17 9h9" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".6"/>',
"play4": f'<path d="M11 18h22l-2 20a3 3 0 01-3 3H16a3 3 0 01-3-3z" fill="{u("water")}"/><path d="M33 22l11-8 2 3-9 9z" fill="{u("sky")}"/><path d="M11 20C4 20 4 31 11 31" fill="none" stroke="{u("sky")}" stroke-width="3.4" stroke-linecap="round"/><path d="M15 21h5l-.8 14H16.4z" {HL}/><circle cx="41" cy="25" r="2" fill="{u("water")}"/><circle cx="44" cy="31" r="1.6" fill="{u("water")}"/>',
"play5": f'<path d="M10 40L31 19" stroke="{u("brown")}" stroke-width="5.5" stroke-linecap="round"/><path d="M33 5l3.2 6.4 7 1-5 5 1.2 7L33 21l-6.4 3.4 1.2-7-5-5 7-1z" fill="{u("sun")}"/><circle cx="13" cy="14" r="2.6" fill="{u("grape")}"/><circle cx="40" cy="36" r="2.2" fill="{u("rose")}"/><path d="M33 8l1.6 3.2" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".7"/>',
"mais": f'<path d="M7 23L24 7l17 16z" fill="{u("coral")}"/><rect x="11" y="23" width="26" height="18" rx="3" fill="{u("cream")}"/><rect x="20" y="29" width="8" height="12" rx="4" fill="{u("sun")}"/><circle cx="25.8" cy="35.5" r="1" fill="#8a5420"/><path d="M14 20L24 11" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".5"/>',
"play6": f'<circle cx="17" cy="9" r="5.5" fill="{u("leaf")}"/><circle cx="33" cy="17" r="4.5" fill="{u("sun")}"/><path d="M17 17v4M33 24v3" stroke="#b9a5c8" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="1 4"/><path d="M8 28h32l-4 13a3 3 0 01-3 2H15a3 3 0 01-3-2z" fill="{u("brown")}"/><rect x="6" y="26" width="36" height="5" rx="2.5" fill="{u("sun")}"/><path d="M15 33l1.4 8M24 33v9M33 33l-1.4 8" stroke="#fff" stroke-width="1.6" opacity=".35"/>',
"memo": f'<rect x="4" y="12" width="22" height="30" rx="6" transform="rotate(-10 15 27)" fill="{u("grape")}"/><rect x="22" y="8" width="22" height="30" rx="6" transform="rotate(8 33 23)" fill="{u("cream")}"/><path d="M33 16l2.2 4.4 4.8.7-3.5 3.4.8 4.8L33 27l-4.3 2.3.8-4.8-3.5-3.4 4.8-.7z" fill="{u("sun")}"/><circle cx="14" cy="28" r="4" fill="#fff" opacity=".6"/>',
"kpt": f'<circle cx="19" cy="21" r="12" fill="#fffdf6" stroke="{u("ink")}" stroke-width="4.5"/><circle cx="15" cy="19" r="2.6" fill="{u("coral")}"/><circle cx="22" cy="23" r="2.6" fill="{u("sky")}"/><circle cx="21" cy="16" r="2.2" fill="{u("sun")}"/><path d="M28 30l12 12" stroke="{u("brown")}" stroke-width="6" stroke-linecap="round"/><path d="M12 13a9 9 0 013-3" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".8" fill="none"/>',
"trace": f'<path d="M7 38C14 18 22 40 28 24" fill="none" stroke="#b9a5c8" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="1 6"/><path d="M30 24l10-14 5 4-11 14z" fill="{u("sun")}"/><path d="M30 24l4 3-6 3z" fill="{u("brown")}"/><path d="M40 10l5 4-2 3-5-4z" fill="{u("rose")}"/><circle cx="8" cy="38" r="3.4" fill="{u("leaf")}"/>',
"vrai": f'<circle cx="17" cy="17" r="12.5" fill="{u("leaf")}"/><path d="M11 17.5l4.2 4.2L23 12.5" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="32" r="12.5" fill="{u("coral")}"/><path d="M27 27l10 10M37 27L27 37" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
"slt": f'<rect x="5" y="26" width="7" height="14" rx="3.5" fill="{u("grape")}"/><rect x="15" y="16" width="7" height="24" rx="3.5" fill="{u("sky")}"/><rect x="25" y="8" width="7" height="32" rx="3.5" fill="{u("leaf")}"/><rect x="35" y="20" width="7" height="20" rx="3.5" fill="{u("sun")}"/><path d="M7 29v6M17 19v8M27 11v8M37 23v5" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".55"/>',
"xpe": f'<path d="M38 3v13" stroke="#8a6b9a" stroke-width="2.2" stroke-linecap="round" fill="none"/><path d="M38 14c0 4 4 4 4 8" fill="none" stroke="#8a6b9a" stroke-width="2.2" stroke-linecap="round"/><path d="M4 22l10 8-10 8z" fill="{u("coral")}"/><ellipse cx="25" cy="30" rx="16" ry="10.5" fill="{u("sky")}"/><path d="M20 21c3-5 8-6 11-4" fill="{u("water")}" stroke="none"/><circle cx="33" cy="28" r="2.6" fill="#fff"/><circle cx="33.6" cy="28.2" r="1.4" fill="#351b3e"/><path d="M19 28c0 4 1 6 3 8M25 27c0 4 1 7 3 9" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".45" fill="none"/>',
"xtr": f'<rect x="5" y="18" width="26" height="17" rx="5" fill="{u("leaf")}"/><rect x="29" y="12" width="14" height="23" rx="5" fill="{u("coral")}"/><rect x="33" y="16" width="7" height="7" rx="2" fill="{u("cream")}"/><rect x="9" y="9" width="8" height="10" rx="2" fill="{u("ink")}"/><circle cx="14" cy="38" r="5" fill="{u("sun")}" stroke="#8a5420" stroke-width="1.6"/><circle cx="34" cy="38" r="5" fill="{u("sun")}" stroke="#8a5420" stroke-width="1.6"/><path d="M9 23h18" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".5"/>',
"xch": f'<path d="M19 33V9l20-4v24" fill="none" stroke="{u("grape")}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="13" cy="34" rx="7" ry="5.6" fill="{u("rose")}"/><ellipse cx="33" cy="30" rx="7" ry="5.6" fill="{u("rose")}"/><path d="M19 13l20-4" stroke="{u("grape")}" stroke-width="4.4" stroke-linecap="round"/><path d="M9 32a5 3 0 015-2" stroke="#fff" stroke-width="1.8" stroke-linecap="round" opacity=".6" fill="none"/>',
"xmy": f'<rect x="6" y="6" width="36" height="36" rx="11" fill="{u("sun")}"/><path d="M17 19a7 7 0 1112 3c-2.6 1.8-5 2.8-5 6" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="24" cy="36" r="3.2" fill="#fff"/><path d="M11 11h12" stroke="#fff" stroke-width="2.6" stroke-linecap="round" opacity=".6"/>',
"xcm": f'<rect x="9" y="30" width="5" height="13" rx="2.5" fill="{u("brown")}"/><rect x="17" y="30" width="5" height="13" rx="2.5" fill="{u("brown")}"/><rect x="28" y="30" width="5" height="13" rx="2.5" fill="{u("brown")}"/><rect x="36" y="30" width="5" height="13" rx="2.5" fill="{u("brown")}"/><ellipse cx="24" cy="29" rx="17" ry="8.5" fill="{u("sun")}"/><ellipse cx="17" cy="20" rx="6" ry="7.5" fill="{u("sun")}"/><ellipse cx="29" cy="20" rx="6" ry="7.5" fill="{u("sun")}"/><path d="M37 28c4-4 3-10 5-15" fill="none" stroke="{u("sun")}" stroke-width="6.5" stroke-linecap="round"/><ellipse cx="43" cy="10" rx="5" ry="4" fill="{u("sun")}"/><circle cx="44" cy="9" r="1.2" fill="#351b3e"/><path d="M7 27c-3 2-3 6-1 9" fill="none" stroke="{u("brown")}" stroke-width="2.4" stroke-linecap="round"/><path d="M12 24c4-3 8-3 11 0" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".5" fill="none"/>',
"xlb": f'<rect x="5" y="5" width="38" height="38" rx="10" fill="{u("grape")}"/><path d="M12 36V12h24v24H20V20h8v8" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" opacity=".92"/><circle cx="24" cy="24" r="2.8" fill="{u("sun")}"/>',
"xnb": f'<rect x="4" y="9" width="40" height="30" rx="10" fill="{u("sky")}"/><text x="24" y="33" text-anchor="middle" font-family="Baloo Bhaijaan 2,sans-serif" font-weight="800" font-size="17" fill="#fff">123</text><path d="M10 14h14" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".5"/>',
"xbd": f'<path d="M8 23L11 7l11 8h4l11-8 3 16c0 12-8 20-16 20S8 35 8 23z" fill="{u("coral")}"/><path d="M13 12l4 4M35 12l-4 4" stroke="#ffd9c4" stroke-width="3" stroke-linecap="round"/><path d="M13 30c4 3 8 3 11 3s7 0 11-3l-11 11z" fill="#fff6e8"/><circle cx="18" cy="24" r="2.2" fill="#351b3e"/><circle cx="30" cy="24" r="2.2" fill="#351b3e"/><ellipse cx="24" cy="32" rx="2.4" ry="1.8" fill="#351b3e"/><path d="M43 18a6 6 0 010 8M46 15a10 10 0 010 14" fill="none" stroke="{u("sun")}" stroke-width="2.6" stroke-linecap="round"/>',
"xkb": f'<path d="M24 5C12 5 4 13 4 23c0 9 7 16 15 16 4 0 4-3 2-5-3-4 0-7 4-7h7c6 0 12-3 12-9C44 11 35 5 24 5z" fill="{u("cream")}"/><circle cx="14" cy="21" r="4" fill="{u("coral")}"/><circle cx="22" cy="13" r="4" fill="{u("sun")}"/><circle cx="32" cy="14" r="4" fill="{u("leaf")}"/><circle cx="38" cy="23" r="3.4" fill="{u("sky")}"/><path d="M10 14c3-4 7-6 11-6" stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".8" fill="none"/>',
"xjb": f'<rect x="5" y="9" width="38" height="34" rx="9" fill="{u("cream")}"/><path d="M5 18a9 9 0 019-9h22a9 9 0 019 9v2H5z" fill="{u("coral")}"/><path d="M15 4v9M33 4v9" stroke="{u("ink")}" stroke-width="4" stroke-linecap="round"/><g fill="{u("sky")}"><circle cx="15" cy="28" r="2.8"/><circle cx="24" cy="28" r="2.8"/><circle cx="33" cy="28" r="2.8"/><circle cx="15" cy="36" r="2.8"/></g><circle cx="24" cy="36" r="3.4" fill="{u("sun")}"/>',
"xfb": f'<circle cx="15" cy="13" r="7" fill="{u("coral")}"/><path d="M3 38c0-9 5-14 12-14s12 5 12 14z" fill="{u("coral")}"/><circle cx="33" cy="15" r="6" fill="{u("sky")}"/><path d="M22 38c0-8 5-12 11-12s11 4 11 12z" fill="{u("sky")}"/><circle cx="24" cy="30" r="4.6" fill="{u("sun")}"/><path d="M16 38c0-4 3-6 8-6s8 2 8 6z" fill="{u("sun")}"/>',
"loto": f'<rect x="5" y="5" width="38" height="38" rx="9" fill="{u("cream")}"/><path d="M5 24h38M24 5v38" stroke="#d9c3a3" stroke-width="2.4"/><circle cx="14" cy="14" r="5" fill="{u("coral")}"/><circle cx="34" cy="14" r="5" fill="{u("sky")}"/><circle cx="14" cy="34" r="5" fill="{u("leaf")}"/><circle cx="34" cy="34" r="5" fill="{u("sun")}"/>',
}


# --- icônes d'interface (viewBox 24) : remplacements exacts, idempotents ---
HOME_OLD = '<svg viewBox="0 0 24 24"><path d="M5 11l7-7 7 7v9H5z" fill="#ffc23a" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><rect x="10" y="14" width="4" height="6" fill="currentColor"/></svg>'
HOME_NEW = f'<svg viewBox="0 0 24 24"><path d="M6 11h12v8a1.5 1.5 0 01-1.5 1.5h-9A1.5 1.5 0 016 19z" fill="{u("sun")}"/><path d="M2.5 12L12 3.5 21.5 12z" fill="{u("coral")}" stroke="{u("coral")}" stroke-width="1.6" stroke-linejoin="round"/><rect x="10" y="14.5" width="4" height="6" rx="1.6" fill="{u("ink")}"/><path d="M6 11l5-4.4" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".55"/></svg>'
SPK_OLD = '<svg viewBox="0 0 24 24"><path d="M4 9h4l5-4v14l-5-4H4z" fill="#2a1f3d"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" fill="none" stroke="#2a1f3d" stroke-width="2" stroke-linecap="round"/></svg>'
SPK_NEW = f'<svg viewBox="0 0 24 24"><path d="M4 9.5h3.6L13 5v14l-5.4-4.5H4z" fill="{u("ink")}" stroke="{u("ink")}" stroke-width="1.6" stroke-linejoin="round"/><path d="M16.5 8.8a4.6 4.6 0 010 6.4M19 6.2a8.4 8.4 0 010 11.6" fill="none" stroke="#351b3e" stroke-width="2.2" stroke-linecap="round"/></svg>'
STAR_OLD = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5L2.5 9.3l6.6-.8z" fill="#ffd84a" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>'
STAR_NEW = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5L2.5 9.3l6.6-.8z" fill="{u("sun")}" stroke="#fffaf0" stroke-width="1.6" stroke-linejoin="round"/><circle cx="9.4" cy="8.6" r="1.4" fill="#fff" opacity=".75"/></svg>'
NAV = {
'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19c5 0 3-6 8-6s3-7 8-7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-dasharray="1 4" stroke-linecap="round"/><circle cx="4" cy="19" r="2.6" fill="currentColor"/><path d="M18 3v6l4-2z" fill="#ff6b5b"/></svg>':
 f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1.5 20L9 6.5l4.5 7.5 3-4 6 10z" fill="{u("leaf")}"/><path d="M9 6.5l3 5.2-2.2 1.6-1.6-1.5L6.6 12z" fill="#fffdf6"/><circle cx="18.5" cy="5.5" r="2.6" fill="{u("sun")}"/></svg>',
'<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="8" height="8" rx="2.5" fill="#2f8cff"/><rect x="13" y="3" width="8" height="8" rx="2.5" fill="#20b486"/><rect x="3" y="13" width="8" height="8" rx="2.5" fill="#8a5cf6"/><rect x="13" y="13" width="8" height="8" rx="2.5" fill="#ffc23a"/></svg>':
 f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7.5h10a5 5 0 015 5v1.5a3.2 3.2 0 01-5.5 2.2L14.8 14H9.2l-1.7 2.2A3.2 3.2 0 012 14v-1.5a5 5 0 015-5z" fill="{u("grape")}"/><path d="M7.5 10v4M5.5 12h4" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="16" cy="10.6" r="1.4" fill="{u("sun")}"/><circle cx="18.4" cy="12.8" r="1.4" fill="{u("coral")}"/></svg>',
'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9h14l-1.5 11h-11z" fill="#ffc23a"/><path d="M4 6h16v3H4z" fill="#ff6b5b"/><path d="M12 6c-2-4-6-3-5 0M12 6c2-4 6-3 5 0" fill="none" stroke="#ff6b5b" stroke-width="2"/><path d="M12 6v14" stroke="#fff" stroke-width="2"/></svg>':
 f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 8 0 0118 0z" fill="{u("brown")}"/><rect x="3" y="12" width="18" height="8.5" rx="2" fill="{u("brown")}"/><rect x="3" y="11" width="18" height="3" fill="{u("sun")}"/><rect x="10" y="11" width="4" height="6" rx="1.6" fill="{u("sun")}"/><circle cx="12" cy="14" r="1" fill="#8a5420"/><path d="M6 8c2-2 5-3 8-2.6" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".5" fill="none"/></svg>',
'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="7" r="3.2" fill="currentColor"/><circle cx="16.5" cy="9" r="2.6" fill="currentColor"/><path d="M2 20c0-4 3-6.5 6-6.5s6 2.5 6 6.5zM13 20c0-3 1.5-5 3.5-5s4.5 2 4.5 5z" fill="currentColor"/></svg>':
 f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7.5 11V8a4.5 4.5 0 019 0v3" fill="none" stroke="{u("ink")}" stroke-width="2.6" stroke-linecap="round"/><rect x="4.5" y="10.5" width="15" height="10.5" rx="3.2" fill="{u("sun")}"/><circle cx="12" cy="15" r="1.7" fill="#351b3e"/><path d="M12 15.6v2.6" stroke="#351b3e" stroke-width="1.8" stroke-linecap="round"/><path d="M7 13.2h4" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".6"/></svg>',
}
def apply_ui(s):
    n = 0
    for a, b in [(HOME_OLD, HOME_NEW), (SPK_OLD, SPK_NEW), (STAR_OLD, STAR_NEW)] + list(NAV.items()):
        n += s.count(a); s = s.replace(a, b)
    return s, n

if __name__ == "__main__":
    p = pathlib.Path(__file__).resolve().parent.parent / "src/index.html"
    s = p.read_text(encoding="utf-8")
    n = 0
    for k, inner in I.items():
        pat = re.compile(r'(<button class="tile[^"]*" id="%s"[^>]*>.*?<span class="pic">)<svg viewBox="0 0 48 48"[^>]*>.*?</svg>(</span>)' % k, re.S)
        s, c = pat.subn(lambda m: m.group(1) + f'<svg viewBox="0 0 48 48" aria-hidden="true">{inner}</svg>' + m.group(2), s, count=1)
        n += c
    s, nui = apply_ui(s)
    print("icônes d'interface :", nui)
    if 'id="ig-coral"' not in s:
        s = s.replace("<body>", "<body>" + sprite(), 1)
    p.write_text(s, encoding="utf-8")
    print("icônes remplacées :", n, "/", len(I))
