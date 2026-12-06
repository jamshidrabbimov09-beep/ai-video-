"""Part 9 score, synthesized in numpy (user, 2026-12-06: drop the old series song, "make the music yourself").
Central Asian colour: plucked dutar (Karplus-Strong), nay flute (sine + breath + vibrato), doira frame drum (dum / tak), low string pad.
Sections follow the Part 9 timeline (src/edit_p9.json): recap -> title hit -> dark "Buzing!" -> tension -> feast (doira groove,
dutar ostinato, nay melody) -> sudden stop on "ichmasin!" -> march (low drums) -> dark ending -> winter (wind-like pad, slow war drums).
Writes edit/music9_new.wav (picked up by edit/edit_p9.py)."""
import json, pathlib, wave
import numpy as np

root = pathlib.Path(__file__).resolve().parent.parent
SR = 44100
E = json.loads((root / 'src/edit_p9.json').read_text())
TOTAL = E['end'] + 1.0
shots = {s['tag']: s for s in E['shots']}
def at(tag_start): return [s['t0'] for s in E['shots'] if s['tag'].startswith(tag_start)][0]
T_TITLE = E['intro']; T_BUZ = at('BUZING'); T_STORY = at('yurishdan'); T_WAR = at('yangi urush'); T_KOT = at('kotiblar')
T_FEAST = at("hukm to'y"); T_STOP = at('ichmasin'); T_MARCH = at('lashkar'); T_DARK = at('Xitoy'); T_WINTER = at('keyingi')
N = int(TOTAL * SR); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)
D = 146.83  # D3; scale D dorian-ish / pentatonic (D E F G A C)
SC = [0, 2, 3, 5, 7, 10, 12, 14, 15, 17, 19]
hz = lambda st: D * 2 ** (st / 12)

def add(sig, t, pan=0.0, g=1.0):
    s = int(t * SR); e = min(N, s + len(sig))
    if e <= s: return
    L[s:e] += sig[:e - s] * g * (1 - max(0, pan)); R[s:e] += sig[:e - s] * g * (1 + min(0, pan))

def env(n, a, r):
    x = np.ones(n); A = max(1, min(n // 3, int(a * SR))); Rr = max(1, min(n // 2, int(r * SR)))
    x[:A] = np.linspace(0, 1, A); x[-Rr:] *= np.linspace(1, 0, Rr); return x

def pad(t0, t1, notes, g=0.12, bright=0.25):
    n = int((t1 - t0) * SR); x = np.arange(n) / SR; s = np.zeros(n)
    for f in notes:
        for det in (-0.12, 0.0, 0.11):
            ph = 2 * np.pi * f * (1 + det / 100) * x
            s += np.sin(ph) + bright * np.sin(2 * ph) / 2 + bright * 0.5 * np.sin(3 * ph) / 3
    s = np.convolve(s, np.ones(40) / 40, 'same')
    s *= env(n, min(2.0, (t1 - t0) / 3), min(2.5, (t1 - t0) / 3)) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * x))
    add(s / (len(notes) * 3), t0, 0, g)

def pluck(t, f, dur=1.4, g=0.22, pan=0.0):
    n = int(dur * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    add(out * env(n, 0.002, 0.3), t, pan, g)

def nay(t, f, dur, g=0.13):
    n = int(dur * SR); x = np.arange(n) / SR
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * x) * np.minimum(1, x / 0.4)
    ph = 2 * np.pi * f * np.cumsum(vib) / SR
    s = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.05 * np.sin(3 * ph)
    br = np.convolve(rng.standard_normal(n), np.ones(12) / 12, 'same') * 0.08
    add((s + br) * env(n, 0.12, 0.35), t, 0.15, g)

def dum(t, g=0.5):
    n = int(0.5 * SR); x = np.arange(n) / SR
    s = np.sin(2 * np.pi * (70 + 50 * np.exp(-25 * x)) * x) * np.exp(-7 * x)
    add(s, t, 0, g)

def tak(t, g=0.18, pan=0.2):
    n = int(0.12 * SR); x = np.arange(n) / SR
    s = rng.standard_normal(n) * np.exp(-45 * x) + 0.4 * np.sin(2 * np.pi * 900 * x) * np.exp(-40 * x)
    add(np.convolve(s, [0.5, 0.5], 'same'), t, pan, g)

def war(t, g=0.75):
    n = int(1.6 * SR); x = np.arange(n) / SR
    s = np.sin(2 * np.pi * (48 + 22 * np.exp(-12 * x)) * x) * np.exp(-3.2 * x) + rng.standard_normal(n) * np.exp(-28 * x) * 0.2
    add(s, t, 0, g)

def riser(t0, t1, g=0.12):
    n = int((t1 - t0) * SR); x = np.linspace(0, 1, n)
    s = np.convolve(rng.standard_normal(n), np.ones(30) / 30, 'same') * x ** 2
    add(s, t0, 0, g)

