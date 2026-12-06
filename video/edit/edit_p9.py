"""Part 9 "Elchi va to'y" v3 (2026-12-06): clean film cut, voice + Veo sound + low bed only (see the v3 notes below)."""
import json, math, pathlib, subprocess, wave
import numpy as np

root = pathlib.Path(__file__).resolve().parent.parent
SR = 44100
def load(p, ch=1):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', str(ch), '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, dtype='<i2').astype(np.float32) / 32768
    return a.reshape(-1, ch) if ch > 1 else a
def save(p, a, ch=1):
    with wave.open(str(p), 'wb') as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype('<i2').tobytes())

# ---------- 1. sentences: Whisper segment times + script text ----------
ww = json.loads((root / 'edit/whisper9_words.json').read_text())
segs, cur = [], []
for i, x in enumerate(ww):
    cur.append(i)
    if x['t'].endswith(('.', '!', '?')): segs.append(cur); cur = []
if cur: segs.append(cur)
TXT = ["Ispaniyalik elchi Samarqandga yetib keldi. Lekin u kelishidan oldin Temur shaharda qattiq buyruq bergan edi:", "Buzing!",
       "1404-yil, yoz.", "Temur uzoq yurishdan qaytib, o'zi yo'qligida qurilgan katta jome masjidiga qaraydi.", "Eshigi unga kichik va tor ko'rinadi.",
       "Buzing!", "Kattaroq va kengroq qilib qayta quring!", "Qurilishni xato hisoblagan amaldor esa hibsga olinadi.",
       "Endi Temur dushmanlarini yengib, Samarqandga qaytgan.", "Elchi bu yerda katta dabdabani ko'radi.",
       "Lekin bu dabdaba ortida Temur yangi urush tayyorlayotgan edi.", "Kimga qarshi?", "Temur avval o'z yurtini tekshiradi.",
       "U yo'qligida Samarqand devonini boshqargan ikki katta kotib yomon ish qilgan edi.", "Temur ikkalasini dorga osishni buyuradi.",
       "Hukm to'y kuni ijro etiladi.", "Konigil degan joyda Temur katta to'y beradi:", "nabiralari uylanadi, ular orasida yosh Ulug'bek ham bor.",
       "O'n ming kishi kira oladigan, o'n ikki burchakli ulkan chodir tikiladi.", "Ichi baxmal, ustunlari oltin bilan bezatilgan.",
       "Misr sultonining elchisi jirafa va to'qqizta tuyaqush olib keladi!", "Fillar bezatiladi.", "Odamlar ustiga oltin va kumush tangalar sochiladi,",
       "xuddi kuzda daraxtdan barg to'kilgandek.", "Ispaniyalik elchi ham shu to'yda o'tiradi.", "Barcha elchilarga zarbof to'n va oltin kamar kiydiriladi.",
       "To'y ikki oy davom etadi.", "Keyin Temur birdan buyuradi:", "Bundan buyon hech kim ichmasin!", "Butun mamlakat bo'ylab lashkar sanaladi,",
       "minglab aravalarga don yuklanadi.", "Elchilarga esa ruxsat beriladi:", "yurtingizga qayting.", "Temurning yangi nishoni Xitoy edi.",
       "To'yni ko'rganlarning ko'pi esa qo'rqib, duo qilardi:", "Shunchalik kamoldan keyin qulash bo'lmasin.",
       "Keyingi qismda: qahraton qishda Temur o'zining oxirgi yurishiga chiqadi.", "Siz-chi? Temurning o'rnida qishda Xitoyga yo'lga chiqarmidingiz?",
       "Ha yoki yo'q:", "izohda yozing."]
assert len(segs) == len(TXT) == 40, (len(segs), len(TXT))
OFF = 0.4 - ww[0]['s']

