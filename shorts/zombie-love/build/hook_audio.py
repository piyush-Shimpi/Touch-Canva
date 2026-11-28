"""Hook test (103 frames = 3.43 s): BA-DUMP + heart pop on frame 0, creepy music box, groan, VO 0 + start of VO 1."""
import numpy as np, soundfile as sf
SR, DUR = 48000, 103 / 30
N = int(SR * DUR)
rng = np.random.default_rng(4)
def ta(n): return np.arange(n) / SR
def place(buf, s, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(s))
    if j > i: buf[i:j] += np.asarray(s)[: j - i] * g
def lp(x, c):
    a = 1 - np.exp(-2 * np.pi * np.broadcast_to(np.asarray(c, float), x.shape) / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += a[i] * (x[i] - acc); y[i] = acc
    return y
def thump(f0, d, g=1.0):
    tt = ta(int(d * SR)); return np.sin(2 * np.pi * np.cumsum(f0 * (1 + 2 * np.exp(-tt * 35))) / SR) * np.exp(-tt * 9) * g
def badump(g=1.0):
    s = np.zeros(int(0.5 * SR)); a = thump(58, 0.3); s[:len(a)] += a; s[int(0.17 * SR):int(0.17 * SR) + len(a)] += a * 0.75
    return s * g
def pop():
    n = int(0.12 * SR); tt = ta(n); return np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1400, n)) / SR) * np.exp(-tt * 30)
def musicbox(notes, dt):
    out = np.zeros(int((len(notes) * dt + 1.2) * SR))
    for k, f in enumerate(notes):
        n = int(1.2 * SR); tt = ta(n)
        tone = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 6)) * np.exp(-tt * 3.5)
        i = int(k * dt * SR); out[i:i + n] += tone
    return out
def groan(d):
    n = int(d * SR); tt = ta(n)
    s = lp(rng.standard_normal(n), 500) * 0.6 + 0.5 * np.sin(2 * np.pi * np.cumsum(95 - 20 * tt / d + 8 * np.sin(2 * np.pi * 3 * tt)) / SR)
    return s * np.sin(np.pi * tt / d) ** 0.7
fx, vo, mus = np.zeros(N), np.zeros(N), np.zeros(N)
for i, at in ((0, 0.05), (1, 1.65)):
    a, sr = sf.read(f"audio/vo_{i}.wav"); a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / sr)), np.arange(len(a)), a)
    place(vo, a / np.abs(a).max() * 0.9, at)
place(fx, badump(1.0), 0.0); place(fx, pop(), 0.02, 0.5)
for k in range(1, 7): place(fx, badump(0.55), (8 + k * 15 - 1) / 30)
place(fx, groan(1.1), 1.55, 0.35)
n = int(0.35 * SR); w = lp(rng.standard_normal(n), np.geomspace(500, 6000, n)) * np.sin(np.linspace(0, np.pi, n)) ** 1.5
place(fx, w / np.abs(w).max() * 0.4, 45 / 30 - 0.18)
# slightly detuned music box: sweet but wrong
mb = musicbox([659, 784, 988, 932, 784, 659, 622, 587], 0.42) * (1 + 0.004 * np.sin(np.arange(1) ))
place(mus, mb, 0.0, 0.5)
t = ta(N); mus += 0.25 * np.sin(2 * np.pi * 55 * t) * np.minimum(1, t / 0.5)
def norm(x, p): return x / max(1e-6, np.abs(x).max()) * p
vo, fx, mus = norm(vo, 0.9), norm(fx, 0.75), norm(mus, 0.3)
duck = 1 - 0.5 * np.clip(lp((np.abs(vo) > 0.02).astype(float), 8) * 3, 0, 1)
mix = vo + fx * (0.6 + 0.4 * duck) + mus * duck
mix = np.tanh(mix * 1.2) / np.tanh(1.2); mix = mix / np.abs(mix).max() * 0.89
sf.write("audio/hook_mix.wav", np.stack([mix, mix], 1).astype(np.float32), SR)
print("ok")
