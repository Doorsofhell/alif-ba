"""Construit dist/ : la page (contenu de data/contenu.json injecté), le manifeste, le service worker et les ressources.

Le même dossier dist/ sert pour l'artifact Claude et pour GitHub Pages.
"""
import json, pathlib, re, shutil
root = pathlib.Path(__file__).resolve().parent.parent
dist = root / "dist"
d = json.loads((root / "data/contenu.json").read_text(encoding="utf-8"))
keep = {"lettres": [{"id": l["id"], "lettre": l["lettre"], "nom": l["nom"], "niveau": l["niveau"], "son_enfant": l["son_enfant"], "formes": l["formes"], "se_lie_a_gauche": l["se_lie_a_gauche"],
                     "mot": l["mot"], "mots_plus": [m for m in l.get("mots_plus", []) if (root / "public" / m["image"]).exists()], "audio": {"lettre": l["audio"].get("lettre"), "mot": l["audio"].get("mot"), "syllabes": l["audio"].get("syllabes")}} for l in d["lettres"]],
        "ordre_apprentissage": d["ordre_apprentissage"]}
lex = json.loads((root / "data/lexique-audio.json").read_text(encoding="utf-8"))
keep["lex"] = {t["id"]: {"ar": t["ar"], "fr": t["fr"], "a": t["audio"]} for t in lex["termes"]}
src = (root / "src/index.html").read_text(encoding="utf-8")
assert "/*DATA*/null" in src
version = re.search(r'VERSIONS=\[\s*\{v:"([^"]+)"', src)[1]
html = src.replace("/*DATA*/null", json.dumps(keep, ensure_ascii=False).replace("</", "<\\/"))

if dist.exists():
    shutil.rmtree(dist)
shutil.copytree(root / "public", dist)
shutil.copytree(root / "src/icons", dist / "icons")
shutil.copy(root / "src/manifest.webmanifest", dist)
(dist / "index.html").write_text(html, encoding="utf-8")

# fichiers mis en cache dès l'installation (hors connexion)
pre = ["./", "./index.html", "./manifest.webmanifest", "./fonts/BalooBhaijaan2-variable.ttf"]
pre += ["./icons/" + p.name for p in sorted((dist / "icons").iterdir())]
for l in keep["lettres"]:
    for f in (l["audio"]["lettre"], l["audio"]["mot"], l["mot"].get("image"), *[m["image"] for m in l["mots_plus"]], *[m.get("audio") for m in l["mots_plus"]]):
        if f:
            assert (dist / f).exists(), f"fichier manquant : {f}"
            pre.append("./" + f)
    for f in (l["audio"].get("syllabes") or {}).values():
        assert (dist / f).exists(), f"fichier manquant : {f}"
        pre.append("./" + f)
for t in keep["lex"].values():
    if not t["a"]:
        continue  # pas de fichier fiable : synthèse vocale
    assert (dist / t["a"]).exists(), f"fichier manquant : {t['a']}"
    if "./" + t["a"] not in pre:
        pre.append("./" + t["a"])
# Ambience is bundled for offline use, including scripts, credits and ten world themes.
pre += ["./game-audio.js", "./game-audio.css", "./family.css", "./images/family-avatars.png", "./stars.css", "./images/alif-ba-logo.png", "./images/alif-ba-logo-ar.png"]
pre += ["./" + str(p.relative_to(dist)) for folder in (dist / "audio/fox", dist / "audio/music") for p in sorted(folder.iterdir()) if p.is_file()]
sw = (root / "src/sw.js").read_text(encoding="utf-8").replace("__VERSION__", version)
sw = re.sub(r"const FILES = \[.*?\];", "const FILES = " + json.dumps(pre) + ";", sw, flags=re.S)
(dist / "sw.js").write_text(sw, encoding="utf-8")
(dist / ".nojekyll").write_text("")
print(f"dist/ v{version} : index.html {len(html.encode())} octets, {len(pre)} fichiers pré-cachés")