# ===== v3 (user, 2026-12-06): clean film cut after @historyofuzb (measured: hard cuts, no text on clips, natural speed;
# voice warm and compressed, no echo; underneath only a low ambient bed, no melody). NO recap, NO subtitles, NO slow motion,
# NO dust/vignette/bars. Every Veo clip once, at normal speed. "Buzing!" 1 lands on Temur's pointing (clip 4 at 2.3 s),
# "Buzing!" 2 on the bricks crashing (clip 2 at 0.3 s).
OFF = 0.4 - ww[0]['s']
T = lambda raw: raw + OFF
SS = lambda n: T(ww[segs[n - 1][0]]['s'])
SE = lambda n: T(ww[segs[n - 1][-1]]['e'])
ASK_END = SE(40) + 0.4
TOTAL = ASK_END + 3.2
v = load(root / 'public/audio9/all_raw.mp3'); out = np.zeros(int((TOTAL + 1) * SR)); o = int(OFF * SR); out[o:o + len(v)] += v[:len(out) - o]
(root / 'public/voice9').mkdir(exist_ok=True); save(root / 'public/voice9/voice_p9.wav', out)
dur = {f.stem: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout)
       for f in (root / 'public/v9').glob('*.mp4')}
d0 = dur['0']
spec = [(0.0, '0', 0.0, 'elchi darvozada (8-qism oxiridan)'),
        (d0, '4', 2.3 - (SS(2) + 0.1 - d0), 'Temur: Buzing! (qo\'l cho\'zish shu so\'zda)'),
        (None, '1', 0.0, 'yurishdan qaytib'),
        (SS(6) - 0.3, '2', 0.0, 'Buzing! 2: g\'isht quladi; amaldor'),
        (SS(9) - 0.1, '3', 1.0, 'qaytgan; elchi dabdaba'),
        (SS(11) - 0.1, '16', 0.0, 'yangi urush; kimga qarshi; tekshiradi'),
        (None, '14', 0.0, 'kotiblar, dorga'),
        (SS(16) - 0.1, '15', 0.0, 'hukm to\'y kuni; Konigil; Ulug\'bek'),
        (None, '13', 0.0, 'chodir, ichi baxmal'),
        (None, '12', 0.0, 'jirafa'),
        (SS(22) - 0.1, '11', 0.0, 'fillar, tangalar'),
        (SS(25) - 0.1, '10', 0.0, 'elchi to\'yda, zarbof'),
        (SS(27) - 0.1, '5', 0.0, 'ichmasin'),
        (SS(30) - 0.1, '6', 0.0, 'lashkar, aravalar, elchilar'),
        (SS(34) - 0.1, '8', 0.0, 'Xitoy; qulash bo\'lmasin'),
        (None, '9', 0.0, 'qish; savol; obuna (oxirgi kadr to\'xtaydi)')]
USABLE = {'1': 6.0}
# a None start = right when the previous clip runs out (natural speed, no slow motion)
for k, (t0, src, cin, tag) in enumerate(spec):
    if t0 is None:
        p = spec[k - 1]; spec[k] = (p[0] + USABLE.get(p[1], dur[p[1]]) - p[2], src, cin, tag)
starts = [s[0] for s in spec] + [TOTAL]
(root / 'public/v9u').mkdir(exist_ok=True)
GRADE = 'eq=contrast=1.06:saturation=1.04:gamma=0.98,colorbalance=rs=0.02:bs=-0.02:rh=0.02:bh=-0.03'
shots, veo = [], []
for k, (t0, src, cin, tag) in enumerate(spec):
    t1 = starts[k + 1]; d = t1 - t0; avail = USABLE.get(src, dur[src]) - cin
    if d > avail + 0.05 and k < len(spec) - 1:
        raise SystemExit(f'shot {k} ({src}) needs {d:.2f}s but the clip has {avail:.2f}s')
    name = f'{src}_v3'
    vf = f'scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0,{GRADE},fps=30'
    if d > avail: vf += f',tpad=stop_mode=clone:stop_duration={d - avail + 0.5:.2f}'   # last shot: hold the final frame
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(cin), '-t', str(min(avail, d + 0.1)), '-i', str(root / f'public/v9/{src}.mp4'),
                    '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(root / f'public/v9u/{name}.mp4')], check=True)
    shots.append(dict(t0=round(t0, 3), t1=round(t1, 3), src=f'v9u/{name}.mp4', tag=tag))
    veo.append((t0, src, cin, min(d, avail)))

