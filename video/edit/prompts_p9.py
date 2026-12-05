"""9-qism v2 (2026-12-05): HAMMA KADR VIDEO, lekin kam: 15 ta rasm -> 15 ta Veo klip (+ ko'prik klipi + muqova). Har klip ~8-10 s,
ichida 2 ta "zarba" bor, montajda 3-5 s li ikki bo'lakka bo'linadi. 2 daqiqalik qism uchun yetarli.
Referenslar: T = Temur yangi portreti (Gerasimov asosida, oqargan soqol), E = elchi portreti."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SUF = ("Cinematic photorealistic film still, year 1404, Samarkand, Timurid empire, historically accurate clothing and architecture, "
       "soft natural light, rich colours, readable shadows, shallow depth of field, film grain, no text, no modern objects, no firearms, "
       "no crowns, no gore, vertical 9:16.")
T = ("the man from the first reference image (Amir Temur, about 68, grey-white beard, rounded brimless black felt cap, dark crimson silk robe "
     "with a gold-embroidered collar, leather belt with gold plaques)")
E = ("the man from the second reference image (the Castilian ambassador, about 40, short dark beard, black velvet doublet and cloak, "
     "flat black hat, gold chain)")
VE = " Cinematic, smooth realistic motion, no text, no camera shake."
P = [  # (ssenariy bloki, referens, rasm prompti, Veo harakat prompti, Veo tovushi)
 ("B: Buzing!", "T", f"{T} stands before the tall blue-tiled portal of a great new Friday mosque in Samarkand, looking at its small narrow entrance door, frowning, courtiers and master builders behind him.",
  "Temur looks at the narrow door, his face darkens, he raises his arm, points and shouts a command; the courtiers bow in fear. Slow push-in.", "a short angry shout, gasps, wind"),
 ("B: buzish, amaldor", "-", "Workers pull down the upper part of a blue-tiled mosque portal with long ropes, bricks and tiles crash down in dust; in the foreground two guards bind the wrists of a frightened official in a white turban.",
  "Ropes tighten and bricks crash down in a burst of dust, then the camera pans to the guards tying the frightened official's wrists.", "ropes creaking, bricks crashing, rope tightening, frightened breathing"),
 ("B3: g'olib Samarqandda", "T", f"{T} rides in triumph through a Samarkand street of blue domes, crowds cheering, banners, flower petals in the air, golden afternoon light.",
  "Tracking shot beside Temur's horse, the crowd waves, petals float down, Temur nods calmly.", "cheering crowd, hooves on stone, drums"),
 ("B3: elchi sovg'a beradi", "TE", f"In a garden pavilion with tiled columns, {E} bows and presents gifts of rich cloth and silver vessels to {T} seated on cushions.",
  "The ambassador bows deeply, servants unfold the shining cloth, Temur looks at him with a calm, unreadable face. Gentle arc.", "rustle of silk, garden birds, fountain"),
 ("B3: yangi urush, kimga?", "T", f"Night: {T} alone over a large parchment map on a low table lit by candles, his finger resting on the far east, secret thoughts.",
  "Candle flames flicker, the camera pushes in as his finger slides slowly east across the map, then up to his eyes.", "candle crackle, night insects, map paper rustle"),
 ("C: kotiblar hukmi", "T", f"In a madrasa courtyard {T} questions two kneeling senior scribes in white turbans with open account books, guards behind them.",
  "Temur stares at them silently, one scribe trembles and lowers his head, the camera pushes in to their terrified faces.", "pages turning, heavy breathing, wind"),
 ("D: Konigil, ulkan chodir", "-", "Aerial view of the Konigil meadow near Samarkand: a huge city of tents along a river, autumn trees, and in the centre a gigantic twelve-sided tent of red wool with gilded poles.",
  "Slow aerial glide forward over the tent city towards the giant red twelve-sided tent, flags waving.", "distant festive crowd, river, flags flapping"),
 ("D: ichi, Ulug'bek", "T", f"Inside the gigantic tent: velvet walls, twelve gold-covered columns, guests on carpets; in front a 10-year-old prince (young Ulugh Beg) in gold brocade and a small white turban, {T} on a throne behind him.",
  "Dolly forward between the golden columns to the boy, who looks up and smiles shyly; Temur watches proudly behind him.", "murmur of thousands, soft festive strings far away"),
 ("D: jirafa, tuyaqushlar", "-", "An Egyptian envoy in Mamluk robes leads a tall giraffe across the festive meadow, ostriches running behind it, the crowd staring in amazement.",
  "The giraffe walks calmly towards the camera, ostriches run past, children laugh and point.", "crowd gasps, children laughing, hooves on grass"),
 ("D: fillar, tangalar", "-", "Elephants dressed for a feast with embroidered silk cloths and bells stand before the great tent while gold and silver coins rain down over the cheering crowd like autumn leaves.",
  "The elephants lift their trunks, then slow motion: coins tumble and glitter as they fall, hands reach up.", "elephant trumpet, bells, coins clinking, cheering"),
 ("E: elchi to'yda", "E", f"{E} sits among foreign envoys on carpets inside the golden tent, looking around in wonder, servants approach him with a gold-woven robe and a golden belt.",
  "The ambassador looks up at the golden columns, then servants place the gold-woven robe on his shoulders.", "feast murmur, rustle of brocade"),
 ("F: hech kim ichmasin!", "T", f"{T} on a throne in the great tent raises his hand: the music stops, guests freeze, cups lowered, sudden silence.",
  "Temur slowly raises his hand, the guests freeze and turn to him, the camera pushes in to his stern face.", "music stops abruptly, silence, a cup set down"),
 ("F: qo'shin, aravalar, elchilar ketadi", "E", f"Thousands of carts loaded with grain leave Samarkand on a dusty road, soldiers counted by officers with notebooks, and {E} with other envoys rides out of the tiled city gate, looking back.",
  "Aerial pull-back over the endless column of carts and soldiers, then the ambassador at the gate turns his head back.", "cart wheels creaking, marching feet, hooves, wind"),
 ("G: Xitoy; qulash bo'lmasin", "T", f"{T} stands over a large map, his hand moving east across mountains and deserts towards China; behind him through the tent opening, worried old people pray at dusk.",
  "His hand slides east across the map, then rack focus to the praying elders in the dusk behind him.", "map rustle, quiet murmured prayers, distant drums"),
 ("H: keyingi qism", "T", f"A blizzard on a frozen steppe: a huge army column marches in deep snow, {T} on horseback wrapped in heavy furs at its head, grim.",
  "Snow blows across the frame, the column moves slowly forward, camera low in the snow.", "howling blizzard wind, hooves in snow"),
 ("muqova", "T", f"Cover: close-up portrait of {T}, stern commanding face, his hand raised in an order, a half-demolished blue mosque portal and dust behind him, empty space at the top and bottom for a title.",
  None, None),
]
md = [f"# 9-qism v2: {len(P) - 1} ta rasm + muqova, {len(P) - 1} ta Veo klip (+ ko'prik klipi)\n",
      "Fayl nomlari: q01 ... q%02d (q%02d = muqova). T = Temur yangi portreti, E = elchi portreti (`prompts/9-seriya_elchi_portret.md`). Avval T, keyin E.\n" % (len(P), len(P))]
for i, (b, r, p, v, a) in enumerate(P, 1):
    md += [f"## q{i:02d} — {b} (referens: {r})", "Rasm:", "```", f"{p} {SUF}", "```"]
    if v: md += ["Veo:", "```", f"{v}{VE} Audio: {a}; no speech, no dialogue, no music.", "```"]
    md += [""]
open(os.path.join(ROOT, 'prompts/9-seriya_rasm_promptlari.md'), 'w', encoding='utf-8').write("\n".join(md))
open(os.path.join(ROOT, 'prompts/9-seriya_kmstudio.txt'), 'w', encoding='utf-8').write("\n".join(f"{p} {SUF}" for _, _, p, _, _ in P) + "\n")
pk = ["# 9-qism v2: RASMLAR, Flow uchun 4 paket (16 ta: 15 kadr + muqova)\n",
      "T = Temur yangi portreti, E = elchi portreti. Har paketga yozilgan referenslarni biriktiring, avval T, keyin E. Rasmlarni ZIP qilib yuboring.\n"]
for a0 in range(0, len(P), 4):
    grp = P[a0:a0 + 4]
    refs = [x for x in ("T", "E") if any(x in g[1] for g in grp)]
    pk += [f"**{a0 + 1}–{a0 + len(grp)}** (referens: {', '.join(refs) or '-'})", "```"]
    pk += [f"{a0 + i}. {p} {SUF}\n" for i, (_, _, p, _, _) in enumerate(grp, 1)]
    pk += ["```", ""]
open(os.path.join(ROOT, 'prompts/9-seriya_flow_paketlar.md'), 'w', encoding='utf-8').write("\n".join(pk))
vv = ["# 9-qism v2: VIDEO, Veo 3 \"rasmdan video\" (16 ta klip). Rasm raqami = klip raqami. Veo tovushi qoladi (nutq va musiqasiz).\n",
      "0. KO'PRIK (boshlang'ich kadr: 8-qism `p32.jpg`): The ambassador on horseback rides slowly towards the camera in front of the great tiled gate of Samarkand, his retinue behind him, banners moving in the wind, he looks up in wonder." + VE + " Audio: hooves on stone, wind, distant city murmur; no speech, no dialogue, no music.\n"]
vv += [f"{i}. ({b}) {v}{VE} Audio: {a}; no speech, no dialogue, no music.\n" for i, (b, _, _, v, a) in enumerate(P, 1) if v]
open(os.path.join(ROOT, 'prompts/9-seriya_veo.md'), 'w', encoding='utf-8').write("\n".join(vv))
print(len(P))
