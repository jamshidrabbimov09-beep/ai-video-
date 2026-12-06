"""Part 9 "Elchi va to'y" v2 (2026-12-06): film style, no subtitles, recap at the start, every Veo clip once, new music only.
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
# ===== v2 (user, 2026-12-06): film style. No subtitles. "Previously" recap at the very start (Part 8 picture without its subtitles,
# Part 8 narrator voice only: the old series song is dropped), then a title card, then the story. Every Veo clip used ONCE, cut to the
# sentence it illustrates; Temur's pointing lands exactly on the shout; clip 1 only up to 6 s (later the horse walks backwards).
P8V = root / 'public/audio8/all_raw.mp3'
RECAP = [(8.15, 10.6), (108.55, 110.75), (103.45, 106.25)]    # Part 8 timeline; its narrator raw time = timeline - 0.3
RGAP = 0.12
INTRO = sum(b - a for a, b in RECAP) + RGAP * 2               # recap length
TITLE = 2.3                                                    # title card over the start of the bridge clip
OFF = INTRO + 1.5 - ww[0]['s']                                 # narration starts 1.5 s into the title card
T = lambda raw: raw + OFF
SS = lambda n: T(ww[segs[n - 1][0]]['s'])
SE = lambda n: T(ww[segs[n - 1][-1]]['e'])
ASK_END = SE(40) + 0.4
TOTAL = ASK_END + 3.2

# ---------- voice: Part 8 lines for the recap + Part 9 narration ----------
out = np.zeros(int((TOTAL + 1) * SR))
v8 = load(P8V); t = 0.0
for a, b in RECAP:
    piece = v8[int((a - 0.3) * SR):int((b - 0.3) * SR)]
    s = int(t * SR); out[s:s + len(piece)] += piece; t += (b - a) + RGAP
v = load(root / 'public/audio9/all_raw.mp3'); o = int(OFF * SR); out[o:o + len(v)] += v[:len(out) - o]
(root / 'public/voice9').mkdir(exist_ok=True); save(root / 'public/voice9/voice_p9.wav', out)

# ---------- shots ----------
USABLE = {'1': 6.0}
spec = [  # (timeline start, source, clip in-point, tag)
    (0.0, 'R1', 0, 'oldingi qismda: Boyazid'), (None, 'R2', 0, "oldingi qismda: to'n"), (None, 'R3', 0, 'oldingi qismda: yaxshilik'),
    (INTRO, '0', 0.0, 'title card, elchi darvozada'),
    (SS(2) - 0.15, 'BLACK', 0, 'BUZING! / 1404 SAMARQAND on black'),
    (SS(4) - 0.1, '1', 0.0, 'yurishdan qaytib'),
    (SS(6) - 0.1 - 2.3 + 0.4, '4', 0.0, 'masjid: pointing lands on the shout'),
    (SS(8) - 0.1, '2', 0.4, 'buzish, amaldor hibsga'),
    (SS(9) - 0.1, '3', 1.2, "qaytgan; elchi dabdabani ko'radi"),
    (SS(11) - 0.1, '16', 0.0, 'yangi urush; kimga qarshi'),
    (SS(13) - 0.1, '14', 0.0, 'kotiblar, dorga'),
    (SS(16) - 0.1, '15', 0.0, "hukm to'y kuni; Konigil"),
    (SS(18) - 0.1, '13', 0.0, "Ulug'bek, chodir, ichi baxmal"),
    (SS(21) - 0.1, '12', 0.0, 'jirafa'),
    (SS(22) - 0.1, '11', 0.0, 'fillar, tangalar'),
    (SS(25) - 0.1, '10', 1.0, "elchi to'yda, zarbof"),
    (SS(27) - 0.1, '5', 0.0, 'ichmasin'),
    (SS(30) - 0.1, '6', 0.0, 'lashkar, aravalar, elchilar ketadi'),
    (SS(34) - 0.1, '8', 0.0, "Xitoy; qulash bo'lmasin"),
    (SS(37) - 0.1, '9', 0.0, 'keyingi qism, savol, obuna'),
]
t = 0.0
for i, (a, b) in enumerate(RECAP):
    spec[i] = (t, f'R{i + 1}', 0, spec[i][3]); t += (b - a) + RGAP
starts = [s[0] for s in spec] + [TOTAL]
dur = {f.stem: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout)
       for f in (root / 'public/v9').glob('*.mp4')}
(root / 'public/v9u').mkdir(exist_ok=True)
shots, veo = [], []
for k, (t0, src, cin, tag) in enumerate(spec):
    t1 = starts[k + 1]; d = t1 - t0
    if src == 'BLACK':
        shots.append(dict(t0=round(t0, 3), t1=round(t1, 3), src='', black=1, tag=tag)); continue
    if src.startswith('R'):
        shots.append(dict(t0=round(t0, 3), t1=round(t1, 3), src=f'v9u/rec{src[1]}.mp4', rec=1, tag=tag)); continue
    avail = USABLE.get(src, dur[src]) - cin
    last = k == len(spec) - 1
    rate = 1.0 if avail >= d + 0.45 else max(0.5 if last else 0.7, avail / (d + 0.45))
    name = f'{src}_{k:02d}'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(cin), '-t', str(min(avail, (d + 0.45) * rate)), '-i', str(root / f'public/v9/{src}.mp4'),
                    '-vf', f'setpts={1 / rate:.4f}*PTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0,fps=30', '-an',
                    '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(root / f'public/v9u/{name}.mp4')], check=True)
    shots.append(dict(t0=round(t0, 3), t1=round(t1, 3), src=f'v9u/{name}.mp4', rate=round(rate, 3), tag=tag))
    veo.append((t0, src, cin, min(d + 0.3, avail), rate))

# ---------- Veo sound (slowed clips keep their sound at normal speed, just shorter) ----------
ve = np.zeros((int((TOTAL + 1) * SR), 2))
LOUD = {'2': 0.8, '11': 0.7, '12': 0.6, '6': 0.6, '9': 0.7, '0': 0.6}
for t0, src, cin, d, rate in veo:
    a = load(root / f'public/v9/{src}.mp4', 2)[int(cin * SR):int((cin + d * rate) * SR)]
    if not len(a): continue
    n = len(a); r = np.minimum(1, np.minimum(np.arange(n) / (0.15 * SR), (n - np.arange(n)) / (0.4 * SR)))[:, None]
    s = int((t0 - 0.4) * SR); s = max(0, s); ve[s:s + n] += (a * r * LOUD.get(src, 0.45))[:len(ve) - s]
with wave.open(str(root / 'edit/veo9.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(ve, -1, 1) * 32767).astype('<i2').tobytes())

# ---------- overlays: no subtitles ----------
over = [dict(k='recaptag', t0=0.1, t1=round(INTRO - 0.1, 3), text="OLDINGI QISMDA"),
        dict(k='title9', t0=round(INTRO, 3), t1=round(INTRO + TITLE, 3), text="AMIR TEMUR", sub="9-QISM · ELCHI VA TO'Y"),
        dict(k='timeline', t0=round(INTRO, 3), t1=round(INTRO + TITLE, 3), year=1404),
        dict(k='hook', t0=round(SS(2) - 0.12, 3), t1=round(SS(3) - 0.15, 3), text="BUZING!", sub="", y=820),
        dict(k='date', t0=round(SS(3) - 0.1, 3), t1=round(SS(4) - 0.15, 3), text="1404", sub="SAMARQAND", sub_t=0.3, y=800),
        dict(k='countdown', t0=round(SS(37), 3), t1=round(SE(37) + 0.4, 3), text="5 OY")]
q0 = SS(38)
over.append(dict(k='q', t0=round(q0 - 0.2, 3), t1=round(ASK_END, 3), pop=36))
over.append(dict(k='subend', t0=round(ASK_END, 3), t1=round(TOTAL, 3), text="TEZ ORADA 10-QISM"))
for a, b in ((SS(14), SE(15) + 0.3), (SS(35), SE(36) + 0.4)):
    over.append(dict(k='bars', t0=round(a, 3), t1=round(b, 3)))
(root / 'src/edit_p9.json').write_text(json.dumps(dict(fps=30, end=round(TOTAL, 3), intro=round(INTRO, 3), shots=shots, over=over), ensure_ascii=False), encoding='utf-8')

# ---------- accents ----------
sfx = [dict(k='whoosh', t=0.0), dict(k='whoosh', t=round(INTRO - 0.35, 3)), dict(k='boom', t=round(INTRO, 3)),
       dict(k='boom', t=round(SS(2) - 0.12, 3)), dict(k='boom', t=round(SS(15), 3)), dict(k='boom', t=round(SS(28), 3)),
       dict(k='heart', t=round(SS(35), 3), dur=round(SE(36) - SS(35) + 0.5, 3)), dict(k='boom', t=round(SS(37), 3))]
tap = ASK_END + 26 / 30
sfx += [dict(k='click', t=round(tap - 0.02, 3)), dict(k='bell', t=round(tap + 0.12, 3))]
(root / 'edit/sfx_plan_p9.json').write_text(json.dumps(dict(total=round(TOTAL + 2, 2), items=sfx)))

# ---------- music: NEW track only (user, 2026-12-06: the old series song is dropped). edit/music9_new.(mp3|wav) if present ----------
newm = [p for p in (root / 'edit/music9_new.mp3', root / 'edit/music9_new.wav') if p.exists()]
m2 = np.zeros((int((TOTAL + 1) * SR), 2))
if newm:
    mu = load(newm[0], 2)[:len(m2)]; m2[:len(mu)] = mu
    f = int(2.5 * SR); m2[-f:] *= np.linspace(1, 0, f)[:, None]
with wave.open(str(root / 'edit/music_p9.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m2, -1, 1) * 32767).astype('<i2').tobytes())
print('music:', newm[0].name if newm else 'NONE (silent until the new track arrives)')
L = [s['t1'] - s['t0'] for s in shots]
print('total %.1fs | intro %.1fs | shots %d, avg %.2fs, min %.2fs, max %.2fs' % (TOTAL, INTRO, len(shots), TOTAL / len(shots), min(L), max(L)))
for s in shots: print('%6.2f %5.2f %-16s %s %s' % (s['t0'], s['t1'] - s['t0'], s['src'], s.get('rate', ''), s['tag']))
