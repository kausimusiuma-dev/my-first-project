#!/usr/bin/env python3
"""Серия 5 «Quand tout semblait perdu… 5 prophètes»: картинки под смысловые фразы озвучки.

Вид нарочно другой, чем в сериях 3 и 4: каждая история идёт «из мрака к свету» —
глубокий бирюзовый, индиго и ночная синева в начале, коралловый и янтарный рассвет
в конце. Сквозной образ — восходящее солнце и луч света во тьме; пять маленьких
масляных светильников (5 историй — 5 выходов).

Адаб: пророков не изображаем вообще (ни фигур, ни силуэтов, ни теней, ни рук, ни посоха
в руке) — только места и предметы. Людей и животных нет: ни рыбы, ни животных на ковчеге,
ни верблюдов каравана, ни фараона с войском (только облако пыли). Идолов-статуй нет —
только гладкие каменные глыбы без лиц, обломки и пустые постаменты. Текста на картинках нет.

P — картинки, которые надо нарисовать: (id, что на картинке по-русски, промпт).
PLACE — порядок показа под голос: (якорь, id). Якорь — первые слова фразы, как они звучат
в озвучке (« ﷺ » звучит как « paix et salut sur lui »).

usage: ep05_pictures.py prompts OUT_DIR [ID ...]   — пишет OUT_DIR/ID.txt с полным промптом
"""
import os, sys

STYLE = ("3D animated feature film style, soft rounded shapes, rich detail, 16:9 widescreen. "
         "Cinematic light that tells a journey from darkness to dawn: deep teal, indigo and midnight-blue shadows, "
         "warm coral, amber and rose-gold light. Awe-inspiring, hopeful mood. "
         "No people, no human figures, no faces, no hands, no silhouettes or shadows of people, no animals, no birds, "
         "no fish, no statues or idols shaped like people or animals. "
         "No text, no letters, no numbers, no logos, no watermark. "
         "Full-bleed picture that fills the whole frame edge to edge: no borders, no black bars, no letterbox. "
         "Keep the main subject in the middle, away from the very top and bottom edges.")
NIGHT_STYLE = ("3D animated feature film style, soft rounded shapes, rich detail, 16:9 widescreen. "
               "Very dark, cold night palette of black, midnight blue and deep indigo only: no sun, no sunset, no dawn, "
               "no warm colours, no coral reefs, no plants. Heavy, lonely, silent mood. "
               "No people, no human figures, no faces, no hands, no silhouettes, no animals, no fish. "
               "No text, no letters, no numbers, no logos, no watermark. "
               "Full-bleed picture that fills the whole frame edge to edge: no borders, no black bars, no letterbox.")
NIGHT_IDS = {'U11', 'U12'}
ARK = ("a huge ancient wooden ark — a long, tall, boxy ship of dark timber planks sealed with black pitch, "
       "with a roof and a row of small square windows")
LAMP = "small antique brass oil lamps of the traditional Middle-Eastern shape"
FIRE_GARDEN = ("a towering ring of roaring orange fire, and inside the ring a small calm meadow of fresh green grass, "
               "white flowers and dewdrops bathed in cool soft blue-white light")
SPLIT_SEA = ("the sea split in two: two towering walls of deep teal water as high as mountains, glistening, "
             "and between them a dry sandy seabed path")
WELL = "an old round stone well with a weathered wooden frame and a rope"
CELL = "a small stone prison cell with one small barred window high in the wall, a simple reed mat and a clay water jug"
EGYPT = "an ancient Egyptian palace with tall lotus-shaped columns, linen curtains and polished stone floors"
CAVE = "a small rocky cave high on a steep granite mountain in the Arabian desert"

