"""原創背景音樂：輕快 lo-fi，C-Am-F-G，96 BPM，約 52 秒"""
import numpy as np, soundfile as sf, sys
SR = 44100
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 52.0
BPM = 96
beat = 60 / BPM
n = int(SR * DUR)
out = np.zeros((n, 2))

def note(f):  # midi -> hz
    return 440 * 2 ** ((f - 69) / 12)

def add(sig, start, pan=0.5, gain=1.0):
    i = int(start * SR)
    if i >= n: return
    sig = sig[: n - i]
    out[i:i+len(sig), 0] += sig * gain * (1 - pan)
    out[i:i+len(sig), 1] += sig * gain * pan

def env(length, a=0.01, r=0.3):
    t = np.arange(int(length * SR)) / SR
    e = np.minimum(1, t / a) * np.exp(-t / r)
    return t, e

def pluck(m, length=0.5, r=0.25):
    t, e = env(length, 0.005, r)
    f = note(m)
    return (np.sin(2*np.pi*f*t) + 0.3*np.sin(4*np.pi*f*t) + 0.1*np.sin(6*np.pi*f*t)) * e

def pad(ms, length):
    t = np.arange(int(length * SR)) / SR
    e = np.minimum(1, t / 0.4) * np.minimum(1, (length - t) / 0.4).clip(0)
    s = sum(np.sin(2*np.pi*note(m)*t) + 0.5*np.sin(2*np.pi*note(m)*1.003*t) for m in ms)
    return s * e / len(ms)

def kick():
    t, e = env(0.35, 0.001, 0.12)
    f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * e

def hat():
    t, e = env(0.08, 0.001, 0.02)
    return np.random.randn(len(t)) * e * 0.3

chords = [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65]]
bass = [36, 33, 29, 31]
if len(sys.argv) > 2 and sys.argv[2] == 'winter':  # 冬日版：F-G-Em-Am，高八度鈴聲
    chords = [[53, 57, 60, 64], [55, 59, 62, 67], [52, 55, 59, 62], [57, 60, 64, 67]]
    bass = [29, 31, 28, 33]
    BELL = 12
elif len(sys.argv) > 2 and sys.argv[2] == 'ice':  # 冰晶版：Am-F-C-G，高八度鈴聲
    chords = [[57, 60, 64, 67], [53, 57, 60, 64], [60, 64, 67, 71], [55, 59, 62, 67]]
    bass = [33, 29, 36, 31]
    BELL = 12
else:
    BELL = 0
bar = 4 * beat
t0, k = 0.0, 0
while t0 < DUR:
    c = chords[k % 4]
    add(pad(c, bar), t0, 0.5, 0.10)
    add(pluck(bass[k % 4], 1.2, 0.5), t0, 0.5, 0.35)
    add(pluck(bass[k % 4], 1.2, 0.5), t0 + 2*beat, 0.5, 0.25)
    arp = [c[0]+12, c[1]+12, c[2]+12, c[3]+12, c[2]+12, c[1]+12, c[0]+12, c[2]+12]
    for j, m in enumerate(arp):
        if BELL and j % 2 == 0:
            add(pluck(m + BELL, 0.9, 0.35), t0 + j*beat/2, 0.7, 0.07)
        add(pluck(m, 0.5, 0.18), t0 + j*beat/2, 0.3 + 0.4*(j % 2), 0.16)
    if k >= 1:  # 第二小節開始加鼓
        for b in range(4):
            add(kick(), t0 + b*beat, 0.5, 0.45 if b % 2 == 0 else 0.25)
            add(hat(), t0 + b*beat + beat/2, 0.6, 0.5)
    t0 += bar; k += 1

# 淡入淡出、正規化
fade = np.ones(n)
fi, fo = int(0.5*SR), int(2.5*SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
out *= fade[:, None]
out = out / np.abs(out).max() * 0.6
sf.write('music.wav', out, SR)
print('ok', DUR)
