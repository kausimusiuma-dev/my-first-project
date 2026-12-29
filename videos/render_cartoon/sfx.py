# usage: python3 sfx.py cues.json out.wav total_seconds
import json, sys, wave
import numpy as np
SR = 48000
rng = np.random.default_rng(3)
def env(n, a=0.004, tau=0.15):
    t = np.arange(n) / SR
    e = np.exp(-t / tau)
    na = max(1, int(a * SR)); e[:na] *= np.linspace(0, 1, na)
    return e
def sine(f, dur, ph=0):
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * f * t + ph)
def lowpass(x, cut):
    # one-pole, cut may be array
    cut = np.broadcast_to(np.asarray(cut, float), x.shape)
    a = np.exp(-2 * np.pi * cut / SR)
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)):
        s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return y
def ding():
    d = 0.7; n = int(d * SR)
    x = 0.6 * sine(1567.98, d) + 0.35 * sine(2349.3, d) + 0.12 * sine(3135.9, d)
    return x * env(n, 0.003, 0.14)
def chime():
    d = 1.6; n = int(d * SR); out = np.zeros(n)
    for k, (f, off) in enumerate([(1046.5, 0), (1567.98, 0.07), (2093.0, 0.14)]):
        o = int(off * SR); m = n - o
        out[o:] += (0.5 / (1 + 0.3 * k)) * (sine(f, m / SR) + 0.25 * sine(f * 2.01, m / SR)) * env(m, 0.004, 0.45)
    return out
def off():
    d = 0.55; n = int(d * SR); t = np.arange(n) / SR
    f = 150 * np.exp(-t * 4.5) + 40
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * env(n, 0.002, 0.22)
    cl = rng.standard_normal(n) * env(n, 0.0005, 0.006) * 0.6
    return 0.9 * x + lowpass(cl, 3000)
def tick():
    d = 0.06; n = int(d * SR)
    return 0.5 * sine(2800, d) * env(n, 0.001, 0.012) + 0.25 * rng.standard_normal(n) * env(n, 0.0005, 0.004)
def lock():
    d = 0.12; n = int(d * SR); x = np.zeros(n)
    for o in (0, 0.045):
        k = int(o * SR); m = n - k
        x[k:] += 0.45 * sine(1900 - o * 4000, m / SR) * env(m, 0.0008, 0.010) + 0.2 * rng.standard_normal(m) * env(m, 0.0005, 0.004)
    return x
def thud():
    d = 0.9; n = int(d * SR); t = np.arange(n) / SR
    f = 75 * np.exp(-t * 1.5) + 35
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 0.32)
    nz = lowpass(rng.standard_normal(n), 400) * env(n, 0.003, 0.15) * 1.5
    return 0.9 * x + nz
def whoosh():
    d = 0.6; n = int(d * SR); t = np.arange(n) / SR
    shape = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    cut = 300 + 3500 * shape
    x = lowpass(rng.standard_normal(n), cut) * shape
    return 0.9 * x / (np.abs(x).max() + 1e-9)
def unlock():
    d = 0.9; n = int(d * SR)
    return 0.45 * (sine(1318.5, d) + 0.6 * sine(1975.5, d)) * env(n, 0.003, 0.22) + 0.6 * lock()[:n].tolist().__len__() * 0 + np.pad(0.6 * lock(), (0, n - len(lock())))
def stamp():
    d = 0.4; n = int(d * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 6) + 60
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.09)
    return 0.9 * x + np.pad(0.7 * tick(), (0, n - len(tick())))
def pop():
    d = 0.12; n = int(d * SR); t = np.arange(n) / SR
    f = 500 + 700 * (t / d)
    return 0.55 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.035)
def tap():
    d = 0.2; n = int(d * SR)
    return np.pad(0.8 * tick(), (0, n - len(tick()))) + 0.5 * sine(180, d) * env(n, 0.001, 0.04)
GEN = dict(ding=ding, chime=chime, off=off, tick=tick, lock=lock, thud=thud, whoosh=whoosh,
           unlock=unlock, stamp=stamp, pop=pop, tap=tap)
cues = json.load(open(sys.argv[1]))['cues']; total = float(sys.argv[3])
buf = np.zeros(int(total * SR) + SR)
cache = {}
for c in cues:
    if c['type'] not in cache: cache[c['type']] = GEN[c['type']]()
    x = cache[c['type']] * c['g']
    i = int(c['t'] * SR)
    if i >= len(buf): continue
    m = min(len(x), len(buf) - i); buf[i:i + m] += x[:m]
buf = buf[:int(total * SR)]
peak = np.abs(buf).max()
buf = buf / max(peak, 1e-9) * 0.5 * 10 ** (-3 / 20)   # SFX bus peak ~ -9 dBFS before mixing gain
st = np.stack([buf, buf], 1)
pcm = (np.clip(st, -1, 1) * 32767).astype('<i2')
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print('cues', len(cues), 'types', sorted(cache), 'peak_in', round(float(peak), 3))
