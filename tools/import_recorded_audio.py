"""Import the explicit, attributed speech manifest. No guessed or generated speech.

Run from the repository with Python 3 and ffmpeg. Existing recordings are retained.
"""
import concurrent.futures, json, pathlib, subprocess, tempfile, time, urllib.request
ROOT=pathlib.Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'data/prononciations.json'

def fetch(entry):
    target=ROOT/'public'/entry['audio']
    if target.exists(): return 'existing'
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        raw=pathlib.Path(tmp)/'original'
        for attempt in range(5):
            try:
                request=urllib.request.Request(entry['download'],headers={'User-Agent':'AlifBaAudioAudit/1.0'})
                raw.write_bytes(urllib.request.urlopen(request,timeout=45).read());break
            except Exception:
                if attempt==4:raise
                time.sleep(min(5*(attempt+1),20))
        probe=json.loads(subprocess.check_output(['ffprobe','-v','quiet','-show_streams','-of','json',str(raw)]))
        stream=next(s for s in probe['streams'] if s['codec_type']=='audio')
        if entry['source'].startswith('shtooka'):
            tags={k.upper():v for k,v in stream.get('tags',{}).items()}
            if entry['download']==entry.get('original_download') or tags.get('SWAC_SPEAK_NAME'):
                assert tags.get('SWAC_SPEAK_NAME')==entry.get('speaker','Nhaily Mustapha'),entry
                assert tags.get('SWAC_TEXT')==entry['original_text'],entry
            else:  # Official Commons MP3 derivative: provenance stays on original file page.
                assert entry.get('speaker','Nhaily Mustapha') in entry['commons_artist'],entry
                assert entry['commons_license']=='CC BY 3.0 us',entry
                assert '/commons/transcoded/' in entry['download'] and entry['download'].endswith('.ogg.mp3'),entry
        if entry['source'].startswith('lingua-'):
            assert entry['speaker'] in entry['commons_artist'],entry
            assert entry['commons_license'] in ['CC BY-SA 4.0','CC BY-SA 3.0','CC0','CC BY 4.0'],entry
            assert '/commons/transcoded/' in entry['download'] and entry['download'].endswith('.wav.mp3'),entry
        if entry['source'].startswith('lingua-'):
            assert entry['speaker'] in entry['commons_artist'],entry
            assert entry['commons_license'] in ['CC BY-SA 4.0','CC BY-SA 3.0','CC0','CC BY 4.0'],entry
            assert '/commons/transcoded/' in entry['download'] and entry['download'].endswith('.wav.mp3'),entry
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(raw),'-af',
            'silenceremove=start_periods=1:start_duration=0.02:start_threshold=-48dB:start_silence=0.08,areverse,silenceremove=start_periods=1:start_duration=0.02:start_threshold=-48dB:start_silence=0.15,areverse,loudnorm=I=-17:TP=-1.5:LRA=11',
            '-ac','1','-ar','44100','-b:a','64k','-map_metadata','-1',str(target)],check=True)
        duration=float(subprocess.check_output(['ffprobe','-v','quiet','-show_entries','format=duration','-of','csv=p=0',str(target)]))
        assert .15<duration<15,(target,duration)
    time.sleep(.8)
    return 'new'

def main():
    manifest=json.loads(MANIFEST.read_text());entries={e['audio']:e for e in manifest['entries']}
    counts={}
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        for i,result in enumerate(pool.map(fetch,entries.values()),1):
            counts[result]=counts.get(result,0)+1
            if i%20==0:print(i,'/',len(entries),counts,flush=True)
    print(counts,flush=True)
if __name__=='__main__':main()
