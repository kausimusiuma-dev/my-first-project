#!/usr/bin/env python3
"""Серия 4: картинки под смысловые фразы озвучки (новый вид, не как в серии 3).

Палитра: день и рассвет — песок, изумруд, тёплое золото. Места: андалусский дворик
с фонтаном, сад, пустыня, рынок с латунными весами, горы. Сквозные предметы:
золотое зёрнышко (горчичное зерно из аята 21:47) и латунные весы. Фонаря нет.

P — картинки, которые надо нарисовать: (id, якорь, что на картинке по-русски, промпт).
PLACE — порядок показа под голос: (якорь, источник). Источник — id картинки из P,
'file:<имя>' (готовая картинка в папке картинок) или 'clip:<папка>' (кадры клипа).
Якорь — первые слова фразы так, как они звучат в озвучке.

usage: ep04_pictures.py prompts OUT_DIR [ID ...]   — пишет OUT_DIR/ID.txt с полным промптом
"""
import os, sys

STYLE = ("3D animated feature film style, soft rounded shapes, rich detail, 16:9 widescreen. "
         "Bright warm daylight or golden dawn light, airy and hopeful mood, palette of sand beige, "
         "emerald green and warm gold, clean soft shadows. "
         "No people, no human figures, no faces, no hands, no silhouettes of people, no animals. "
         "No text, no letters, no numbers, no logos, no watermark. "
         "Full-bleed picture that fills the whole frame edge to edge: no borders, no black bars, no letterbox. "
         "Keep the main subject in the middle, away from the very top and bottom edges.")
SEED = ("a tiny glowing golden seed (smooth teardrop-shaped grain, softly shining like warm light, "
        "no face, no eyes)")
SCALE = ("an antique polished brass balance scale with two round pans hanging on fine chains, "
         "engraved geometric Islamic patterns on the beam")
COURT = ("a sunlit Andalusian courtyard with white arches, emerald and gold zellige tiles, "
         "a small marble fountain and potted orange trees")

P = [
    # ---------- крючок (проба 29.12) ----------
    ('Q01', "Dans la vidéo précédente", 'на рассвете на тёплом песке лежит крошечное светящееся золотое зёрнышко, вдали дворик с арками',
     f"Close-up at sunrise: {SEED} resting on smooth warm sand in the foreground, shallow depth of field, "
     f"in the soft-focus background {COURT}, golden morning light rays."),
    ('Q02', "Des actions qui prennent", 'латунные песочные часы на изразцовом бортике дворика, песок почти не сыплется — несколько секунд',
     f"An elegant small brass hourglass standing on a tiled ledge in {COURT}, only a few grains of golden sand "
     f"falling, morning sun, gentle bokeh."),
    ('Q03', "et qui pèsent des montagnes", 'латунные весы во дворике: на левой чаше крошечное зёрнышко, и эта чаша опущена; за весами светится золотая гора',
     f"{SCALE} standing on a marble table in {COURT}. On the left pan lies {SEED}, and the left pan is clearly "
     f"lower than the empty right pan. Behind the arches, far away, a huge glowing golden mountain rises "
     f"against a soft dawn sky."),
    ('Q04', "Ce ne sont pas des astuces", 'старая раскрытая рукопись на резной подставке в светлой галерее с аркадой и апельсиновыми деревьями',
     f"An old open manuscript book with blank cream pages and decorative gold borders, resting on a carved "
     f"wooden stand in a bright arcade of {COURT}, sunbeams and floating dust motes."),
    ('Q05', "Sept actions. La septième", 'величественный хребет из красновато-бурого гранита в золотой час у оазиса с пальмами',
     "A majestic long reddish-brown granite mountain range at golden hour, rising above a calm desert oasis "
     "with palm trees and a few flat-roofed clay houses far away, soft clouds, warm light on the rock faces."),
    ('Q06', "Et à la fin, je te propose", 'семь светящихся золотых зёрнышек в ряд на изумрудном бархате на мраморной ступени',
     "Seven tiny glowing golden seeds lying in a neat straight row on a piece of emerald green velvet on a white "
     "marble step, sunrise light, soft reflections, shallow depth of field."),
    # ---------- весы (аят 21:47) ----------
    ('Q07', "D'abord, une vérité", 'огромные латунные весы одиноко стоят на золотых дюнах на рассвете, лучи света',
     f"{SCALE}, monumental and standing alone on golden sand dunes at dawn, perfectly balanced, wide sky "
     f"with soft clouds and gentle light rays, sense of calm and justice."),
    ('Q08', "Un grain de moutarde", 'макро: одно крошечное горчичное зёрнышко светится золотом на светлом мраморе',
     "Macro close-up of one single tiny round mustard seed glowing softly gold on a pale cream marble surface, "
     "very shallow depth of field, warm creamy bokeh, minimal and calm."),
]


