"""Original, non-musical nature sound designs. Requires numpy, scipy, ffmpeg.

Periodic noise and circularly placed events make seamless 24-second loops.
No melody, rhythm grid, musical instrument or third-party recording.
"""
from pathlib import Path
import subprocess
import tempfile
import numpy as np
from scipy.io.wavfile import write

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'public/audio/nature'
RATE, SECONDS = 22050, 24
N = RATE * SECONDS

def make(world):
    rng = np.random.default_rng(1400 + world)
    t = np.arange(N) / RATE
    freq = np.fft.rfftfreq(N, 1 / RATE)

    def noise(low, high):
        z = np.fft.rfft(rng.normal(size=N))
        band = (1 - np.exp(-(freq / max(low, 1))**4)) * np.exp(-(freq / high)**4)
        x = np.fft.irfft(z * band, n=N)
        return x / max(np.std(x), 1e-8)

    # Slowly moving air / water, with no metrical pulse.
    air = (.48 + .13*np.sin(2*np.pi*t/24+.3) + .09*np.sin(2*np.pi*t/8+1.7))
    x = .025 * noise(90, 1400) * air
    if world in (1, 6):  # surf, underwater liquid
        x += .04 * noise(80, 3200 if world == 1 else 650) * (.5+.4*np.sin(2*np.pi*t/12+1))**2
    if world in (3, 5):  # small stream / distant volcanic bubbling
        x += .018 * noise(160 if world == 3 else 30, 1900 if world == 3 else 180)
    if world in (4, 7, 8):
        x *= .55 if world != 8 else .18  # snow, sky, quiet imaginary space

    def event(start, samples):
        np.add.at(x, (int(start*RATE)+np.arange(len(samples))) % N, samples)

    if world in (0, 1, 3, 7, 9):
        for _ in range(7 if world in (0, 3, 9) else 3):
            duration = rng.uniform(.14, .32)
            u = np.arange(int(duration*RATE))/RATE
            f = rng.uniform(1700, 3200) if world != 1 else rng.uniform(750, 1300)
            # Irregular bird-like chirp glides; no notes or tune.
            phase = 2*np.pi*(f*u + rng.uniform(-1500, 2200)*u*u)
            chirp = .028*np.sin(phase)*np.sin(np.pi*u/duration)**2
            event(rng.uniform(0, SECONDS), chirp)
    if world in (5, 6):
        for _ in range(10):
            u = np.arange(int(.22*RATE))/RATE
            bubble = .017*np.sin(2*np.pi*(200*u+650*u*u))*np.exp(-u*22)*np.sin(np.pi*u/.22)**2
            event(rng.uniform(0, SECONDS), bubble)
    # Fixed conservative level; leave headroom for lesson voices.
    return np.int16(np.clip(x, -.25, .25)*32767)

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for world in range(10):
            wav = Path(tmp)/'loop.wav'
            write(wav, RATE, make(world))
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(wav), '-c:a', 'libvorbis', '-q:a', '3', str(OUT/f'world-{world}.ogg')], check=True)
    print('10 original nature loops generated')
