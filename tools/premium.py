"""Restyle « volume doux » des illustrations : dégradés par couleur, contours adoucis, relief et ombre portée.
Usage : python3 tools/premium.py SRC_DIR DST_DIR   (les SVG d'origine ne sont pas modifiés)
"""
import re, sys, pathlib

DARK = "#2a1f3d"

def hx(c):
    c = c.strip().lower()
    if re.fullmatch(r"#[0-9a-f]{3}", c):
        c = "#" + "".join(ch * 2 for ch in c[1:])
    return c if re.fullmatch(r"#[0-9a-f]{6}", c) else None

def mix(c, t, k):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    tr, tg, tb = (int(t[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % (round(r + (tr - r) * k), round(g + (tg - g) * k), round(b + (tb - b) * k))

def lum(c):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255

def restyle(svg, uid):
    grads = {}
    def gid(c):
        if c not in grads:
            grads[c] = f"{uid}g{len(grads)}"
        return grads[c]

    # fond rond (premier cercle r=62) -> dégradé radial doux
    bg = re.search(r'<circle cx="64" cy="64" r="62" fill="(#[0-9a-fA-F]{3,6})"/>', svg)
    bgc = hx(bg.group(1)) if bg else None
    body = svg
    if bg:
        body = body.replace(bg.group(0), "")

    def fix_tag(m):
        tag = m.group(0)
        fill = re.search(r'\sfill="([^"]*)"', tag)
        stroke = re.search(r'\sstroke="([^"]*)"', tag)
        sw = re.search(r'\sstroke-width="([\d.]+)"', tag)
        f = hx(fill.group(1)) if fill else None
        s = hx(stroke.group(1)) if stroke else None
        if f and f != DARK and fill:
            tag = tag.replace(fill.group(0), f' fill="url(#{gid(f)})"')
        if s == DARK and stroke:
            if f and f != DARK:
                tag = tag.replace(stroke.group(0), f' stroke="{mix(f, "#3a1d3f", .55)}"')
                if sw:
                    tag = tag.replace(sw.group(0), f' stroke-width="{max(1.6, float(sw.group(1)) * .55):.1f}"')
        return tag

    body = re.sub(r"<(?:path|circle|ellipse|rect|polygon)\b[^>]*>", fix_tag, body)

    defs = []
    for c, i in grads.items():
        hi, lo = mix(c, "#ffffff", .38), mix(c, "#3a1d3f", .22)
        defs.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="{hi}"/><stop offset=".55" stop-color="{c}"/><stop offset="1" stop-color="{lo}"/></linearGradient>')
    base = bgc or "#fff0c2"
    defs.append(f'<radialGradient id="{uid}bg" cx=".35" cy=".28" r=".9"><stop offset="0" stop-color="{mix(base, "#ffffff", .65)}"/><stop offset=".6" stop-color="{base}"/><stop offset="1" stop-color="{mix(base, "#8a5a9a", .18)}"/></radialGradient>')
    defs.append(
        f'<filter id="{uid}f" x="-10%" y="-10%" width="125%" height="130%" color-interpolation-filters="sRGB">'
        f'<feGaussianBlur in="SourceAlpha" stdDeviation="3.2" result="b"/>'
        f'<feSpecularLighting in="b" surfaceScale="3.2" specularConstant=".55" specularExponent="16" lighting-color="#fff" result="s"><feDistantLight azimuth="235" elevation="52"/></feSpecularLighting>'
        f'<feComposite in="s" in2="SourceAlpha" operator="in" result="sh"/>'
        f'<feComposite in="SourceGraphic" in2="sh" operator="arithmetic" k1="0" k2="1" k3=".75" k4="0" result="lit"/>'
        f'<feDropShadow in="lit" dx="0" dy="3.5" stdDeviation="2.6" flood-color="#3a1d3f" flood-opacity=".28"/></filter>')

    head = re.match(r"<svg[^>]*>", body).group(0)
    inner = body[len(head):].rsplit("</svg>", 1)[0]
    out = (head + "<defs>" + "".join(defs) + "</defs>"
           + (f'<circle cx="64" cy="64" r="62" fill="url(#{uid}bg)"/>'
              f'<ellipse cx="64" cy="112" rx="38" ry="6" fill="#3a1d3f" opacity=".12"/>' if bg else "")
           + f'<g filter="url(#{uid}f)">' + inner + "</g></svg>")
    return out

if __name__ == "__main__":
    src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    dst.mkdir(parents=True, exist_ok=True)
    for p in sorted(src.glob("*.svg")):
        t = p.read_text(encoding="utf-8")
        uid = "p" + re.sub(r"\W", "", p.stem)
        (dst / p.name).write_text(restyle(t, uid), encoding="utf-8")
    print("ok", len(list(dst.glob("*.svg"))))