P = [
    # ---------- крючок: с первого кадра огонь с садом внутри и крупная плашка ----------
    ('H01', 'огненное кольцо в ночи, а внутри — спокойная зелёная лужайка с белыми цветами в прохладном голубом свете',
     f"Night scene: {FIRE_GARDEN}. Sparks rise into the indigo sky, the contrast between the hot fire and the cool calm inside is striking."),
    ('H02', 'море расступилось: две стены воды, как горы, между ними сухая дорога к коралловому рассвету',
     f"{SPLIT_SEA}, leading straight toward a brilliant coral and amber sunrise on the horizon, spray and light glittering on the water walls."),
    ('H03', 'тёмная глубина океана, сверху еле пробивается один луч света, к нему поднимаются пузырьки',
     "Deep under the ocean: almost total indigo darkness, a single faint shaft of light falling from the far-away surface, "
     "tiny bubbles rising toward it, particles floating, sense of great depth and loneliness."),
    ('H05', 'глубокое тёмное ущелье ночью, на дне пять маленьких тёплых огоньков, высоко — тонкая полоска рассвета',
     "A deep dark rocky canyon at night seen from its floor; five tiny warm lights glow far apart on the canyon floor, "
     "and very high above, between the cliffs, a thin strip of dawn sky glows coral."),
    ('H06', 'в тёмной скале на дне ущелья открылась узкая трещина, из неё бьёт яркий свет',
     "A narrow crack opening in a dark rock wall at the bottom of a canyon, brilliant warm golden light pouring through it, "
     "rays and dust in the air — an unexpected way out."),
    ('H07', 'старая раскрытая рукопись на резной подставке в тёмной каменной комнате, на неё падает лунный луч',
     "An ancient open manuscript with blank cream pages and gold-ornamented borders on a carved wooden stand in a dark stone room, "
     "a single beam of moonlight falling on it, dust motes in the beam, deep blue shadows."),
    ('H08', 'звёздное небо над тихой пустыней, на горизонте мягкое свечение',
     "A vast starry night sky with the Milky Way above calm desert dunes, a soft warm glow on the horizon as if dawn is near, peaceful and immense."),
    # ---------- обещание выхода ----------
    ('I01', 'закрытая тяжёлая деревянная дверь в тёмном каменном коридоре, из-под неё и по краям — полоска тёплого света',
     "A heavy closed wooden door at the end of a dark stone corridor, a thin line of warm golden light shining under it and around its edges."),
    ('I02', 'та же дверь распахнута: за ней сияющий коралловый рассвет, свет заливает коридор',
     "A heavy wooden door at the end of a dark stone corridor standing wide open onto a radiant coral and amber sunrise over hills, "
     "light flooding into the corridor."),
    ('I03', 'на рассвете в пустыне идёт дождь, из потрескавшейся земли распускаются полевые цветы',
     "Rain falling on a desert at dawn, wildflowers blooming out of cracked dry earth, droplets sparkling in the first sunlight — provision from where no one expected."),
    ('I04', 'извилистая горная тропа в синий час, развилки, вдали перевал светится первым светом',
     "A winding mountain path at blue hour climbing between rocks, with a few forks, toward a distant mountain pass glowing with the first warm light of dawn."),
    ('I06', 'пять маленьких латунных масляных светильников в ряд на тёмном каменном выступе, все пока не зажжены',
     f"Five {LAMP} standing in a neat row on a dark stone ledge, none of them lit yet, a faint blue moonlight on their brass, deep shadows."),
    ('I07', 'ночное штормовое море, огромные волны под тяжёлыми тучами',
     "A raging sea at night under heavy storm clouds, enormous dark teal waves, flashes of lightning far away — a moment when everything seems lost."),
    ('I09', 'цепочка следов на песке ведёт через дюну навстречу восходу',
     "A single line of footprints in smooth sand leading up and over a dune toward the rising sun, long soft shadows, coral sky."),
    ('I10', 'предметы на старом деревянном столе: свёрнутая верёвка, маленькая деревянная лодка-модель, глиняный кувшин, старый ключ',
     "An old wooden table in a dim room with a few objects in a pool of warm lamplight: a coiled rope, a small wooden model boat, "
     "a clay water jug, an old brass key — like objects from old stories."),
    # ---------- история 1: Нух ----------
    ('N01', 'древняя долина с рекой в синий час, вдали городок из глиняных домов, собираются тяжёлые тучи',
     "An ancient wide river valley at blue hour, a small town of clay-brick houses far away, heavy clouds slowly gathering over the hills."),
    ('N02', 'древний городок из глиняного кирпича в сумерках, плоские крыши, пустые улочки, один светящийся дверной проём',
     "An ancient clay-brick town at dusk, flat roofs, narrow empty alleys, a single doorway glowing with warm light, deep blue sky."),
    ('N04', 'одна и та же долина: левая половина — день, правая — ночь со звёздами',
     "The same ancient valley and clay town shown half by day and half by night: the left half under bright daylight, the right half under a starry night sky, a soft seamless blend in the middle."),
    ('N06', 'тяжёлые ставни захлопнуты на всех окнах глиняного городка, холодные синие сумерки',
     "Heavy wooden shutters closed tight on every window of a clay-brick town street, cold blue dusk, a feeling of rejection."),
    ('N07', 'огромный недостроенный каркас ковчега на сухом холме далеко от моря, брёвна и инструменты, закат',
     "The huge unfinished wooden frame of an ark — keel and curved ribs — standing on a dry hill far from any sea, timber scaffolding, "
     "a wooden mallet and an adze resting on a log, warm sunset sky."),
    ('N10', 'почти готовый ковчег на холме ночью; у его сходней горят всего несколько маленьких светильников, вокруг огромная тьма',
     f"{ARK}, almost finished, on a hill at night; at the foot of its wooden ramp only a handful of {LAMP} are glowing, "
     "surrounded by a vast darkness — very few."),
    ('N11', 'одинокая скалистая вершина ночью с ковчегом; тучи расходятся, и на неё падает луч света',
     f"{ARK} on a lonely rocky hilltop at night; dark clouds part above it and a single soft column of light descends onto the hill."),
    ('N13', 'небо разверзлось: тяжёлые тучи, ливень стеной, как водопады, молнии',
     "The sky opens: massive dark storm clouds pouring torrential rain like waterfalls onto a valley, lightning, teal and indigo tones."),
    ('N14', 'из потрескавшейся земли бьют фонтаны воды, долина ночью под бурей',
     "Springs bursting up from the cracked earth all over a valley at night, fountains of water gushing from the ground, storm above."),
    ('N15', 'ковчег на огромных штормовых волнах, его окна светятся тёплым светом',
     f"{ARK} riding enormous storm waves at night, its small windows glowing warm gold, rain and spray, dramatic but safe."),
    ('N16', 'открытая дверь-сходни ковчега, тёплый свет падает на тёмную бурную воду — приглашение',
     f"Close view of the open side door and wooden ramp of {ARK}, warm golden light spilling out of it onto dark stormy water — an invitation."),
    ('N17', 'одинокая скалистая гора поднимается из бушующего потопа, волны карабкаются по её склонам',
     "A lone rocky mountain peak rising out of a raging flood, huge waves climbing its slopes, dark sky, no shelter anywhere."),
    ('N18', 'огромная волна встаёт между светящимся ковчегом слева и горой справа',
     f"A gigantic wave rising between {ARK} with glowing windows on the left and a rocky mountain peak on the right, separating them."),
    ('N19', 'тучи расходятся над успокоившимся морем, сквозь них бьют солнечные лучи',
     "Storm clouds parting above a now calm sea, golden sunbeams breaking through, the water turning smooth and shining."),
    ('N21', 'ковчег стоит на зелёной вершине горы на рассвете, вода сходит, небо чистое',
     f"{ARK} resting on top of a green mountain at sunrise, the water receding below, puddles reflecting a clean coral and amber sky."),
    ('N22', 'маленькое дерево на склоне после дождя на рассвете, капли блестят',
     "A small young tree on a green hillside after the rain at dawn, raindrops glistening on its leaves, soft warm light — quiet hope."),
    # ---------- история 2: Ибрахим ----------
    ('B01', 'древний месопотамский город в сумерках с огромным ступенчатым храмом-зиккуратом, факелы',
     "An ancient Mesopotamian city at dusk with a massive stepped ziggurat temple, torches burning along its stairs, indigo sky."),
    ('B02', 'полутёмный зал храма: ряды гладких каменных глыб без лиц на постаментах, дым благовоний, свет факелов',
     "A dim ancient temple hall with rows of plain smooth geometric stone blocks standing on pedestals (no faces, no figures, no carvings), "
     "draped with dry garlands, incense smoke, torchlight, oppressive mood."),
    ('B03', 'вход в скромный глиняный дом на закате, внутри на циновке две подушки и кувшин',
     "The doorway of a modest clay house at sunset, inside two cushions on a reed mat and a clay jug — a place for a gentle talk, warm light."),
    ('B04', 'пустая древняя рыночная площадь в сумерках, каменные ступени, навесы',
     "An empty ancient market square at dusk with stone steps and cloth awnings, long cold shadows."),
    ('B07', 'пол храма усыпан разбитыми каменными обломками, пыль в лучах света, постаменты пусты и опрокинуты',
     "The floor of a temple hall covered with smashed stone rubble and broken fragments, dust swirling in shafts of morning light, "
     "empty and toppled pedestals (no faces, no figures)."),
    ('B08', 'среди обломков стоит одна высокая гладкая каменная глыба без лица — нетронутая',
     "Among smashed stone rubble, one single tall plain featureless stone monolith still standing on its pedestal, untouched, "
     "lit by torchlight (no face, no carvings, no figure)."),
    ('B12', 'огромная куча дров ночью, в неё летят факелы, искры',
     "A huge stack of firewood logs in an open square at night, burning torches lying at its base setting it alight, sparks flying."),
    ('B13', 'огромный костёр поднимается высоко в ночное небо, вихри искр, оранжевое на индиго',
     "An enormous blazing bonfire rising high into the night sky, swirling sparks, intense orange fire against deep indigo, seen from afar."),
    ('B14', 'вблизи сердце пламени, яркое оранжевое и золотое',
     "A close view into the very heart of huge flames, bright orange and gold tongues of fire, glowing embers, intense heat shimmer."),
    ('B15', 'старые книги в кожаных переплётах на резной полке ночью при свете лампы',
     "A row of old leather-bound books with gold-tooled spines (blank, no letters) on a carved cedar shelf at night, lit by a small brass oil lamp."),
    ('B16', 'внутри огненного кольца — прохладная зелёная лужайка с белыми цветами и росой, голубой свет, лёгкий ветерок',
     f"Closer view of {FIRE_GARDEN}: the flames are all around, but in the middle the grass is fresh, flowers sway in a gentle breeze, peace."),
    ('B18', 'крошечный зелёный росток с каплями росы среди светящихся углей, невредимый',
     "Macro close-up: a tiny fresh green sprout with dewdrops growing unharmed between glowing orange embers."),
    ('B19', 'старая олива крепко стоит на сильном ветру в сумерках',
     "An old sturdy olive tree standing calm and firm in a strong wind at dusk on a hill, clouds racing, warm last light on its leaves."),
    ('B21', 'старый пустынный город среди пальмовых рощ, дома из сырцового кирпича, горы, сумерки',
     "An old Arabian oasis town of palm groves and mud-brick houses at dusk, rocky mountains behind, calm sky."),
    ('B22', 'на горизонте пустыни поднимается облако пыли — приближается войско (без людей)',
     "A large cloud of dust rising on a desert horizon at dusk, as if an army were approaching from far away (no people visible)."),
    # ---------- пауза: пять светильников ----------
    ('K01', 'пять латунных светильников на каменном выступе: два горят, три ещё нет',
     f"Five {LAMP} in a row on a dark stone ledge: exactly the two on the left are lit with small warm flames, the three on the right are still unlit."),
    ('K02', 'пять светильников: четыре горят, пятый ещё нет',
     f"Five {LAMP} in a row on a dark stone ledge: exactly the four on the left are lit with small warm flames, only the last one on the right is still unlit."),
    ('K05', 'все пять светильников горят ярко, на заре',
     f"Five {LAMP} in a row on a stone ledge, all five lit and glowing brightly, the sky behind turning to dawn."),
    # ---------- история 3: Юсуф ----------
    ('Y01', 'холмы Ханаана в золотой час, оливы и каменная хижина',
     "The hills of Canaan at golden hour, olive trees and a small stone house, warm and peaceful."),
    ('Y02', 'изящная раскрытая рукопись на подставке, золотое свечение — «лучшее из повествований»',
     "An ornate open manuscript with blank pages and rich gold illumination on its borders resting on a carved stand, a soft golden glow rising from it."),
    ('Y03', 'маленький вышитый детский плащ сложен на деревянной скамье у окна, утренний свет',
     "A small embroidered child's cloak folded on a wooden bench by a window in a stone house, soft morning light."),
    ('Y05', 'тропа через оливковую рощу в сумерках, длинные тёмные тени',
     "A path through an olive grove at dusk, long dark shadows stretching across it, an uneasy mood."),
    ('Y06', 'старый каменный колодец в пустынной долине в сумерках, верёвка уходит в темноту',
     f"{WELL} alone in an empty desert valley at dusk, the rope disappearing down into darkness, cold blue tones."),
    ('Y07', 'взгляд со дна колодца: высоко маленький круг яркого неба, стены в бирюзовой тени, пылинки в луче',
     "View from the bottom of a deep stone well looking up: a small circle of bright sky far above, stone walls in deep teal shadow, dust motes in a beam of light."),
    ('Y08', 'несколько потёртых серебряных монет на ткани на деревянном столе',
     "A few small worn silver coins lying on a coarse cloth on a wooden trading table, warm desert light — a pitiful price."),
    ('Y09', 'египетский дворец в золотой час: колонны-лотосы, льняные занавеси, вдали Нил',
     f"{EGYPT} at golden hour, linen curtains moving in the breeze, the Nile visible beyond."),
    ('Y10', 'длинный полутёмный коридор дворца, двери закрываются, холодная синяя тень на полу',
     "A long dim palace corridor with doors closing, a cold blue shadow falling across the polished floor, tension."),
    ('Y11', 'каменная темница: маленькое зарешеченное окно, один луч утреннего света на полу, циновка, кувшин',
     f"{CELL}, a single ray of morning light falling on the floor."),
    ('Y12', 'стена темницы с процарапанными чёрточками — счёт дней, свет из окна',
     "A stone prison wall covered with many rows of scratched tally marks counting days, light from a small high window."),
    ('Y14', 'старый каменный дом в сумерках, в окне тусклая лампа, пустой стул смотрит на дорогу',
     "An old stone house in Canaan at dusk, a single window with a dim oil lamp, an empty wooden chair outside facing the empty road."),
    ('Y16', 'рассвет над холмами Ханаана, первый тёплый свет касается каменного дома',
     "Dawn breaking over the hills of Canaan, the first warm light touching an old stone house and olive trees."),
    ('Y18', 'семь полных золотых колосьев и семь сухих колосьев в звёздном сне',
     "Seven full golden ears of wheat and seven dry withered ears of wheat side by side, floating in a dreamy starry indigo space."),
    ('Y19', 'темница залита ярким тёплым светом, дверь открыта',
     f"{CELL}, now flooded with bright warm light, its heavy door standing wide open."),
    ('Y20', 'огромные хранилища Египта, полные золотого зерна, мешки, кувшины, лучи солнца',
     "Huge ancient Egyptian granaries filled with golden grain, sacks and tall clay jars in rows, sunlight streaming through high windows."),
    ('Y21', 'засуха: потрескавшаяся земля и дорога к стенам Египта в мареве',
     "Famine: cracked dry earth and a long road leading toward the walls of an Egyptian city shimmering in the heat haze."),
    ('Y23', 'туго набитые мешки с зерном лежат в зале дворца в тёплом свете — щедрость',
     "Generous sacks of grain tied and ready on the floor of a palace hall in warm sunlight through tall windows."),
    ('Y24', 'праздничный зал дворца на закате: подушки по кругу, лампы, цветы, хлеб и финики',
     f"A festive hall of {EGYPT} at sunset, cushions arranged in a circle, lamps, flowers, a meal of bread and dates set out — a reunion."),
    ('Y26', 'старый колодец в пустыне зарос зелёными лозами и белыми цветами, утреннее солнце',
     f"{WELL} in the desert, now overgrown with green vines and white flowers, in quiet morning sunshine."),
    ('Y27', 'каменная лестница поднимается из тёмного ущелья к солнечному свету',
     "A stone staircase climbing up out of a dark ravine toward bright sunlight at the top, each step lighter than the one before."),
    # ---------- история 4: Муса ----------
    ('M01', 'Древний Египет ночью: огромный храм с колоннами при факелах, Нил под луной',
     "Ancient Egypt at night: a monumental temple with massive plain columns lit by torches, the Nile under the moon."),
    ('M02', 'огромный пустой золотой трон на высоком помосте в тёмном гигантском зале',
     "A colossal empty golden throne on a high platform in a dark gigantic hall with towering plain columns, cold and arrogant mood (no statues)."),
    ('M03', 'лунная дорога выходит из ворот города в ночь, следы на песке, впереди пустыня',
     "A moonlit road leaving the open gates of an ancient walled city at night, many footprints in the sand, the desert ahead."),
    ('M05', 'на рассвете за дюнами поднимается огромное облако пыли, в нём блики металла (без людей)',
     "A huge dust cloud rising behind the dunes at sunrise, glints of metal flickering inside the dust, menacing (no people visible)."),
    ('M06', 'бескрайнее глубокое море на рассвете, волны бьют о берег — дальше пути нет',
     "A vast deep sea stretching to the horizon at dawn, waves hitting a narrow beach, cliffs on both sides — no way forward."),
    ('M08', 'на берегу множество следов сходятся к самой воде: впереди море, позади пыль',
     "A beach with countless footprints converging at the water's edge, the sea ahead, a dust cloud on the horizon behind."),
    ('M10', 'луч солнца пробивает тучи и падает на поверхность моря',
     "A single strong ray of sunlight breaking through clouds and striking the surface of the sea, the water glowing where it lands — certainty."),
    ('M11', 'поверхность моря начинает раскалываться, в центре вспышка света, вода поднимается в стороны',
     "The surface of the sea beginning to split apart, a burst of light at the centre, water rising up to both sides."),
    ('M13', 'сухая дорога по дну моря со следами ведёт к дальнему берегу на рассвете, стены воды блестят',
     f"{SPLIT_SEA} with footprints leading forward toward the far shore at sunrise, the water walls glistening teal and gold."),
    ('M14', 'стены воды рушатся, огромные волны смыкаются над дорогой, брызги',
     "The two walls of water collapsing, enormous waves crashing together and closing the path, huge spray, dramatic."),
    ('M15', 'спокойное море на рассвете после всего, гладь, на дальнем берегу цепочка следов',
     "A calm sea at sunrise afterwards, smooth reflections, on the far shore a line of footprints leading up the beach."),
    ('M16', 'по тёмной воде под звёздами появляется дорожка света',
     "A path of light appearing across dark water under the stars, as if a way were being created where there was none."),
    # ---------- история 5: Юнус ----------
    ('U01', 'древний город на реке в сумерках: стены, башни',
     "An ancient walled city on the bank of a great river at dusk, towers and gates, indigo sky."),
    ('U04', 'дорога уходит от городских стен к тёмному морскому порту, грозовые тучи',
     "A road leading away from city walls toward a dark sea port, storm clouds gathering over the water."),
    ('U05', 'древний деревянный грузовой корабль, тяжело гружённый ящиками и амфорами, в гавани ночью, фонари',
     "An ancient wooden cargo ship heavily loaded with crates and amphorae at a harbour at night, small lanterns glowing on board."),
    ('U06', 'корабль в жестоком шторме на высоких волнах ночью, молния',
     "An ancient wooden ship tossed by a violent storm on high waves at night, lightning, rain, heavy sea."),
    ('U07', 'несколько резных деревянных жребиев на мокрой палубе в свете фонаря',
     "A handful of small carved wooden lots (smooth sticks) scattered on the wet planks of a ship's deck in lantern light, storm around."),
    ('U08', 'белый всплеск на тёмной штормовой воде у борта корабля, вид сверху, ночь',
     "Top view of a white splash on dark stormy water beside the wooden hull of a ship at night, foam and spray."),
    ('U09', 'тёмная вода закручивается в огромный водоворот, свет исчезает',
     "Deep dark water swirling into a vast whirlpool of indigo and black, the last light disappearing into it."),
    ('U11', 'чёрное беззвёздное ночное небо над морем',
     "A pitch-black starless and moonless night over an endless black sea, heavy black clouds, only the faintest cold glint on the wave crests."),
    ('U12', 'тёмная глубина под водой: слои от синего к чёрному',
     "Deep in the open ocean far from any coast: layers of water fading from deep navy blue to pure black, no light from above, only a few faint floating particles, empty and vast."),
    ('U13', 'почти полная тьма с едва различимыми изогнутыми стенами, в центре крошечная точка света',
     "Almost total darkness with barely visible curved walls, and in the centre one tiny point of light."),
    ('U15', 'крошечная точка света в бездне разгорается, лучи расходятся',
     "In the dark abyss a tiny point of light growing brighter, soft rays spreading out through the deep blue water."),
    ('U16', 'на дне моря поднимается мягкий столб света вверх',
     "At the very bottom of the sea a soft column of light rising upward through the dark water toward the far surface."),
    ('U17', 'три мягких огонька поднимаются сквозь тёмную воду',
     "Three soft glowing lights rising one after another through dark teal water toward the surface."),
    ('U19', 'поверхность моря снизу, освещённая восходом',
     "The surface of the sea seen from below, lit by the sunrise, shimmering gold and teal, the darkness left behind."),
    ('U20', 'тихий песчаный берег на рассвете, мелкие волны, на песке растёт большая зелёная тыквенная лоза',
     "A quiet sandy shore at sunrise, gentle waves, a large leafy green gourd vine growing on the sand, peaceful rescue."),
    ('U21', 'солнце встаёт над спокойным морем, золотая дорожка на воде',
     "The sun rising over a calm sea, a golden path of light on the water, coral and amber sky."),
    ('U22', 'уютная маленькая комната ночью, молитвенный коврик у окна, лунный свет',
     "A cozy small room at night, a prayer rug laid near an open window, moonlight and stars, calm."),
    ('U24', 'над спящим городом ночью вверх поднимается множество маленьких огоньков',
     "Many small soft glowing lights rising slowly into the starry night sky from the flat roofs of a sleeping old Middle-Eastern town "
     "of sand-coloured houses with one small mosque minaret, like prayers going up (no domes with crosses, no churches, no lanterns held by anyone)."),
    ('U28', 'маленькая мечеть на холме на рассвете, к ней ведёт тропинка',
     "A small simple mosque with a minaret on a hill at dawn, a well-trodden path leading up to it."),
    ('U30', 'стол ночью: маленькая лампа, чашка чая, закрытая книжечка',
     "A quiet desk at night with a small warm lamp, a cup of tea and a small closed book, calm — the right time to learn."),
    # ---------- пещера ----------
    ('C01', 'ночь над скалистыми горами, высоко маленький вход в пещеру, звёзды',
     f"Night over rocky mountains near Mecca, {CAVE} with its small dark opening near the summit, stars above."),
    ('C02', 'изнутри маленькой скальной пещеры: узкий вход, за ним звёздное небо',
     "View from inside a small rocky cave looking out through its narrow entrance to a starry night sky, rough granite walls."),
    ('C03', 'песок и камни у входа в пещеру ночью, свежие следы подходят совсем близко',
     "Sandy rocks right outside a small cave entrance at night, fresh footprints coming very close to the opening, tension, moonlight."),
    ('C05', 'внутри пещеры спокойно: мягкий лунный свет, видны звёзды',
     "Inside the small rocky cave everything is calm: soft moonlight on the rock, stars visible through the entrance, deep peace."),
    ('C06', 'рассвет над горами, вход в пещеру освещён первым светом',
     f"Dawn breaking over the mountains, {CAVE}, its entrance lit by the first warm light."),
    # ---------- обещание 94:5-6 ----------
    ('P01', 'над долиной уходит гроза: дождь ещё идёт, а солнце уже прорвалось, радуга',
     "A storm passing over a valley: rain still falling while sunlight already breaks through, a rainbow, wet glowing hills."),
    ('P02', 'узкий горный проход в тени, а в самом его конце — яркий восход',
     "A narrow rocky mountain pass in deep shadow, and right at its end a bright sunrise visible."),
    ('P03', 'тёмное ночное небо, на горизонте уже светится первая полоска зари',
     "A dark night sky where the first thin line of dawn already glows on the horizon above calm hills."),
    ('P04', 'зелёный росток пробивается сквозь сухую потрескавшуюся землю в раннем свете',
     "A green shoot pushing up through cracked dry earth in the early morning light, dew on its leaves."),
    # ---------- призыв ----------
    ('T01', 'два окна на тёмной улице ночью: одно светится, его свет дотягивается до другого',
     "Two windows facing each other across a narrow dark street at night: one is warmly lit, and its light reaches across to the other dark window."),
    ('T04', 'цепочка следов на песке через дюну к восходу, рядом тёплый свет',
     "Footprints in smooth sand leading over a dune toward a rising sun, golden light, long soft shadows, a sense of a lasting trace."),
    ('T05', 'большая открытая арка в конце тёмного коридора, за ней сияющий восход над морем',
     "A grand open archway at the end of a dark corridor, opening onto a radiant sunrise over the sea."),
    # ---------- обложка ----------
    ('COV', 'обложка: слева тёмное штормовое море с молнией, справа море расступилось и сухая дорога ведёт к сияющему восходу; слева сверху место под надпись',
     "Dramatic hero image for a video thumbnail. The left half: a dark stormy sea at night, indigo and teal, a lightning bolt. "
     f"The right half: {SPLIT_SEA}, the path leading to a brilliant coral and golden sunrise that bursts with light. "
     "The upper-left area is darker and calmer, empty, for a title. High contrast, vivid colours."),
]

