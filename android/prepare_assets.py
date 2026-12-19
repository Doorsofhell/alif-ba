"""Package the exact current web build, with Android speech compatibility only."""
import pathlib, subprocess, shutil
root=pathlib.Path(__file__).resolve().parents[1]
subprocess.run(['python3',str(root/'tools/build.py')],check=True)
out=root/'android/app/build/generated/web-assets'
# Generated output must not retain obsolete web files or public APK downloads.
shutil.rmtree(out,ignore_errors=True);out.mkdir(parents=True,exist_ok=True)
shutil.copytree(root/'dist',out,dirs_exist_ok=True,ignore=shutil.ignore_patterns('downloads'))
html=(out/'index.html').read_text()
html=html.replace('</head>','<script src="android-speech.js"></script></head>')
(out/'index.html').write_text(html)
shutil.copy(root/'android/android-speech.js',out/'android-speech.js')
# APK assets are versioned and available from first launch; no service worker needed.
html=(out/'index.html').read_text().replace('if(window.top===window&&window.isSecureContext&&"serviceWorker" in navigator)', 'if(false&&window.top===window&&window.isSecureContext&&"serviceWorker" in navigator)')
(out/'index.html').write_text(html)
print('Bundled web assets:',sum(p.stat().st_size for p in out.rglob('*') if p.is_file()))
