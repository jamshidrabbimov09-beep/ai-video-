"""Part 9 "Elchi va to'y" (2026-12-05): FIRST ALL-VIDEO PART (Veo 3 clips, public/v9/N.mp4, N = the user's image number).
Voice public/audio9/all_raw.mp3 used uncut, except a gap after "...hibsga olinadi." for the wordless recap of Part 8 (three real
pieces of the Part 8 export with their own sound, sepia). Sentence times from Whisper (edit/whisper9_words.json, 40 segments),
subtitle text from the approved script (Whisper's Uzbek spelling is unusable), words spread inside each segment by Whisper's word times.
Outputs: public/v9u/*.mp4 (trimmed, 1080x1920), src/edit_p9.json, public/voice9/voice_p9.wav, edit/veo9.wav, edit/music_p9.wav, edit/sfx_plan_p9.json
"""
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
RECAP_AT = (ww[segs[7][-1]]['e'] + ww[segs[8][0]]['s']) / 2   # raw time between "...hibsga olinadi." and "Endi Temur..."
# recap: three real pieces of the Part 8 export (timeline times; Part 8 voice offset +0.3 s on its raw words)
P8 = root / 'exports/part8_asir_sulton_1080p_logosiz.mp4'
RECAP = [(8.15, 10.6), (108.55, 110.75), (103.45, 106.25)]   # "Bu Usmonli sultoni Boyazid", to'n, "Senga yaxshilikdan boshqa..."
GAPI = 0.25
RLEN = sum(b - a for a, b in RECAP) + GAPI * 2 + 0.4
def T(raw):   # raw voice time -> timeline time
    return raw + OFF + (RLEN if raw >= RECAP_AT else 0)
words = []   # (t0, t1, text) on the timeline
for k, (sg, txt) in enumerate(zip(segs, TXT)):
    toks = txt.split(); s0, s1 = ww[sg[0]]['s'], ww[sg[-1]]['e']
    # spread script tokens over the segment in proportion to their length, anchored on Whisper's word starts
    L = [len(t) + 1 for t in toks]; c = np.cumsum([0] + L) / sum(L)
    ws = [ww[i]['s'] for i in sg] + [s1]; wc = np.linspace(0, 1, len(ws))
    for j, t in enumerate(toks):
        a = float(np.interp(c[j], wc, ws)); b = float(np.interp(c[j + 1], wc, ws))
        words.append((T(a), T(b) - 0.02, t))
SS = lambda n: T(ww[segs[n - 1][0]]['s'])
SE = lambda n: T(ww[segs[n - 1][-1]]['e'])
ASK_END = SE(40) + 0.4
TOTAL = ASK_END + 3.2

# ---------- 2. voice with the recap gap ----------
v = load(root / 'public/audio9/all_raw.mp3')
cut = int(RECAP_AT * SR); out = np.zeros(int((TOTAL + 1) * SR))
o = int(OFF * SR); out[o:o + cut] += v[:cut]
o2 = int((RECAP_AT + OFF + RLEN) * SR); rest = v[cut:]; out[o2:o2 + len(rest)] += rest[:len(out) - o2]
(root / 'public/voice9').mkdir(exist_ok=True); save(root / 'public/voice9/voice_p9.wav', out)