# ---------- Veo sound ----------
ve = np.zeros((int((TOTAL + 1) * SR), 2))
LOUD = {'2': 0.9, '11': 0.7, '12': 0.6, '6': 0.6, '9': 0.8, '0': 0.6, '1': 0.6}
for t0, src, cin, d in veo:
    a = load(root / f'public/v9/{src}.mp4', 2)[int(cin * SR):int((cin + d) * SR)]
    if not len(a): continue
    n = len(a); r = np.minimum(1, np.minimum(np.arange(n) / (0.04 * SR), (n - np.arange(n)) / (0.12 * SR)))[:, None]
    s = int(t0 * SR); ve[s:s + n] += (a * r * LOUD.get(src, 0.45))[:len(ve) - s]
with wave.open(str(root / 'edit/veo9.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(ve, -1, 1) * 32767).astype('<i2').tobytes())

# ---------- overlays: almost none ----------
over = [dict(k='tag', t0=0.0, t1=3.2, text="AMIR TEMUR · 9-QISM"),
        dict(k='countdown', t0=round(SS(37), 3), t1=round(SE(37) + 0.4, 3), text="5 OY"),
        dict(k='q', t0=round(SS(38) - 0.2, 3), t1=round(ASK_END, 3), pop=36),
        dict(k='subend', t0=round(ASK_END, 3), t1=round(TOTAL, 3), text="TEZ ORADA 10-QISM")]
(root / 'src/edit_p9.json').write_text(json.dumps(dict(fps=30, end=round(TOTAL, 3), clean=1, shots=shots, over=over), ensure_ascii=False), encoding='utf-8')
tap = ASK_END + 26 / 30
(root / 'edit/sfx_plan_p9.json').write_text(json.dumps(dict(total=round(TOTAL + 2, 2), items=[dict(k='click', t=round(tap - 0.02, 3)), dict(k='bell', t=round(tap + 0.12, 3))])))

# ---------- low ambient bed (no melody, no drums): what the reference has under the voice (measured: strong 60-100 Hz) ----------
n = int((TOTAL + 1) * SR); x = np.arange(n) / SR; rng = np.random.default_rng(3)
bed = np.zeros(n)
for f0, g in ((36.7, 1.0), (55.0, 0.7), (73.4, 0.45), (110.0, 0.18)):          # D1 A1 D2 A2: open fifths, very low
    bed += g * np.sin(2 * np.pi * f0 * x + 2 * np.sin(2 * np.pi * 0.07 * x))
air = rng.standard_normal(n)
for k in (200, 200, 200): air = np.convolve(air, np.ones(k) / k, 'same')
bed = bed / 2.3 + air * 6
swell = 0.75 + 0.25 * np.sin(2 * np.pi * x / 23.0)
bed *= swell * np.minimum(1, np.minimum(x / 3.0, (TOTAL - x).clip(0) / 3.0))
bed /= np.max(np.abs(bed)) / 0.5
with wave.open(str(root / 'edit/music_p9.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([bed, bed], 1) * 32767).astype('<i2').tobytes())
L = [s['t1'] - s['t0'] for s in shots]
print('total %.1fs | shots %d, avg %.2fs, min %.2fs, max %.2fs' % (TOTAL, len(shots), TOTAL / len(shots), min(L), max(L)))
for s in shots: print('%6.2f %5.2f %-14s %s' % (s['t0'], s['t1'] - s['t0'], s['src'], s['tag']))
