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
speech = json.loads((root / 'data/prononciations.json').read_text(encoding='utf-8'))
keep['rejectedAudio'] = [e['audio'] for e in speech.get('rejected_recordings', [])]
assert not set(keep['rejectedAudio']) & {e['audio'] for e in speech['entries']}
keep['recordings'] = [{'text': e['text'], 'audio': e['audio']} for e in speech['entries']]
keep['needs'] = json.loads((root / 'data/needs.json').read_text(encoding='utf-8'))
needs = keep['needs']
need_ids = {q['id'] for q in needs['items']}
assert len(needs['levels']) == 10 and len(need_ids) == len(needs['items'])
assert all(l['ids'] and set(l['ids']) <= need_ids for l in needs['levels'])
keep['places'] = json.loads((root / 'data/places.json').read_text(encoding='utf-8'))
assert {p['firstId'] for p in keep['places']['items']} == set(range(1,29))
place_ids = {p['id'] for p in keep['places']['items']}
for q in needs['items']:
    assert len(q['texts']) == len(q['audios']) == 3 and all(q['texts'])
    assert q['answers'] and set(q['answers'] + q['avoid']) <= place_ids, q['id']
    assert not set(q['answers']) & set(q['avoid']), q['id']
    for text, audio in zip(q['texts'], q['audios']):
        assert not audio or any(e['text'] == text and e['audio'] == audio for e in speech['entries']), (q['id'], text, audio)

keep['phrases'] = json.loads((root / 'data/phrases.json').read_text(encoding='utf-8'))
assert [p['id'] for p in keep['phrases']['items']] == list(range(55))
assert sorted(i for level in keep['phrases']['levels'] for i in level['ids']) == list(range(55))
keep['sound_examples'] = json.loads((root / 'data/exemples-sons.json').read_text(encoding='utf-8'))['items']
keep['stories'] = json.loads((root / 'data/stories.json').read_text(encoding='utf-8'))
assert len(keep['stories']['themes']) == 10
assert all(len(t['items']) == 10 for t in keep['stories']['themes'])
lex = json.loads((root / "data/lexique-audio.json").read_text(encoding="utf-8"))
keep["lex"] = {t["id"]: {"ar": t["ar"], "fr": t["fr"], "a": t["audio"]} for t in lex["termes"]}
src = (root / "src/index.html").read_text(encoding="utf-8")
assert "/*DATA*/null" in src
version = re.search(r'VERSIONS=\[\s*\{v:"([^"]+)"', src)[1]
# Version the external code/style URLs so a network-first page never uses stale cached code.
src = re.sub(r'(src|href)="((?:game-audio|micro-ux|places|needs|image-replay|family|stars|illustrations|game-thumbnails|stories|calendar|game-ui|adventure|map-rewards)\.(?:js|css))"', lambda m:f'{m[1]}="{m[2]}?v={version}"', src)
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
        continue  # aucun fichier fiable ; le lecteur commun gère le secours explicite
    assert (dist / t["a"]).exists(), f"fichier manquant : {t['a']}"
    if "./" + t["a"] not in pre:
        pre.append("./" + t["a"])
for word in keep['sound_examples'] + keep['places']['items']:
    assert (dist / word['image']).is_file(), 'Missing sound illustration: ' + word['image']
    pre.append('./' + word['image'])
for decor in keep['places'].get('scenery', {}).values():
    assert (dist / decor['atlas']).is_file(), 'Missing city scenery: ' + decor['atlas']
    pre.append('./' + decor['atlas'])
for atlas in sorted({p['atlas'] for p in keep['phrases']['items']}):
    assert (dist / atlas).is_file(), 'Missing phrase atlas: ' + atlas
    pre.append('./' + atlas)
# Explicit speech mappings and credits remain available offline.
for entry in speech['entries']:
    assert (dist / entry['audio']).is_file(), 'Missing speech: ' + entry['audio']
    if './' + entry['audio'] not in pre:
        pre.append('./' + entry['audio'])
(dist / 'audio/speech/credits.json').write_text(json.dumps(speech, ensure_ascii=False, indent=2), encoding='utf-8')
pre.append('./audio/speech/credits.json')
# Approved word-art coverage and offline assets.
art_manifest = json.loads((root / "public/illustrations/manifest.json").read_text())
word_images = {l["mot"]["image"] for l in keep["lettres"]} | {m["image"] for l in keep["lettres"] for m in l["mots_plus"]}
word_images |= {w["image"] for w in keep["sound_examples"] + keep["places"]["items"]}
assert set(art_manifest["items"]) == word_images, "Incomplete illustration mapping"
art_atlases = sorted({item["atlas"] for item in art_manifest["items"].values()})
for atlas in art_atlases:
    assert (dist / atlas).exists(), "Missing illustrated atlas: " + atlas
pre += ["./illustrations.css", "./illustrations.js", "./illustrations/manifest.json"]
pre += ["./" + atlas for atlas in art_atlases]
game_art = json.loads((root / "public/game-thumbnails/manifest.json").read_text())
assert len(game_art["items"]) == 39, "Incomplete game thumbnails"
game_atlases = sorted({item["atlas"] for item in game_art["items"].values()})
for atlas in game_atlases:
    assert (dist / atlas).exists(), "Missing game atlas: " + atlas
pre += ["./game-thumbnails.css", "./game-thumbnails.js", "./game-thumbnails/manifest.json"]
pre += ["./" + atlas for atlas in game_atlases]
# Ambience is bundled for offline use, including scripts, credits and ten world themes.
for world in range(10):
    assert (dist / f"audio/nature/world-{world}.ogg").exists(), f"Missing nature world {world}"
pre += ["./map-rewards.js", "./map-rewards.css", "./adventure.css", "./needs.js", "./image-replay.js", "./places.js", "./micro-ux.js", "./game-audio.js", "./game-audio.css", "./family.css", "./images/family-avatars.png", "./stars.css", "./images/alif-ba-logo.png", "./images/alif-ba-logo-ar.png"]
pre += ["./" + str(p.relative_to(dist)) for folder in (dist / "audio/fox", dist / "audio/music", dist / "audio/nature", dist / "audio/effects") for p in sorted(folder.iterdir()) if p.is_file()]
pre += ["./stories.js", "./stories.css", "./calendar.js", "./calendar.css", "./game-ui.css", "./images/play-sprites.png", "./images/game-actors.png", "./images/player-actions.png", "./images/family-cards.png"]
versioned = re.findall(r'(?:src|href)="([^"?]+\.(?:js|css)\?v=[^"]+)"', src)
pre += ["./" + asset for asset in versioned]
pre = list(dict.fromkeys(pre))  # Shared scenery/speech must not duplicate Cache.addAll requests.
sw = (root / "src/sw.js").read_text(encoding="utf-8").replace("__VERSION__", version)
sw = re.sub(r"const FILES = \[.*?\];", "const FILES = " + json.dumps(pre) + ";", sw, flags=re.S)
(dist / "sw.js").write_text(sw, encoding="utf-8")
(dist / ".nojekyll").write_text("")
from assemble_android_downloads import assemble
assemble(dist / "downloads/android")
print(f"dist/ v{version} : index.html {len(html.encode())} octets, {len(pre)} fichiers pré-cachés")