# ---------- 3. shots: (clip, in, out) placed from timeline t0 to the next shot ----------
R0 = RECAP_AT + OFF   # timeline start of the recap
spec = [  # (timeline start, source, clip in-point, tag)
    (0.0, '0', 0.0, 'kopriq: elchi darvozada'),
    (SS(2) - 0.15, '4', 3.4, 'hook: Buzing! (Temur points)'),
    (SS(3) - 0.1, '1', 0.0, '1404 yoz, yurishdan qaytib'),
    (T(15.5), '4', 0.0, 'masjidga qaraydi; eshigi tor; Buzing! quring! (points on the shout)'),
    (SS(8) - 0.1, '2', 0.4, 'buzish, amaldor hibsga'),
    (R0, 'R1', 0.0, 'recap 1'), (None, 'R2', 0.0, 'recap 2'), (None, 'R3', 0.0, 'recap 3'),
    (SS(9) - 0.1, '1', 7.0, 'dushmanlarini yengib qaytgan'),
    (SS(10) - 0.1, '3', 2.0, 'elchi dabdabani ko\'radi'),
    (SS(11) - 0.1, '16', 0.0, 'yangi urush; kimga qarshi'),
    (SS(13) - 0.1, '14', 0.0, 'kotiblar'),
    (SS(15) - 0.1, '16', 5.4, 'dorga osishni buyuradi'),
    (SS(16) - 0.1, '15', 0.0, 'hukm to\'y kuni; Konigil'),
    (SS(18) - 0.1, '13', 3.6, 'Ulugbek'),
    (SS(19) - 0.1, '15', 3.8, 'chodir'),
    (SS(20) - 0.1, '13', 0.2, 'ichi baxmal'),
    (SS(21) - 0.1, '12', 0.0, 'jirafa'),
    (SS(22) - 0.1, '11', 0.0, 'fillar, tangalar'),
    (SS(25) - 0.1, '10', 1.4, 'elchi to\'yda, zarbof'),
    (SS(27) - 0.1, '5', 0.0, 'to\'y 2 oy; ichmasin'),
    (SS(30) - 0.1, '6', 0.0, 'lashkar, aravalar, elchilar ketadi'),
    (SS(34) - 0.1, '8', 0.0, 'Xitoy; qulash bo\'lmasin'),
    (SS(36) - 0.1, '13', 4.0, 'qulash bo\'lmasin: Temur va yosh Ulugbek'),
    (SS(37) - 0.1, '9', 0.0, 'keyingi qism: qish'),
    (SS(38) - 0.1, '16', 5.4, 'savol: Temurning o\'rnida'),
    (SS(39) - 0.1, '9', 5.2, 'Ha yoki yo\'q; obuna'),
]
# recap pieces follow each other
t = R0 + GAPI
for i, (a, b) in enumerate(RECAP):
    j = [k for k, s in enumerate(spec) if s[1] == f'R{i + 1}'][0]
    spec[j] = (t, f'R{i + 1}', 0.0, spec[j][3]); t += b - a
END_OF_RECAP = t + GAPI
# the shot after the recap starts the moment the last recap piece ends (no black gap; the voice resumes a beat later)
j9 = [k for k, x in enumerate(spec) if x[3].startswith('dushmanlarini')][0]
spec[j9] = (t, '1', 6.6, spec[j9][3])
starts = [s[0] for s in spec] + [TOTAL]
dur = {}
for f in (root / 'public/v9').glob('*.mp4'):
    dur[f.stem] = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout)
(root / 'public/v9u').mkdir(exist_ok=True)
shots, veo = [], []
for k, (t0, src, cin, tag) in enumerate(spec):
    t1 = starts[k + 1]; d = t1 - t0
    if src.startswith('R'):
        a, b = RECAP[int(src[1]) - 1]
        name = f'rec{src[1]}'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', str(P8),
                        '-vf', 'colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131,eq=contrast=1.05,fps=30',
                        '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                        str(root / f'public/v9u/{name}.mp4')], check=True)
        if t0 + (b - a) < t1: d = b - a   # the gap after the last piece is black
        shots.append(dict(t0=round(t0, 3), t1=round(t0 + (b - a) if src == 'R3' else t1, 3), src=f'v9u/{name}.mp4', rec=1, tag=tag))
        veo.append((t0, f'v9u/{name}.mp4', 0.0, b - a, 1.0))
        continue
    # if the cut runs past the clip, slow it down slightly instead of freezing (never more than 25 %)
    avail = dur[src] - cin
    rate = 1.0 if avail >= d + 0.45 else max(0.75, avail / (d + 0.45))
    name = f'{src}_{k:02d}'
    span = (d + 0.45) * rate
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(cin), '-t', str(span), '-i', str(root / f'public/v9/{src}.mp4'),
                    '-vf', f'setpts={1 / rate:.4f}*PTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0,fps=30', '-an',
                    '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(root / f'public/v9u/{name}.mp4')], check=True)
    shots.append(dict(t0=round(t0, 3), t1=round(t1, 3), src=f'v9u/{name}.mp4', rate=round(rate, 3), tag=tag))
    veo.append((t0, f'v9/{src}.mp4', cin, min(d + 0.3, avail), 0.0))

