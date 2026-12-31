"""把旁白依 marks_<語言>.json 的時間放好，配上慢板音樂（旁白出現時音樂變小）。
用法：python mix.py zh <旁白資料夾> <music.wav> <輸出.wav>"""
import json, sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve
lang, vd, mus, out = sys.argv[1:]
m = json.load(open(f'marks_{lang}.json')); d = json.load(open(f'timing_{lang}.json')); SR = 44100
n = int(m['total'] * SR); v = np.zeros(n); duck = np.zeros(n)
for k, t in m['marks'].items():
    if not d[k]: continue
    x, sr = sf.read(f'{vd}/{k}.wav'); assert sr == SR and abs(len(x) / SR - d[k]) < .01, k
    x = x * (0.11 / np.sqrt(np.mean(x[abs(x) > .02] ** 2))); i = int((t + .1) * SR)
    assert i + len(x) <= n and not np.any(duck[i:i + len(x)]), k
    v[i:i + len(x)] += x; duck[i:i + len(x)] = 1
w = np.hanning(int(.4 * SR)); duck = np.clip(fftconvolve(duck, w / w.sum(), 'same'), 0, 1)
b, _ = sf.read(mus); b = b[:n]; b = b * (0.075 / np.sqrt(np.mean(b ** 2))) * (1 - .55 * duck)[:, None]
y = b + v[:, None]; fade = int(.8 * SR); y[-fade:] *= np.linspace(1, 0, fade)[:, None]
print(lang, 'peak', abs(y).max()); sf.write(out, np.tanh(y * 1.1) if abs(y).max() > .9 else y, SR)