P += [
    # ---------- обложка ----------
    ('COV', "обложка", 'обложка: крупно латунные весы, левая чаша с одним светящимся зёрнышком опущена до упора, за весами огромная сияющая золотая гора; слева сверху чистое небо под надпись',
     f"Dramatic hero shot for a video thumbnail: {SCALE} in the right half of the frame, its left pan pulled far down by {SEED} "
     f"that glows intensely, the empty right pan high up. Behind the scale a gigantic radiant golden mountain fills the right side. "
     f"The left third of the frame is a clean soft dawn sky with a gentle gradient, empty, for a title. High contrast, vivid warm gold "
     f"against deep emerald and sand tones."),
    # ---------- вступление ----------
    ('E01', "Tu peux en faire", 'солнечные часы из мрамора во дворике ранним утром, длинная тень',
     f"A white marble sundial on a pedestal in {COURT} early in the morning, a long soft shadow on its face, fresh light."),
    # ---------- дело 1: два слова ----------
    ('E02', "Action numéro un", 'два светящихся зёрнышка легко парят, как пёрышки, над латунными весами',
     f"Two tiny glowing golden seeds floating weightlessly in the air like feathers above {SCALE}, in {COURT}, morning light."),
    ('E03', "lourdes dans la balance", 'весы: левая чаша с двумя крошечными светящимися зёрнышками опустилась до упора, правая высоко',
     f"{SCALE} on a marble table: the left pan holding two tiny glowing golden seeds is pulled all the way down, the empty right pan "
     f"is high up, golden glow around the seeds, warm courtyard bokeh behind."),
    ('E05', "Rapporté par al-Boukhari", 'старые книги в кожаных переплётах с золотым тиснением в нише библиотеки с резным окном',
     "A row of old leather-bound books with gold-tooled spines (blank, no letters) on a carved cedar shelf inside a library alcove, "
     "sunlight through a carved wooden lattice window."),
    ('E06', "Ces deux paroles sont écrites", 'резной письменный столик: калам, чернильница, чистый пергамент в солнечном луче',
     "A low carved wooden writing desk with a reed pen, a brass inkwell and a sheet of blank cream parchment, a single sunbeam across it."),
    ('E07', "Leur sens", 'величественный восход над бескрайними золотыми дюнами, небо полно света',
     "A majestic sunrise over endless golden desert dunes, the immense sky filled with glorious light rays and soft clouds."),
    ('E08', "Et il y a plus encore", 'небо над двориком переходит от рассвета слева к закату справа — целый день в одной картинке',
     f"Wide view of {COURT} under a sky that shifts from soft pink dawn on the left to golden sunset on the right, a whole day in one picture."),
    ('E09', "ses péchés sont effacés", 'тёмные пятна на мокром песке смывает искрящаяся волна — песок чистый',
     "Dark stains on smooth wet sand at the shoreline being washed away by a gentle sparkling wave, the sand behind it clean and bright."),
    ('E10', "même s'ils étaient comme", 'бескрайнее море в белой пене до самого горизонта под ярким солнцем',
     "A vast sea covered in white foam, wave after wave up to the horizon, bright sunshine and sparkles."),
    ('E12', "Dans les transports", 'пустой утренний трамвай: сиденья, поручни, солнце в окнах',
     "Interior of an empty modern tram in the morning, rows of seats and handrails, sunlight streaming through the windows, city blurred outside."),
    ('E13', "en attendant que l'eau chauffe", 'латунный чайник на плите, из носика поднимается пар, утренняя кухня риада',
     "A brass kettle on a small stove starting to steam, morning kitchen of a riad with tiles and a window, cosy and calm."),
    ('E14', "Le temps que tu perds", 'чашка чая остывает на подоконнике, пылинки в луче, тихий полдень',
     "A glass of mint tea cooling on a tiled windowsill, dust motes in a sunbeam, quiet idle afternoon."),
    ('E15', "peut devenir une montagne", 'крошечные светящиеся зёрнышки складываются в огромную золотую гору в пустыне на рассвете',
     "Countless tiny glowing golden seeds piled up into a huge golden mountain in the desert at sunrise, sparkling."),
    # ---------- дело 2: хвала ----------
    ('E16', "Action numéro deux", 'одно светящееся зёрнышко в маленькой резной шкатулке с изумрудным шёлком',
     f"{SEED} inside a small open carved wooden box lined with emerald silk, on a marble ledge, soft morning light."),
    ('E17', "La purification est la moitié", 'мраморный фонтан для омовения: чистая вода льётся в чашу, солнце',
     "A marble ablution fountain with clear water flowing from brass taps into a basin, sunlight sparkling on the water, tiled walls."),
    ('E18', "et la louange à Allah remplit", 'чаша весов полна до краёв и переливается золотым светом',
     f"Close-up of one pan of {SCALE} filled to the brim with glowing golden light that overflows its rim, soft sparkles."),
    ('E19', "Rapporté par Muslim", 'стопка старых книг в солнечной нише с аркой',
     "A small stack of old books with plain leather covers in a sunlit arched niche, a dried rose beside them."),
    ('E20', "Cette phrase est écrite", 'тихий зелёный дворик-сад с розами, мягкий свет',
     "A calm green courtyard garden with rose bushes and a narrow water channel, soft diffused light, serene."),
    ('E21', "Pas une partie de la balance", 'на чаше весов лишь маленькая горстка золотых зёрен',
     f"One pan of {SCALE} holding only a small heap of golden grains, close-up, soft light."),
    ('E22', "Toute la balance", 'огромные весы на дюнах: чаша полна света, сияние заливает всё вокруг',
     f"{SCALE}, monumental on golden dunes, its pan completely filled with radiant golden light that spills over and lights up the dunes."),
    ('E23', "Et dans le même hadith", 'простор между небом и землёй: горы, облака, золотой свет заполняет всё',
     "An immense view between the sky and the earth: mountains below, layers of clouds and golden light filling all the space up to the high sky."),
    ('E24', "Quand la dire", 'низкий столик после еды: пустые тарелки, финики, хлеб, стакан воды',
     "A low table in a riad right after a meal: empty plates, a few dates, a piece of bread and a glass of water, warm light."),
    ('E25', "Quand une bonne nouvelle", 'конверт с сургучной печатью на столе в солнечном луче, цветы',
     "A cream envelope with a red wax seal (no writing) on a wooden table in a sunbeam, a small vase of jasmine flowers."),
    ('E26', "Et aussi quand une épreuve", 'грозовые тучи над пустыней, сквозь них пробивается солнце',
     "Dark storm clouds over a desert, rain falling in the distance, while sunbeams break through the clouds onto the dunes."),
    ('E27', "Le problème", 'загромождённый стол: телефон светится уведомлениями, остывший кофе — суета',
     "A cluttered desk: a smartphone glowing with blurred notifications (no readable text), cold coffee, papers, a busy rushed mood."),
    ('E28', "Aujourd'hui, dis-la une fois", 'простые блага на столе: хлеб, кувшин воды, фрукты, тёплый свет из окна',
     "Simple blessings on a wooden table: fresh bread, a clay water jug, a bowl of fruit, warm light from a window, a cosy home."),
    # ---------- дело 3: аль-Ихляс ----------
    ('E29', "Action numéro trois", 'закрытый мусхаф в зелёном переплёте с золотым узором на резной подставке',
     "A closed book with an emerald green cover and a gold geometric pattern (no letters) resting on a carved X-shaped wooden book stand, soft light."),
    ('E30', "La sourate Al-Ikhlâs", 'один чистый луч света из круглого окна в белом куполе падает на мраморный пол',
     "A single pure beam of light falling through a round opening at the top of a white dome onto a polished marble floor, minimal and serene."),
    ('E31', "Un homme entendait", 'пустая мечеть ночью: ряды ковриков и одна тёплая лампа',
     "An empty mosque at night with neat rows of prayer rugs and one warm hanging lamp, quiet and calm."),
    ('E32', "Par Celui qui tient", 'толстая закрытая книга сбоку: золотая закладка ровно на трети страниц',
     "A thick closed book seen from the side on a stand, a golden ribbon bookmark placed exactly one third of the way through its pages, glowing softly."),
    ('E33', "Le tiers du Coran, en quelques", 'латунные песочные часы рядом с большой закрытой книгой в изумрудном переплёте',
     "A small brass hourglass standing next to a large closed book with an emerald cover (no letters), warm light."),
    ('E34', "Son sens, en français", 'одна высокая вершина под бескрайним чистым небом на рассвете',
     "A single tall mountain peak under a vast clear sky at dawn, simple and majestic."),
    ('E35', "Allah, le Seul à être imploré", 'бескрайнее звёздное небо над пустыней',
     "A boundless starry night sky over a quiet desert, the Milky Way glowing, deep blue and gold."),
    ('E36', "Il n'a jamais engendré", 'ровный горизонт пустыни — одна прямая линия, минимализм',
     "A perfectly flat desert horizon, one straight line between sand and sky at early morning, minimal and calm."),
    ('E37', "Attention", 'толстый раскрытый мусхаф на подставке, видна вся толщина книги, свет лампы',
     "A thick open book on a carved wooden stand, the full thickness of the book visible, the pages turned away so they look blank, lamp light."),
    ('E38', "Les savants précisent", 'кабинет учёного: книги, свитки, письменный стол, лампа',
     "A scholar's study without anyone in it: shelves of old books, rolled scrolls, a writing desk and an oil lamp, warm light."),
    ('E39', "Et un compagnon", 'пустой старинный михраб мечети, арки, солнечный свет, ковры',
     "An empty old mosque prayer niche (mihrab) with carved arches and colourful tiles, sunlight, prayer rugs, no people."),
    ('E40', "On lui a demandé pourquoi", 'тёплый дворик мечети на закате',
     "A warm mosque courtyard at sunset, arches and a fountain glowing in orange light, peaceful."),
    ('E41', "Dites-lui qu'Allah l'aime", 'одна распустившаяся роза в золотом свете в саду',
     "A single fully bloomed red rose in golden light in a courtyard garden, soft bokeh."),
    ('E42', "Trois actions sur sept", 'три зёрнышка на чаше весов, ещё четыре ждут на бархате',
     f"Three glowing golden seeds lying on one pan of {SCALE}, and four more seeds waiting in a row on emerald velvet beside it."),
    ('E43', "Avant de continuer", 'чистая записка и карандаш на изразцовом подоконнике рядом с цветком в горшке',
     "A small blank paper note and a pencil on a tiled windowsill next to a potted basil plant, morning light."),
    # ---------- дело 4: сокровище ----------
    ('E44', "Action numéro quatre", 'старинный резной сундук приоткрыт, из него льётся тёплый золотой свет',
     "An antique carved wooden treasure chest slightly open with warm golden light pouring out of it, in a sunlit courtyard."),
    ('E45', "Abou Moussa", 'караванная тропа среди дюн на рассвете, старые каменные вехи',
     "An old caravan trail winding through dunes at dawn, marked by old stone cairns, long shadows, no people, no animals."),
    ('E46', "Veux-tu que je t'indique", 'золотой ключ светится на изумрудном бархате',
     "An ornate golden key glowing softly on emerald velvet, light rays around it."),
    ('E47', "Et il lui a appris", 'тихая ниша с подушкой и маленькой книгой при лампе',
     "A quiet lamp-lit alcove with a floor cushion and a small closed book, carved wooden screen, calm evening light."),
    ('E48', "Son sens : « Il n'y a de force", 'могучий водопад в солнечных лучах — сила творения',
     "A mighty waterfall thundering down a high cliff in bright sunlight, rainbow in the spray, overwhelming power of nature."),
    ('E49', "Pourquoi un trésor", 'маленький цветок у подножия огромной скалы',
     "A tiny wildflower growing at the foot of a gigantic sheer cliff, morning light, sense of humility."),
    ('E50', "Tu reconnais que sans Allah", 'утро в спальне: солнце встаёт за окном, у окна расстелен молитвенный коврик',
     "A simple bedroom at sunrise: sunlight coming through the window onto a prayer rug laid out on the floor, curtains moving gently."),
    ('E51', "a dit que celui qui sort", 'резная деревянная дверь дома открывается на светлую утреннюю улицу',
     "An ornate carved wooden front door of a house opening onto a bright quiet street in the morning, light flooding in."),
    ('E52', "il lui est dit", 'солнечная дорога через пальмовую рощу под мягким золотым куполом света — защита',
     "A sunlit road through a palm grove, the path clear and bright, a soft golden dome of light gently covering it like protection."),
    ('E53', "Dis-la quand une tâche", 'огромный тяжёлый каменный блок на тропе',
     "A huge heavy stone block lying on a narrow mountain path, looking impossible to move, dramatic light."),
    ('E54', "Quand tu te sens dépassé", 'маленькая парусная лодка на бурном море, сквозь тучи пробивается солнце',
     "A small sailboat on a wide rough sea, big waves around it, and a break in the clouds sending sunlight onto it."),
    ('E55', "qu'on ne peut ni voler", 'светящееся сокровище надёжно в латунном ларце в каменной стене, свет из замочной скважины',
     "A brass box set safely into a thick stone wall, golden light glowing from its keyhole, secure and precious."),
    # ---------- дело 5: благой нрав ----------
    ('E56', "Action numéro cinq", 'длинная солнечная дорога через сады до самого горизонта',
     "A long sunlit path stretching to the horizon through gardens and orchards, a whole day's journey ahead."),
    ('E57', "Mais c'est la plus lourde", 'весы: одна чаша тяжело легла на стол с большим светящимся зерном',
     f"{SCALE}: one pan resting heavily on the table under one large glowing golden seed, the other pan high, strong warm light."),
    ('E58', "qu'un bon caractère", 'флакон благовония на мраморе среди цветов жасмина',
     "A small glass bottle of perfume oil on a marble ledge among jasmine flowers, soft fragrant morning light."),
    ('E59', "Ce n'est pas seulement", 'молитвенный коврик в тихой комнате у окна',
     "A prayer rug laid in a quiet room facing an arched window, soft light, peaceful."),
    ('E60', "C'est aussi comment tu traites", 'пышный сад: деревья, цветы, ручей',
     "A lush garden with fruit trees, flowers and a clear flowing stream, sunlight through leaves."),
    ('E61', "Comment tu parles à ta mère", 'уютная гостиная: чай на подносе у кресла с шалью',
     "A cosy family sitting room: a cup of tea served on a brass tray beside an armchair with a soft shawl draped on it, warm lamp light."),
    ('E62', "Comment tu réponds", 'кипящий чайник на плите, бьёт пар — гнев',
     "A kettle boiling over on a stove, steam bursting out, tense mood, close-up."),
    ('E63', "Et ça commence petit", 'крошечный зелёный росток пробивается из песка рядом со светящимся зёрнышком',
     f"A tiny green sprout emerging from sand next to {SEED}, macro close-up, morning dew."),
    ('E64', "Ton sourire à ton frère", 'две чашки мятного чая рядом на латунном подносе, тёплый приветливый свет',
     "Two glasses of mint tea poured and placed side by side on a brass tray, warm welcoming light, a sense of brotherhood."),
    ('E65', "Aujourd'hui : un sourire", 'конверт с ленточкой и цветком оставлен у порога',
     "A small envelope tied with a ribbon (no writing) and a single flower left on a doorstep, morning light."),
    ('E66', "Le plus lourd sur la balance commence", 'пёрышко и светящееся зёрнышко на чаше весов, чаша опускается',
     f"A white feather and {SEED} lying together on one pan of {SCALE}, the pan sinking down, soft light."),
    # ---------- дело 6: дорога ----------
    ('E67', "Action numéro six", 'пустая деревенская дорога на рассвете, поперёк лежит упавшая ветка',
     "An empty village road at dawn with a fallen branch lying across it, clay houses and palms on the sides."),
    ('E68', "J'ai vu un homme", 'открытые арочные ворота, за ними сияющий золотой свет (символ)',
     "Open arched gates of carved wood and brass, and beyond them only brilliant soft golden light, symbolic and calm."),
    ('E69', "grâce à un arbre", 'колючее дерево упало поперёк пыльной дороги',
     "A thorny tree fallen across the middle of a dusty village road, blocking the way, afternoon light."),
    ('E70', "Un simple arbre", 'срубленный ствол отодвинут на обочину, дорога свободна',
     "A cut tree trunk pushed neatly to the side of a dusty road, the road now completely clear and sunlit."),
    ('E71', "Et dans un autre récit", 'ветка с колючками лежит поперёк узкой тропы в оливковой роще',
     "A thorny branch lying across a narrow path through an olive grove, soft morning light."),
    ('E72', "Allah l'en a remercié", 'та же тропа свободна, тёплый солнечный свет',
     "A narrow path through an olive grove, now clear, warm golden sunlight shining along it."),
    ('E73', "La foi comporte", 'огромное старое дерево с множеством ветвей в золотом свете',
     "A great ancient olive tree with countless spreading branches in golden light, majestic."),
    ('E74', "La meilleure est de dire", 'белый минарет на фоне рассветного неба',
     "A white minaret against a soft dawn sky, first light touching its top."),
    ('E75', "Et la plus petite", 'небольшой камень отложен на край тропы, тропа свободна',
     "A small stone placed at the edge of a garden path, the path clear, morning light."),
    ('E76', "Aujourd'hui, c'est une bouteille", 'пластиковая бутылка и осколки стекла на городском тротуаре утром',
     "A plastic bottle and a few shards of broken glass lying on a city sidewalk in the morning, glinting."),
    ('E77', "Une trottinette", 'электросамокат лежит поперёк тротуара',
     "An electric scooter lying across a narrow city sidewalk, blocking the way."),
    ('E78', "Tu te baisses", 'тротуар чистый, самокат аккуратно поставлен у стены, тихая улица',
     "A clean empty sidewalk, an electric scooter now parked neatly against the wall, quiet street in morning sun."),
    # ---------- дело 7: джаназа ----------
    ('E79', "Abou Hourayra", 'старая улица из глиняных домов на рассвете',
     "An old street of clay houses with wooden doors and palm trees at dawn, no people."),
    ('E80', "Celui qui assiste", 'пустой двор мечети: ровные ряды ковриков, утро',
     "An empty mosque courtyard with neat rows of prayer mats laid out, early morning light, quiet."),
    ('E81', "aura un qirât", 'одна огромная золотая гора сияет на горизонте',
     "One huge golden mountain glowing on the horizon at sunrise, majestic."),
    ('E82', "Et celui qui y reste", 'простое мусульманское кладбище с безымянными камнями под пальмами на рассвете',
     "A simple Muslim cemetery with plain unmarked stones and low earth mounds under palm trees at dawn, peaceful, no people."),
    ('E83', "On lui a demandé", 'две огромные горы рядом в золотом свете',
     "Two immense mountains side by side under golden light, clouds around their peaks."),
    ('E84', "Et dans une version de Muslim", 'длинная красная гранитная гора у города с пальмовыми рощами',
     "A long reddish granite mountain range close to a quiet town with palm groves, seen at golden hour."),
    ('E85', "Pour une prière de quelques", 'весы: на левой чаше крошечные песочные часы, чаша опущена; позади красная гора',
     f"{SCALE}: on the left pan a tiny hourglass, the left pan lower; a huge red granite mountain in the background."),
    ('E86', "Quand Ibn 'Oumar", 'золотые зёрнышки разносит ветер по песку на закате — упущенное',
     "Golden seeds scattered and blown away by the wind across sand dunes at sunset, lost, a little melancholic."),
    ('E87', "Une précision", 'мечеть изнутри: ряды ковриков, позади женская часть за резной деревянной решёткой, пусто',
     "Inside a mosque: rows of prayer mats, and behind them a separate area behind a carved wooden lattice screen, empty, morning light."),
    ('E88', "Accompagner le cortège", 'пыльная дорога из глиняного городка к простому мусульманскому кладбищу среди пальм на рассвете',
     "A dusty road leading out of a small Arab desert town of clay houses towards a simple Muslim cemetery of plain low stones among palm trees at dawn, no people. No crosses, no chapels, no religious symbols of any kind."),
    ('E89', "Alors la prochaine fois", 'дверь мечети изнутри: полка для обуви, дверь открыта на улицу',
     "The doorway of a mosque seen from inside: a wooden shoe rack, the door open to a bright street."),
    # ---------- вызов и конец ----------
    ('E90', "Maintenant, le défi", 'семь арочных окон в ряд вдоль галереи, каждое освещено утренним солнцем',
     "Seven arched windows in a row along a gallery, each lit by morning sun, rhythmic and bright."),
    ('E91', "Une par jour", 'семь зёрнышек в ряд, первое посажено в глиняный горшок и проросло',
     "Seven golden seeds in a row on a wooden table, the first one planted in a small terracotta pot and already sprouting."),
    ('E92', "Pourquoi une par jour", 'капли воды падают на камень и вытачивают гладкую ямку',
     "Water drops falling steadily on a rock and slowly carving a smooth hollow into it, macro, sunlight."),
    ('E93', "L'action la plus aimée", 'маленький ровный ручеёк по каналу поливает сад, растения цветут',
     "A small steady stream of water flowing along a narrow channel through a garden, plants thriving on both sides."),
    ('E94', "Et tu n'as besoin", 'закрытая деревянная дверь комнаты, из-под неё тёплый свет',
     "A closed wooden door of a private room with warm light glowing from underneath it, quiet corridor."),
    ('E95', "Garde-le entre toi", 'зёрнышко глубоко в земле прорастает — разрез почвы',
     f"Cross-section of the soil: {SEED} hidden deep under the ground, sending out its first roots, while the surface stays plain."),
    ('E96', "Et souviens-toi de cette parole", 'крошечный цветок в трещине каменной мостовой на солнце',
     "A tiny wildflower growing from a crack in a stone pavement, bright sunlight, hopeful."),
    ('E97', "Laisse une trace", 'дорожка из светящихся золотых зёрнышек по песку к восходу',
     "A trail of glowing golden seeds left along a sandy path leading toward the sunrise."),
    ('E98', "Si cette vidéo", 'золотые зёрна разлетаются над плодородными полями и прорастают',
     "Golden seeds carried by the wind over fertile green fields, sprouting where they land, wide and joyful."),
    ('E99', "Celui qui indique un bien", 'старый каменный указатель-стрелка показывает на солнечный источник',
     "An old stone signpost shaped like an arrow (no letters) pointing towards a sunlit spring in a green oasis."),
    ('E100', "Abonne-toi", 'семь светящихся зёрнышек в ряд в прохладной тени под белой аркой, за ней пустыня под палящим солнцем (символ)',
     f"Seven tiny glowing golden seeds (smooth teardrop-shaped grains, no face) lying in a neat row in cool soft shade at the foot of a great white stone arch, beyond the arch a sun-baked desert under a hot bright sky, symbolic. No candles, no lamps, no flames."),
    ('E101', "Qu'Allah accepte", 'закат над двориком, весы в покое, рядом зёрнышки',
     f"Sunset over {COURT}, {SCALE} at rest on a table with a few glowing seeds beside it, peaceful and grateful."),
]

