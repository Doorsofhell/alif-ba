"""Inventory every pedagogical image and its exact recorded name; no consonant matching."""
import json, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def key(text):
    return ' '.join(unicodedata.normalize('NFC', text).replace('ـ', '').split())

def inventory():
    read = lambda name: json.loads((ROOT / 'data' / name).read_text())
    data, manifest = read('contenu.json'), read('prononciations.json')
    recordings = {key(e['text']): e['audio'] for e in manifest['entries']}
    recordings.update({key(e['ar']): e['audio'] for e in read('lexique-audio.json')['termes'] if e['audio']})
    words = []
    for letter in data['lettres']:
        words.append(dict(letter['mot'], audio=letter['audio']['mot']))
        words.extend(letter.get('mots_plus', []))
    words.extend(read('exemples-sons.json')['items'])
    words.extend(read('places.json')['items'])
    for word in words:
        if word.get('audio'):
            recordings[key(word['arabe'])] = word['audio']
    rows = []
    for word in words:
        text = word.get('sign', word['arabe'])
        direct = word.get('signAudio') if 'sign' in word else word.get('audio')
        audio = direct or recordings.get(key(text))
        rows.append(dict(image=word['image'], text=text, french=word['francais'],
                         audio=audio, available=bool(audio and (ROOT / 'public' / audio).is_file())))
    return rows

if __name__ == '__main__':
    rows = inventory()
    missing = [row for row in rows if not row['available']]
    print(json.dumps(dict(images=len(rows), recorded=len(rows)-len(missing), missing=missing), ensure_ascii=False, indent=2))
    raise SystemExit(bool(missing))