# --- recap: soft low drone ---
pad(0, T_TITLE + 0.6, [hz(-12), hz(-5)], g=0.10, bright=0.1)
war(T_TITLE, 0.6)
# --- title + bridge: mysterious, nay phrase ---
pad(T_TITLE, T_BUZ + 0.3, [hz(-12), hz(-5), hz(3)], g=0.11)
for k, (st, d) in enumerate([(12, 1.2), (15, 0.8), (14, 1.6), (10, 2.2)]):
    nay(T_TITLE + 1.2 + sum(x[1] for x in [(12, 1.2), (15, 0.8), (14, 1.6), (10, 2.2)][:k]), hz(st), d)
riser(T_BUZ - 1.2, T_BUZ, 0.10)
# --- BUZING!: hit, then dark low pad through the mosque scenes ---
war(T_BUZ, 0.9); dum(T_BUZ + 0.02, 0.5)
pad(T_BUZ + 0.4, T_WAR, [hz(-12), hz(-9), hz(-5)], g=0.12, bright=0.15)
t = T_STORY
while t < T_WAR - 0.5:   # heartbeat-like frame drum under the mosque scenes
    dum(t, 0.28); dum(t + 0.32, 0.18); t += 1.6
# --- "yangi urush ... kimga qarshi" + scribes: tension ostinato ---
pad(T_WAR, T_FEAST + 0.5, [hz(-12), hz(-7), hz(-4)], g=0.12, bright=0.2)
t = T_WAR; i = 0
while t < T_FEAST - 0.3:
    pluck(t, hz([0, 3, 0, 5][i % 4] - 12), 0.9, 0.16, -0.25); t += 0.6; i += 1
# --- FEAST: doira groove (dum . tak tak dum tak .), dutar ostinato, nay melody ---
BEAT = 60 / 112
pad(T_FEAST, T_STOP, [hz(0), hz(7), hz(12)], g=0.08, bright=0.3)
t = T_FEAST; b = 0
while t < T_STOP - 0.1:
    for k, kind in enumerate(['d', None, 't', 't', 'd', 't', None, 't']):
        tt = t + k * BEAT / 2
        if tt >= T_STOP - 0.05: break
        if kind == 'd': dum(tt, 0.42)
        elif kind == 't': tak(tt, 0.16 if k % 2 else 0.2, 0.25 if k % 3 else -0.2)
    for k, st in enumerate([0, 7, 12, 7, 3, 7, 10, 7]):
        tt = t + k * BEAT / 2
        if tt < T_STOP - 0.05: pluck(tt, hz(st), 1.0, 0.13, -0.3)
    t += 4 * BEAT; b += 1
MEL = [(12, 1), (14, 1), (15, 2), (14, 1), (12, 1), (10, 2), (12, 4), (17, 2), (15, 1), (14, 1), (12, 2), (10, 2), (12, 4)]
t = T_FEAST + 4 * BEAT
while t < T_STOP - 3:
    for st, d in MEL:
        if t + d * BEAT / 2 > T_STOP - 0.2: break
        nay(t, hz(st), d * BEAT / 2 * 0.95, 0.11); t += d * BEAT / 2
    t += 2 * BEAT
# --- "ichmasin!": everything stops (silence 1.2 s), then the march ---
war(T_STOP + 3.6, 0.7)
pad(T_STOP + 3.6, T_DARK + 0.5, [hz(-12), hz(-5)], g=0.10, bright=0.2)
t = T_MARCH
while t < T_DARK - 0.2:
    dum(t, 0.38); dum(t + 0.27, 0.2); tak(t + 0.54, 0.12); t += 1.07
# --- Xitoy / "qulash bo'lmasin": dark, a lone nay ---
pad(T_DARK, T_WINTER + 0.6, [hz(-12), hz(-9), hz(-5), hz(-2)], g=0.12, bright=0.12)
nay(T_DARK + 2.0, hz(10), 2.4, 0.10); nay(T_DARK + 4.6, hz(8), 3.0, 0.09)
# --- winter: cold pad + slow war drums to the end ---
war(T_WINTER, 0.9)
pad(T_WINTER, TOTAL, [hz(-12), hz(-5), hz(2), hz(7)], g=0.10, bright=0.35)
t = T_WINTER + 2.4
while t < TOTAL - 4:
    war(t, 0.55); t += 2.4

# light room + master
mix = np.stack([L, R], 1)
for d, gg in ((0.031, 0.22), (0.067, 0.15), (0.113, 0.1)):
    k = int(d * SR); mix[k:] += mix[:-k][:, ::-1] * gg
mix /= max(1e-9, np.max(np.abs(mix))) / 0.8
f = int(2.5 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
with wave.open(str(root / 'edit/music9_new.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('ok', round(TOTAL, 1), 's; feast', round(T_FEAST, 1), '-', round(T_STOP, 1))