PLACE = [
    # крючок v2 (29.12): с первой секунды — песочные часы и плашка «3 SECONDES», без затемнения
    ("Trois secondes.", 'Q02'),
    ("que le Prophète", 'clip:c1'),      # клип vidIQ из Q03: зёрнышко разгорается, весы качаются
    ("Et ce n'est que la première", 'Q06'),
    ("La septième vaut une montagne", 'Q05'),
    ("Chacune vient d'un hadith", 'Q04'),
    ("Reste jusqu'au bout", 'Q01'),
    # весы
    ("D'abord, une vérité", 'Q07'),
    ("Allah dit, traduction du sens", 'Q04'),
    ("Nulle âme ne sera lésée", 'Q03'),
    ("fût-ce du poids", 'Q08'),
    ("Et Nous suffisons largement", 'Q07'),
    ("Un grain de moutarde", 'Q08'),
    ("Alors imagine ce que pèse", 'clip:c1'),
    ("Et la bonne nouvelle", 'Q01'),
    ("Tu peux en faire", 'E01'),
    # дело 1
    ("Action numéro un", 'Q06'),
    ("Deux paroles légères", 'E02'),
    ("lourdes dans la balance", 'E03'),
    ("Rapporté par al-Boukhari et Muslim", 'E05'),
    ("Ces deux paroles sont écrites", 'E06'),
    ("Leur sens", 'E07'),
    ("Combien de temps", 'Q02'),
    ("Trois secondes… et la balance", 'clip:c1'),
    ("Et il y a plus encore", 'E08'),
    ("ses péchés sont effacés", 'E09'),
    ("même s'ils étaient comme", 'E10'),
    ("Rapporté par al-Boukhari et Muslim", 'E05'),
    ("Cent fois", 'Q02'),
    ("Dans les transports", 'E12'),
    ("en attendant que l'eau chauffe", 'E13'),
    ("Le temps que tu perds", 'E14'),
    ("peut devenir une montagne", 'E15'),
    # дело 2
    ("Action numéro deux", 'E16'),
    ("La purification est la moitié", 'E17'),
    ("et la louange à Allah remplit", 'E18'),
    ("Rapporté par Muslim", 'E19'),
    ("Cette phrase est écrite", 'E20'),
    ("Pas une partie de la balance", 'E21'),
    ("Toute la balance", 'E22'),
    ("Et dans le même hadith", 'E23'),
    ("Quand la dire", 'E24'),
    ("Quand une bonne nouvelle", 'E25'),
    ("Et aussi quand une épreuve", 'E26'),
    ("Le problème", 'E27'),
    ("Aujourd'hui, dis-la une fois", 'E28'),
    # дело 3
    ("Action numéro trois", 'E29'),
    ("La sourate Al-Ikhlâs", 'E30'),
    ("Un homme entendait", 'E31'),
    ("Par Celui qui tient", 'E32'),
    ("Rapporté par al-Boukhari", 'E05'),
    ("Le tiers du Coran, en quelques", 'E33'),
    ("Son sens, en français", 'E34'),
    ("Allah, le Seul à être imploré", 'E35'),
    ("Il n'a jamais engendré", 'E36'),
    ("Attention", 'E37'),
    ("Les savants précisent", 'E38'),
    ("Et un compagnon", 'E39'),
    ("On lui a demandé pourquoi", 'E40'),
    ("Dites-lui qu'Allah l'aime", 'E41'),
    ("Trois actions sur sept", 'E42'),
    ("Avant de continuer", 'E43'),
    # дело 4
    ("Action numéro quatre", 'E44'),
    ("Abou Moussa", 'E45'),
    ("Veux-tu que je t'indique", 'E46'),
    ("Et il lui a appris", 'E47'),
    ("Son sens : « Il n'y a de force", 'E48'),
    ("Pourquoi un trésor", 'E49'),
    ("Tu reconnais que sans Allah", 'E50'),
    ("a dit que celui qui sort", 'E51'),
    ("il lui est dit", 'E52'),
    ("Rapporté par Abou Dawoud", 'E19'),
    ("Dis-la quand une tâche", 'E53'),
    ("Quand tu te sens dépassé", 'E54'),
    ("Un trésor…", 'E55'),
    # дело 5
    ("Action numéro cinq", 'E56'),
    ("Mais c'est la plus lourde", 'E57'),
    ("Il n'y a rien de plus lourd", 'Q07'),
    ("qu'un bon caractère", 'E58'),
    ("Ce n'est pas seulement", 'E59'),
    ("C'est aussi comment tu traites", 'E60'),
    ("Comment tu parles à ta mère", 'E61'),
    ("Comment tu réponds", 'E62'),
    ("Et ça commence petit", 'E63'),
    ("Ton sourire à ton frère", 'E64'),
    ("Aujourd'hui : un sourire", 'E65'),
    ("Le plus lourd sur la balance commence", 'E66'),
    # дело 6
    ("Action numéro six", 'E67'),
    ("Le Prophète, paix et salut sur lui, a dit : « J'ai vu", 'E68'),
    ("grâce à un arbre", 'E69'),
    ("Rapporté par Muslim", 'E19'),
    ("Un simple arbre", 'E70'),
    ("Et dans un autre récit", 'E71'),
    ("Allah l'en a remercié", 'E72'),
    ("La foi comporte", 'E73'),
    ("La meilleure est de dire", 'E74'),
    ("Et la plus petite", 'E75'),
    ("Aujourd'hui, c'est une bouteille", 'E76'),
    ("Une trottinette", 'E77'),
    ("Tu te baisses", 'E78'),
    # дело 7
    ("Et voici la septième", 'Q05'),
    ("Abou Hourayra", 'E79'),
    ("Celui qui assiste", 'E80'),
    ("aura un qirât", 'E81'),
    ("Et celui qui y reste", 'E82'),
    ("On lui a demandé", 'E83'),
    ("Et dans une version de Muslim", 'E84'),
    ("Rapporté par al-Boukhari et Muslim", 'E05'),
    ("Ouhoud. Une montagne", 'Q05'),
    ("Pour une prière de quelques", 'E85'),
    ("Quand Ibn 'Oumar", 'E86'),
    ("Une précision", 'E87'),
    ("Accompagner le cortège", 'E88'),
    ("Il nous a été interdit", 'E82'),
    ("Rapporté par al-Boukhari et Muslim", 'E19'),
    ("Alors la prochaine fois", 'E89'),
    ("C'est peut-être la plus grande", 'E81'),
    # повторение
    ("Récapitulons", 'Q06'),
    ("Un : les deux paroles", 'E03'),
    ("Deux : la louange", 'E18'),
    ("Trois : la sourate", 'E32'),
    ("Quatre : le trésor", 'E44'),
    ("Cinq : le bon caractère", 'E58'),
    ("Six : enlever", 'E70'),
    ("Sept : la prière", 'E84'),
    # вызов
    ("Maintenant, le défi", 'E90'),
    ("Une par jour", 'E91'),
    ("Pourquoi une par jour", 'E92'),
    ("L'action la plus aimée", 'E93'),
    ("Rapporté par al-Boukhari et Muslim", 'E05'),
    ("Et tu n'as besoin", 'E94'),
    ("Garde-le entre toi", 'E95'),
    ("Écris seulement en commentaire", 'E43'),
    ("Et souviens-toi de cette parole", 'E96'),
    ("même le fait de rencontrer", 'E64'),
    ("Une petite action, faite pour Allah", 'Q03'),
    ("Laisse une trace", 'E97'),
    ("Si cette vidéo", 'E98'),
    ("Celui qui indique un bien", 'E99'),
    ("Abonne-toi", 'E100'),
    ("Qu'Allah accepte", 'E101'),
]

def prompt(pid):
    for x in P:
        if x[0] == pid:
            return x[3] + ' ' + STYLE
    raise KeyError(pid)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'prompts':
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        ids = sys.argv[3:] or [x[0] for x in P if not x[3].startswith('reuse:')]
        for i in ids:
            open(os.path.join(out, i + '.txt'), 'w').write(prompt(i))
        print(len(ids), 'prompts')
    else:
        print(__doc__)