# ---------- 4. Veo sound + recap sound on one track ----------
ve = np.zeros((int((TOTAL + 1) * SR), 2))
LOUD = {'2': 0.8, '11': 0.7, '12': 0.6, '6': 0.6, '9': 0.7, '0': 0.6}
for t0, path, cin, d, isrec in veo:
    a = load(root / 'public' / path, 2)[int(cin * SR):int((cin + d) * SR)]
    if not len(a): continue
    n = len(a); r = np.minimum(1, np.minimum(np.arange(n) / (0.15 * SR), (n - np.arange(n)) / (0.25 * SR)))[:, None]
    g = 1.0 if isrec else LOUD.get(path.split('/')[-1][:-4], 0.45)
    s = int(t0 * SR); ve[s:s + n] += (a * r * g)[:len(ve) - s]
save(root / 'edit/veo9.wav', ve.reshape(-1), ch=2) if False else None
with wave.open(str(root / 'edit/veo9.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(ve, -1, 1) * 32767).astype('<i2').tobytes())

# ---------- 5. overlays ----------
over = []
over.append(dict(k='tag', t0=0.0, t1=round(SE(1) + 0.3, 3), text="9-QISM · 1404"))
over.append(dict(k='bridge', t0=0.2, t1=round(SE(1) - 0.2, 3), text="8-QISM DAVOMI"))
over.append(dict(k='timeline', t0=0.0, t1=round(SE(1) - 0.3, 3), year=1404))
over.append(dict(k='hook', t0=round(SS(2) - 0.1, 3), t1=round(SE(2) + 1.2, 3), text="BUZING!", sub="", y=760))
over.append(dict(k='recaptag', t0=round(R0 + 0.1, 3), t1=round(END_OF_RECAP - 0.1, 3), text="8-QISMDA"))
over.append(dict(k='countdown', t0=round(SS(37), 3), t1=round(SE(37) + 0.4, 3), text="5 OY"))
q0 = SS(38)
over.append(dict(k='q', t0=round(q0 - 0.2, 3), t1=round(ASK_END, 3), pop=round((SS(38) - q0 + 1.2) * 30)))
over.append(dict(k='subend', t0=round(ASK_END, 3), t1=round(TOTAL, 3), text="TEZ ORADA 10-QISM"))
SKIP_SEGS = {2, 3, 6}   # "Buzing!" twice (hook text / shout) and the year (tag shows 1404) are not subtitled
NOBREAK = ('Temur', 'Temurning', 'katta', 'ikki', "o'n", 'oltin', 'yosh', 'ulkan', 'zarbof', 'hech', 'Ha')
def split_sentence(ts):
    n = len(ts); Lw = [len(t[2]) for t in ts]
    width = lambda i, j: sum(Lw[i:j]) + (j - i - 1)
    if width(0, n) <= 28 and n <= 5: return [ts]
    k = max(2, math.ceil(width(0, n) / 24)); target = width(0, n) / k
    best = {0: (0.0, [])}
    for j in range(1, n + 1):
        cand = None
        for i in range(max(0, j - 5), j):
            if i not in best: continue
            wdt = width(i, j)
            if wdt > 32 and j - i > 1: continue
            c = best[i][0] + (wdt - target) ** 2 + (500 if j - i == 1 else 0) - (80 if ts[j - 1][2].endswith((',', ':')) and j < n else 0) + (400 if j < n and ts[j - 1][2] in NOBREAK else 0)
            if cand is None or c < cand[0]: cand = (c, best[i][1] + [(i, j)])
        if cand: best[j] = cand
    return [ts[i:j] for i, j in best[n][1]]
wi = 0; chunks = []
for k, txt in enumerate(TXT, 1):
    n = len(txt.split()); ts = words[wi:wi + n]; wi += n
    if k in SKIP_SEGS: continue
    # sentence boundaries inside a segment
    cur = []
    for tk in ts:
        cur.append(tk)
        if tk[2].endswith(('.', '?', '!', ':')): chunks += split_sentence(cur); cur = []
    if cur: chunks += split_sentence(cur)
for k, ch in enumerate(chunks):
    t0 = ch[0][0] - 0.04; t1 = ch[-1][1] + 0.22
    if k + 1 < len(chunks): t1 = min(t1, chunks[k + 1][0][0] - 0.06)
    over.append(dict(k='sub', t0=round(t0, 3), t1=round(max(t1, t0 + 0.5), 3), text=' '.join(c[2] for c in ch)))
for a, b in ((SS(2) - 0.15, SE(2) + 1.2), (SS(14), SE(15) + 0.3), (SS(35), SE(36) + 0.4)):
    over.append(dict(k='bars', t0=round(a, 3), t1=round(b, 3)))
(root / 'src/edit_p9.json').write_text(json.dumps(dict(fps=30, end=round(TOTAL, 3), shots=shots, over=over), ensure_ascii=False), encoding='utf-8')

# ---------- 6. sound accents (few: the voice and Veo's own sound carry the scenes) ----------
sfx = [dict(k='boom', t=round(SS(2) - 0.05, 3)), dict(k='whoosh', t=round(R0 - 0.2, 3)), dict(k='whoosh', t=round(END_OF_RECAP - 0.3, 3)),
       dict(k='boom', t=round(SS(15), 3)), dict(k='boom', t=round(SS(28), 3)), dict(k='heart', t=round(SS(35), 3), dur=round(SE(36) - SS(35) + 0.5, 3)),
       dict(k='boom', t=round(SS(37), 3))]
tap = ASK_END + 26 / 30
sfx += [dict(k='click', t=round(tap - 0.02, 3)), dict(k='bell', t=round(tap + 0.12, 3))]
(root / 'edit/sfx_plan_p9.json').write_text(json.dumps(dict(total=round(TOTAL + 2, 2), items=sfx)))

# ---------- 7. music: the series track, silent under the recap (the recap brings Part 8's own music) ----------
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(root / 'edit/music.mp3'), '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
mu = np.frombuffer(raw, dtype='<i2').astype(np.float32).reshape(-1, 2) / 32768
PH, XF = 0.031, 0.75
seg = lambda a, b: mu[int(a * SR):int(b * SR)]
def xjoin(x, y):
    n = int(XF * SR); r = np.linspace(0, 1, n)[:, None]
    return np.concatenate([x[:-n], x[-n:] * np.cos(r * np.pi / 2) + y[:n] * np.sin(r * np.pi / 2), y[n:]])
h = XF / 2; START = 24.0
rep = max(0, math.ceil((TOTAL + START - 13 - 96) / 3.0)) * 3.0
parts = [seg(START + PH, 96 + PH + h)]
if rep > 0: parts.append(seg(36 + PH - h, 36 + rep + PH + h))
parts.append(seg(96 + PH - h, 113))
m2 = parts[0]
for p in parts[1:]: m2 = xjoin(m2, p)
env = np.ones(len(m2)); a0, a1 = int((R0 - 0.3) * SR), int((END_OF_RECAP + 0.3) * SR)
ramp = int(0.4 * SR)
env[a0:a1] = 0.0; env[a0 - ramp:a0] = np.linspace(1, 0, ramp); env[a1:a1 + ramp] = np.linspace(0, 1, ramp)
m2 = m2 * env[:, None]
with wave.open(str(root / 'edit/music_p9.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m2, -1, 1) * 32767).astype('<i2').tobytes())

L = [s['t1'] - s['t0'] for s in shots]
print('total %.1fs | recap %.1fs at %.1f | shots %d, avg %.2fs, min %.2fs, max %.2fs' % (TOTAL, RLEN, R0, len(shots), TOTAL / len(shots), min(L), max(L)))
for s in shots: print('%6.2f %5.2f %-16s %s %s' % (s['t0'], s['t1'] - s['t0'], s['src'], s.get('rate', ''), s['tag']))
