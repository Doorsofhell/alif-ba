"""Reassemble the exact signed APK from checked repository parts for Pages.

Each binary GitHub API upload is kept below its transport request limit.
Nothing is resigned or modified; the resulting APK must have the release hash.
"""
import hashlib
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]

def assemble(destination):
    source = ROOT / 'downloads/android'
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    for path in source.iterdir():
        if path.is_file() and path.suffix in ('.json', '.sha256'):
            shutil.copy2(path, destination / path.name)
    for manifest in sorted((source / 'packages').glob('*/manifest.json')):
        data = json.loads(manifest.read_text())
        output = destination / data['file']
        digest, size = hashlib.sha256(), 0
        with output.open('wb') as stream:
            for part in data['parts']:
                blob = (manifest.parent / part['file']).read_bytes()
                assert len(blob) == part['bytes']
                assert hashlib.sha256(blob).hexdigest() == part['sha256']
                stream.write(blob)
                digest.update(blob)
                size += len(blob)
        assert size == data['bytes'] and digest.hexdigest() == data['sha256']
        print('Signed Android download:', output.name, size, 'bytes')

if __name__ == '__main__':
    assemble(ROOT / 'dist/downloads/android')
