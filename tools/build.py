"""Construit dist/index.html : injecte data/contenu.json dans src/index.html."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((root / "data/contenu.json").read_text(encoding="utf-8"))
keep = {"lettres": [{k: l[k] for k in ("id", "lettre", "nom", "niveau", "son_enfant", "mot")} for l in d["lettres"]],
        "ordre_apprentissage": d["ordre_apprentissage"]}
src = (root / "src/index.html").read_text(encoding="utf-8")
assert "/*DATA*/null" in src
out = src.replace("/*DATA*/null", json.dumps(keep, ensure_ascii=False).replace("</", "<\\/"))
(root / "dist").mkdir(exist_ok=True)
(root / "dist/index.html").write_text(out, encoding="utf-8")
print("dist/index.html", len(out.encode()), "octets")
