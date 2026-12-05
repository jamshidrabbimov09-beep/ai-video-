"""9-qism: rasm promptlari + har biriga Veo 3 harakat prompti. prompts/9-seriya_rasm_promptlari.md, _flow_paketlar.md, _kmstudio.txt, _veo.md.
Referenslar: T = Temur (p1img/i04.jpg), E = elchi (8-qism p32.jpg: Klavixo Samarqand darvozasida)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SUF = ("Cinematic photorealistic film still, year 1404, Samarkand, Timurid empire, historically accurate clothing and architecture, "
       "soft natural light, rich colours, readable shadows, shallow depth of field, film grain, no text, no modern objects, no firearms, "
       "no European crowns, no gore, vertical 9:16.")
T = ("the man from the first reference image (Temur, about 68 years old, beard almost white, rounded brimless black felt cap with no brim, "
     "dark crimson silk robe with a gold-embroidered collar, leather belt with gold plaques)")
E = ("the man from the second reference image (the Castilian ambassador, about 40, short dark beard, black velvet doublet and cloak, "
     "flat black hat, a gold chain on his chest)")
P = [  # (blok, referens, rasm prompti, Veo harakat prompti)
 ("A", "E", f"{E} stands in a dusty Samarkand street and looks up in surprise at a huge mosque being torn down, workers on scaffolding, bricks and dust falling.",
  "Slow push-in towards the ambassador's face, dust drifting in the sunlight, workers moving in the background."),
 ("B", "T", f"{T} stands before the tall new portal of a great Friday mosque of blue tiles in Samarkand, looking up, frowning, courtiers behind him.",
  "Slow tilt up from Temur's face to the huge blue-tiled portal, light wind moving the robes."),
 ("B", "-", "The entrance door at the bottom of a huge blue-tiled mosque portal looks small and narrow, nervous master builders in turbans standing beside it, summer sun.",
  "Slow dolly forward towards the narrow door, builders shifting nervously."),
 ("B", "T", f"Close-up of {T} pointing with his whole arm and shouting a command, anger in his face, courtiers bowing in fear.",
  "Temur raises his arm and points, his mouth opening in a shout, quick small camera push-in."),
 ("B", "-", "Workers pulling down the upper part of a mosque portal with long ropes, bricks and tiles crashing down, a cloud of dust, Samarkand.",
  "Ropes tighten, bricks fall and dust bursts outward, camera slowly pulls back."),
 ("B", "-", "Two guards bind the wrists of a frightened official in a white turban and a rich robe with rope, the mosque construction behind him.",
  "Guards tighten the rope, the official looks around in panic, slight handheld feel."),
 ("B3", "T", f"{T} rides in triumph through a Samarkand street, crowds cheering, banners, petals thrown, golden afternoon light.",
  "Tracking shot alongside Temur's horse, crowds waving, petals floating."),
 ("B3", "TE", f"In a garden pavilion with tiled columns, {E} bows and presents gifts of rich cloth and silver vessels to {T} seated on cushions.",
  "The ambassador bows slowly, servants unfold the cloth, gentle camera arc around them."),
 ("B3", "T", f"Night: {T} alone over a large parchment map on a low table lit by candles, his finger resting on the far east, secret thoughts.",
  "Candle flames flicker, slow push-in to Temur's eyes as his finger slides east on the map."),
 ("C", "T", f"In a madrasa courtyard {T} sits and questions two kneeling senior scribes in white turbans with open account books, guards around.",
  "Slow push-in, one scribe trembles and lowers his head, pages of the book move in the wind."),
 ("C", "-", "Close-up of the terrified faces of two senior scribes in white turbans, sweat on their foreheads, guards' hands on their shoulders.",
  "Very slow push-in, the scribes swallow and glance at each other."),
 ("C", "-", "At dawn, at the far edge of a festive meadow full of tents, two empty wooden gallows stand as dark silhouettes, ravens on them, mist.",
  "Static wide shot, mist drifting, a raven takes off."),
 ("D", "-", "Aerial view of the Konigil meadow near Samarkand: a huge city of white and coloured tents along a river, autumn trees, banners, thousands of people.",
  "Slow aerial glide forward over the tent city, banners waving."),
 ("D", "-", "A 10-year-old Timurid prince (young Ulugh Beg) in a festive gold brocade robe and small white turban, shy proud smile, wedding lanterns behind him.",
  "The boy looks up and smiles, lanterns sway softly, slow push-in."),
 ("D", "-", "A gigantic twelve-sided tent of red wool with gilded poles and silk ropes on a green meadow, crowds arriving, festive flags.",
  "Slow upward crane shot revealing the full size of the tent."),
 ("D", "-", "Inside the gigantic tent: velvet walls, twelve gold-covered columns, thousands of guests on carpets, golden light, musicians.",
  "Slow dolly forward between the golden columns, guests turning their heads."),
 ("D", "-", "An Egyptian envoy in Mamluk robes and turban leads a tall giraffe across the festive meadow, the crowd staring in amazement.",
  "The giraffe walks forward calmly, its neck swaying, people step back and point."),
 ("D", "-", "Nine ostriches run across the festive meadow among the tents, children laughing and chasing them, guards smiling.",
  "Ostriches run past the camera, children chase them, dust kicked up."),
 ("D", "-", "War elephants dressed for a feast with embroidered silk cloths, gilded howdahs and bells, standing in a row before the great tent.",
  "The elephants sway and lift their trunks, bells and tassels swinging."),
 ("D", "-", "Gold and silver coins showered from above over a cheering crowd at a feast, coins falling like autumn leaves, golden backlight.",
  "Slow motion: coins tumble and glitter as they fall, hands reach up."),
 ("E", "E", f"{E} sits among foreign envoys on carpets inside the great tent, looking around in wonder at the splendour, golden light.",
  "Slow arc around the ambassador as he looks up at the golden columns."),
 ("E", "E", f"Servants place a gold-woven robe and a golden belt on {E}, other envoys in the background receiving robes too.",
  "The robe is lifted onto his shoulders, the gold thread glints, gentle push-in."),
 ("F", "T", f"{T} on a throne in the great tent raises his hand: the music stops, guests freeze, cups lowered, sudden silence.",
  "Temur slowly raises his hand, the guests stop and turn towards him, camera pushes in."),
 ("F", "-", "Officers with notebooks count long lines of soldiers on a parade field, banners with horse-tail standards, autumn.",
  "Slow lateral tracking shot along the lines of soldiers, officers writing."),
 ("F", "-", "Thousands of carts loaded with sacks of grain in a long column leaving Samarkand on a dusty road, oxen and camels.",
  "Slow aerial pull-back revealing the endless column of carts."),
 ("F", "E", f"{E} and other envoys ride out of a great tiled city gate of Samarkand, the ambassador looking back over his shoulder.",
  "The riders move away from camera through the gate, the ambassador turns his head back."),
 ("G", "T", f"{T} stands over a large map, his hand moving east across mountains and deserts towards China, determined face, candlelight.",
  "Close push-in on the hand sliding east across the map, then tilt up to Temur's eyes."),
 ("G", "-", "At dusk, old men and women in a Samarkand street pray with raised palms, looking worried towards the glowing festive tents in the distance.",
  "Slow push-in on the praying elders, lanterns flicker in the distance."),
 ("H", "T", f"A blizzard on a frozen steppe: a huge army column marches in deep snow, {T} on horseback wrapped in heavy furs at its head, grim.",
  "Snow blows across the frame, the column moves slowly forward, camera low in the snow."),
 ("cover", "T", f"Cover: close-up portrait of {T}, stern commanding face, his hand raised in an order, a half-demolished blue mosque portal and dust behind him, empty space at the top and bottom for a title.",
  "(muqova: video kerak emas)"),
]
md = [f"# 9-qism: rasm promptlari ({len(P)} ta) va Veo 3 harakat promptlari\n",
      "Fayl nomlari: q01.jpg ... q%02d.jpg (oxirgisi muqova). Referenslar: T = Temur (`video/public/p1img/i04.jpg`), E = elchi (`video/public/p8img/p32.jpg`). Avval T, keyin E." % len(P),
      "1-kadr (ko'prik) uchun 8-qismning p32 rasmi va eslatma uchun 8-qism videosi ishlatiladi: ular uchun prompt kerak emas.",
      "Veo: har rasmni 'rasmdan video' qilib, `9-seriya_veo.md` dagi promptni qo'ying (harakat + tovush). Veo tovushi qoladi, nutq va musiqasiz.\n"]
for i, (b, r, p, v) in enumerate(P, 1):
    md += [f"## q{i:02d} (blok {b}, referens: {r})", "Rasm:", "```", f"{p} {SUF}", "```", "Veo:", "```", v + " Cinematic, smooth, realistic motion, no text, no camera shake.", "```", ""]
open(os.path.join(ROOT, 'prompts/9-seriya_rasm_promptlari.md'), 'w', encoding='utf-8').write("\n".join(md))
open(os.path.join(ROOT, 'prompts/9-seriya_kmstudio.txt'), 'w', encoding='utf-8').write("\n".join(f"{p} {SUF}" for _, _, p, _ in P) + "\n")
pk = ["# 9-qism: Flow uchun, ketma-ket 5 tadan (har prompt to'liq, alohida)\n",
      "T = `i04.jpg` (Temur), E = 8-qism `p32.jpg` (elchi). Har paketga yozilgan referenslarni biriktiring, avval T, keyin E. Rasmlarni ZIP qilib yuboring.\n"]
for a in range(0, len(P), 5):
    grp = P[a:a + 5]
    refs = [x for x in ("T", "E") if any(x in g[1] for g in grp)]
    pk += [f"**{a + 1}–{a + len(grp)}** (referens: {', '.join(refs) or '-'})", "```"]
    pk += [f"{a + i}. {p} {SUF}\n" for i, (_, _, p, _) in enumerate(grp, 1)]
    pk += ["```", ""]
open(os.path.join(ROOT, 'prompts/9-seriya_flow_paketlar.md'), 'w', encoding='utf-8').write("\n".join(pk))
vv = ["# 9-qism: Veo 3 harakat + tovush promptlari (rasm raqami = q raqami).\nVeo'ning o'z tovushi (jang, olomon, shamol, tuyoq) QOLADI, nutq va musiqasiz; hikoyachi ovozi va gapiruvchi odamlar alohida (foydalanuvchi, 2026-12-05).\n",
      "0. (KO'PRIK, boshlang'ich kadr: 8-qism p32.jpg) The ambassador on horseback rides slowly forward towards the camera in front of the great tiled gate of Samarkand, his retinue behind him, banners moving in the wind, he looks up in wonder. Cinematic, smooth, realistic motion, no text, no camera shake. Audio: hooves on stone, wind, distant city murmur; no speech, no dialogue, no music.\n"]
SND = {1: 'dust, falling bricks, distant hammering, street murmur', 2: 'wind, distant city sounds', 3: 'quiet nervous murmur, wind', 4: 'a short sharp shout of command, gasps of courtiers', 5: 'ropes creaking, bricks crashing, dust rush', 6: 'rope tightening, frightened breathing', 7: 'cheering crowd, hooves on stone, drums', 8: 'soft rustle of silk, garden birds, fountain', 9: 'candle crackle, night insects', 10: 'pages turning, wind in the courtyard', 11: 'heavy breathing, silence', 12: "wind, a raven's caw", 13: 'distant festive crowd, river, wind', 14: 'festive music far away, lanterns creaking', 15: 'flags flapping, crowd murmur', 16: 'murmur of thousands, soft string music far away', 17: 'crowd gasps, giraffe hooves on grass', 18: 'children laughing, ostrich footsteps', 19: 'elephant trumpet, bells jingling', 20: 'coins clinking and falling, cheering', 21: 'murmur of the feast, soft music far away', 22: 'rustle of brocade, quiet voices', 23: 'music stops abruptly, silence, a cup set down', 24: 'marching feet, banners flapping', 25: 'cart wheels creaking, oxen, wind', 26: 'hooves on stone, wind through the gate', 27: 'candle crackle, map paper rustle', 28: 'quiet murmured prayers, distant festive drums', 29: 'howling blizzard wind, hooves in snow'}
vv += [f"{i}. {v} Cinematic, smooth, realistic motion, no text, no camera shake. Audio: {SND[i]}; no speech, no dialogue, no music.\n" for i, (_, _, _, v) in enumerate(P[:-1], 1)]
open(os.path.join(ROOT, 'prompts/9-seriya_veo.md'), 'w', encoding='utf-8').write("\n".join(vv))
print(len(P))