PLACE = [
    # крючок: с первого кадра огонь с садом и крупная плашка
    ("Un feu qui ne brûle pas", 'H01'),
    ("Une mer qui s'ouvre", 'H02'),
    ("Un homme au fond", 'H03'),
    ("Cinq prophètes ont touché", 'H05'),
    ("Et chaque fois", 'H06'),
    ("Reste jusqu'au bout", 'H07'),
    ("Le Prophète paix et salut sur lui a dit que", 'H08'),
    # обещание выхода
    ("D'abord, une promesse", 'I01'),
    ("Et quiconque craint Allah", 'I02'),
    ("et lui accordera Ses dons", 'I03'),
    ("Une issue. Pas forcément", 'I04'),
    ("Aujourd'hui, cinq histoires", 'I06'),
    ("Cinq moments où", 'I07'),
    ("Et pour chacun", 'I09'),
    ("Comme toujours sur cette chaîne", 'I10'),
    # Нух
    ("Histoire numéro un", 'N01'),
    ("Nouh a appelé son peuple", 'N02'),
    ("Le Coran dit, traduction du sens : « Il demeura", 'H07'),
    ("Neuf cent cinquante ans", 'N04'),
    ("Et la réponse ? Des moqueries", 'N06'),
    ("Le Coran raconte que", 'N07'),
    ("Et après tout ce temps", 'N10'),
    ("Alors Nouh a fait une invocation", 'N11'),
    ("Et la réponse est venue du ciel", 'N13'),
    ("et Nous fîmes jaillir", 'N14'),
    ("Le moment le plus dur", 'N15'),
    ("Nouh l'a appelé", 'N16'),
    ("Il a répondu : « Je vais", 'N17'),
    ("Et les vagues les ont séparés", 'N18'),
    ("Puis il fut dit", 'N19'),
    ("et l'arche s'installa", 'N21'),
    ("La leçon de Nouh", 'N22'),
    # Ибрахим
    ("Histoire numéro deux", 'B01'),
    ("Ibrahim a grandi", 'B02'),
    ("Il a parlé à son père", 'B03'),
    ("Il a parlé à son peuple", 'B04'),
    ("Personne n'a voulu écouter", 'N06'),
    ("Alors un jour", 'B02'),
    ("il a brisé leurs idoles", 'B07'),
    ("toutes, sauf la plus grande", 'B08'),
    ("Et ils ont baissé la tête", 'B07'),
    ("Mais au lieu de réfléchir", 'B12'),
    ("Ils ont allumé un brasier", 'B13'),
    ("Et à cet instant", 'B14'),
    ("Ibn 'Abbâs", 'B15'),
    ("Elle est écrite à l'écran", 'B14'),
    ("Et Allah a répondu", 'B16'),
    ("Le feu est resté du feu", 'H01'),
    ("Celui qui a créé le feu", 'B18'),
    ("La leçon d'Ibrahim", 'B19'),
    ("C'est la même phrase", 'B21'),
    ("qu'une armée se rassemblait", 'B22'),
    # пауза 1
    ("Deux histoires sur cinq", 'K01'),
    # Юсуф
    ("Histoire numéro trois", 'Y01'),
    ("L'histoire que le Coran appelle", 'Y02'),
    ("Youssouf est encore un enfant", 'Y03'),
    ("Ses frères, jaloux", 'Y05'),
    ("décident de le jeter", 'Y06'),
    ("Une caravane passe", 'Y07'),
    ("et le vend pour", 'Y08'),
    ("En Égypte, il grandit", 'Y09'),
    ("On l'accuse injustement", 'Y10'),
    ("Et il préfère la prison", 'Y11'),
    ("Et il reste enfermé", 'Y12'),
    ("Pendant ce temps, son père", 'Y14'),
    ("Et il ajoute", 'Y16'),
    ("Puis, un jour, tout change", 'Y19'),
    ("Le roi fait un rêve", 'Y18'),
    ("Et l'homme oublié", 'Y20'),
    ("Des années plus tard", 'Y21'),
    ("Il leur dit", 'Y23'),
    ("Et quand toute sa famille", 'Y24'),
    ("Des savants ont remarqué", 'B15'),
    ("il ne parle pas du puits", 'Y26'),
    ("La leçon de Youssouf", 'Y27'),
    # Муса
    ("Histoire numéro quatre", 'M01'),
    ("Pharaon se prenait", 'M02'),
    ("Allah ordonne à Moussa", 'M03'),
    ("Au lever du soleil", 'M05'),
    ("Devant eux : la mer", 'M06'),
    ("Derrière eux : l'armée", 'M05'),
    ("Les compagnons de Moussa", 'M08'),
    ("Humainement, ils avaient raison", 'M06'),
    ("Et Moussa répond", 'M10'),
    ("Alors Allah lui révèle", 'M11'),
    ("La mer se fend", 'H02'),
    ("Moussa et les siens", 'M13'),
    ("Pharaon les suit", 'M14'),
    ("La leçon de Moussa", 'M15'),
    ("Allah peut la créer", 'M16'),
    # пауза 2
    ("Quatre histoires sur cinq", 'K02'),
    # Юнус
    ("Histoire numéro cinq", 'U01'),
    ("Il est parti, en colère", 'U04'),
    ("Il monte sur un bateau", 'U05'),
    ("En pleine mer", 'U06'),
    ("et le sort tombe", 'U07'),
    ("Il est jeté à l'eau", 'U08'),
    ("Et un énorme poisson", 'U09'),
    ("la ténèbre de la nuit", 'U11'),
    ("celle de la mer", 'U12'),
    ("Pas de lumière", 'U13'),
    ("Personne pour l'entendre", 'U15'),
    ("Et c'est là, au fond de tout", 'U16'),
    ("Regarde ce qu'elle contient", 'U17'),
    ("Et Allah dit, traduction du sens : « Nous", 'U19'),
    ("et le sauvâmes", 'U20'),
    ("Et c'est ainsi que Nous sauvons", 'U21'),
    ("Les croyants. Pas seulement", 'U22'),
    ("Et le Prophète paix et salut sur lui a dit : « L'invocation", 'B21'),
    ("aucun musulman ne l'invoque", 'U24'),
    ("Rapporté par at-Tirmidhi", 'B15'),
    ("Et Allah dit aussi", 'U12'),
    ("La leçon de Younous", 'U28'),
    ("N'attends pas le fond", 'U30'),
    # пещера
    ("Et le dernier des prophètes", 'C01'),
    ("Poursuivi, caché dans une grotte", 'C02'),
    ("Leurs poursuivants", 'C03'),
    ("Et le Prophète paix et salut sur lui a répondu", 'C05'),
    ("Rapporté par al-Boukhari et Muslim", 'B15'),
    ("Et le Coran rapporte", 'C06'),
    # повторение
    ("Récapitulons", 'K05'),
    ("Nouh : dis", 'N21'),
    ("Ibrahim : Allah", 'B16'),
    ("Youssouf : l'épreuve", 'Y26'),
    ("Moussa : mon Seigneur", 'M13'),
    ("Younous : la phrase", 'U21'),
    # обещание
    ("Et souviens-toi", 'P01'),
    ("À côté de la difficulté est, certes, une facilité ! À côté", 'P02'),
    ("Le mot arabe", 'P03'),
    ("La facilité est peut-être", 'P04'),
    # призыв
    ("Si cette vidéo", 'T01'),
    ("Et dis-moi en commentaire : quelle", 'K05'),
    ("Abonne-toi", 'T04'),
    ("Qu'Allah t'accorde", 'T05'),
]

# центр вертикального кадра для Shorts (доля ширины), если главное не в середине
VCX = {}


def prompt(pid):
    for x in P:
        if x[0] == pid:
            return x[2] + ' ' + (NIGHT_STYLE if pid in NIGHT_IDS else STYLE)
    raise KeyError(pid)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'prompts':
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        ids = sys.argv[3:] or [x[0] for x in P]
        for i in ids:
            open(os.path.join(out, i + '.txt'), 'w').write(prompt(i))
        print(len(ids), 'prompts')
    elif len(sys.argv) >= 2 and sys.argv[1] == 'check':
        ids = {x[0] for x in P}
        used = {s for _, s in PLACE}
        print('картинок', len(ids), 'мест', len(PLACE), 'не использованы', sorted(ids - used - {'COV'}), 'нет в P', sorted(used - ids))
    else:
        print(__doc__)
