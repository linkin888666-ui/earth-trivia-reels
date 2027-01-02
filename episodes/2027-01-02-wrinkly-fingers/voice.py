"""英文 AI 旁白（Supertonic 3，OpenRAIL-M，必須標明是 AI 語音）。
用法：python voice.py unpack <npm 解壓資料夾> <模型資料夾>   # 從 @3sln/donki-lle-voice-multi、-2、-3 (0.1.1) 還原模型
      python voice.py say <模型資料夾> <輸出資料夾> [sid]    # 產生每句 wav，並檢查放得進影片的時間
      python voice.py mix <旁白資料夾> <music.wav> <輸出.wav>
"""
import base64, json, os, re, sys
import numpy as np, soundfile as sf
from script import LINES, TOTAL

SR = 44100


def unpack(src, dst):
    s = open(f'{src}/multi/package/voice.js', encoding='utf8').read()
    j = json.loads(s[s.index('{'):s.rindex('}') + 1])
    os.makedirs(dst, exist_ok=True)
    for n, f in j['files'].items():
        b = b''
        for p in f['parts']:
            m = re.match(r'@3sln/donki-lle-voice-([\w-]+)@0.1.1/(c/\d+\.js)$', p)
            b += base64.b64decode(re.search(r'"([^"]*)"', open(f'{src}/{m[1]}/package/{m[2]}').read())[1])
        assert len(b) == f['size'] and os.path.basename(n) == n, n
        open(f'{dst}/{n}', 'wb').write(b)


def say(model, out, sid=1):
    import sherpa_onnx as s
    d = model + '/'
    m = s.OfflineTtsSupertonicModelConfig(*[d + f for f in ('duration_predictor.onnx', 'text_encoder.onnx', 'vector_estimator.onnx', 'vocoder.onnx', 'tts.json', 'unicode_indexer.bin', 'voice.bin')])
    t = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=m, num_threads=4)))
    os.makedirs(out, exist_ok=True)
    for i, (k, start, text, _) in enumerate(LINES):
        if not text:
            continue
        c = s.GenerationConfig(); c.sid = int(sid); c.speed = 1.0; c.num_steps = 16; c.extra = {'lang': 'en'}
        a = t.generate(text, c); x = np.array(a.samples, dtype='f8')
        assert a.sample_rate == SR
        on = np.where(abs(x) > .012)[0]; x = x[max(0, on[0] - 1500):on[-1] + 3500]
        r = np.linspace(0, 1, 300); x[:300] *= r; x[-300:] *= r[::-1]
        sf.write(f'{out}/{k}.wav', x * .7 / abs(x).max(), SR)
        slot = (LINES[i + 1][1] if i + 1 < len(LINES) else TOTAL) - start
        print(f'{k:8s} {len(x) / SR:.2f}s / {slot:.1f}s', '' if len(x) / SR + .25 < slot else '<<< 太長')


def mix(vd, mus, out):
    from scipy.signal import fftconvolve
    n = int(TOTAL * SR); v = np.zeros(n); duck = np.zeros(n)
    for k, t, text, _ in LINES:
        if not text:
            continue
        x, sr = sf.read(f'{vd}/{k}.wav'); assert sr == SR
        x = x * (0.11 / np.sqrt(np.mean(x[abs(x) > .02] ** 2))); i = int((t + .1) * SR)
        assert i + len(x) <= n and not np.any(duck[i:i + len(x)]), k
        v[i:i + len(x)] += x; duck[i:i + len(x)] = 1
    w = np.hanning(int(.4 * SR)); duck = np.clip(fftconvolve(duck, w / w.sum(), 'same'), 0, 1)
    b, _ = sf.read(mus); b = b[:n]; b = b * (0.075 / np.sqrt(np.mean(b ** 2))) * (1 - .55 * duck)[:, None]
    y = b + v[:, None]; fade = int(.8 * SR); y[-fade:] *= np.linspace(1, 0, fade)[:, None]
    print('peak', abs(y).max()); sf.write(out, np.tanh(y * 1.1) if abs(y).max() > .9 else y, SR)


{'unpack': unpack, 'say': say, 'mix': mix}[sys.argv[1]](*sys.argv[2:])
