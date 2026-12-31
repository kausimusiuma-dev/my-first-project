#!/usr/bin/env python3
"""Серия 6 «Le Nouvel An : 5 mots du Prophète ﷺ»: картинки под смысловые фразы озвучки.

Вид нарочно другой, чем в сериях 4 и 5: зимняя ночь — полночно-синий, серебро и иней,
тёплое золото фонарей; сквозной образ — серебряные песочные часы и отрывной календарь
без цифр. Исламские сцены (Медина, Иды, Рамадан) — тёплый рассветный и фонарный свет.

Адаб: людей, лиц, рук, силуэтов, теней людей и животных нет (ящерицу не рисуем — только
узкая тёмная расщелина в скале). Статуй и идолов нет (Януса нет — только старая двустворчатая
дверь). Церквей, крестов, ёлок и алкоголя нет. Фейерверк — только над пустым городом.
Текста, букв и цифр на картинках нет (календарь и циферблат — без цифр).

P — картинки, которые надо нарисовать: (id, что на картинке по-русски, промпт).
PLACE — порядок показа под голос: (якорь, id). Якорь — первые слова фразы, как они звучат
в озвучке (« ﷺ » звучит как « paix et salut sur lui »).

usage: ep06_pictures.py prompts OUT_DIR [ID ...] | check
"""
import os, sys

STYLE = ("3D animated feature film style, soft rounded shapes, rich detail, 16:9 widescreen. "
         "Winter night palette: deep midnight blue, silver, frost white, with warm golden lantern light as the accent. "
         "Calm, reflective, slightly magical mood. "
         "No people, no human figures, no faces, no hands, no silhouettes or shadows of people, no animals, no birds, "
         "no statues, no idols, no crosses, no churches, no Christmas trees, no alcohol bottles or glasses. "
         "No text, no letters, no numbers, no digits on clocks or calendars, no logos, no watermark. "
         "Full-bleed picture that fills the whole frame edge to edge: no borders, no black bars, no letterbox. "
         "Keep the main subject in the middle, away from the very top and bottom edges.")
WARM_STYLE = ("3D animated feature film style, soft rounded shapes, rich detail, 16:9 widescreen. "
              "Warm golden-hour and lantern light, sand, terracotta, palm green and soft turquoise, peaceful and joyful mood. "
              "No people, no human figures, no faces, no hands, no silhouettes or shadows of people, no animals, no birds, "
              "no statues, no idols. No text, no letters, no numbers, no logos, no watermark. "
              "Full-bleed picture that fills the whole frame edge to edge: no borders, no black bars, no letterbox. "
              "Keep the main subject in the middle, away from the very top and bottom edges.")
HOURGLASS = "a tall ornate silver hourglass with a frosted glass body and fine glowing golden sand"
CAL = "a thick tear-off day calendar block whose pages are completely blank, without any numbers or letters"
CITY = "a modern European city skyline at midnight in winter, rooftops with snow, completely empty streets"
FIREWORKS = "golden and silver fireworks bursting far away in the night sky"
MEDINA = "the ancient oasis town of Medina: mud-brick houses, palm groves and low hills"
LANTERN = "a traditional Middle-Eastern brass lantern with patterned cut-outs glowing warm gold"
QURAN = "an open Quran on a carved wooden stand, its script soft and unreadable, glowing gently"

P = [
    # ---------- крючок ----------
    ('H01', 'серебряные песочные часы перед ночным городом, вдали фейерверк', f"{HOURGLASS} standing on a snowy windowsill in the foreground, sand falling, and behind it {CITY} with {FIREWORKS}."),
    ('H02', 'пустые крыши ночного города в снегу, над ними фейерверк', f"{CITY}, seen from above the rooftops, with {FIREWORKS} reflected in the river, snow gently falling."),
    ('H03', 'окно с тёплым фонарём на подоконнике, за окном фейерверк над городом', f"A quiet room at night: {LANTERN} on the windowsill of a tall window, frost on the glass, and outside {FIREWORKS} over the city."),
    ('H04', 'старый свиток на столе у масляной лампы, над ним пять золотых огоньков', "An old parchment scroll partly unrolled on a dark wooden desk beside a small brass oil lamp, the parchment is blank; above it five small golden orbs of light float in a row."),
    ('H05', 'четыре фонаря в ряд на тёмной дороге к далёкому свету', f"Four tall {LANTERN.replace('a traditional', 'traditional')}s standing in a row along a dark snowy path that leads to a distant soft light on the horizon, starry sky."),
    ('H06', 'отрывной календарь, листы улетают в ночной ветер', f"{CAL} on a table by an open window at night, its blank pages tearing off one by one and flying away into the dark wind and snow."),
    # ---------- вступление ----------
    ('I01', 'две соседние двери на заснеженной улице, тёплый свет', "Two neighbouring front doors of cosy terraced houses side by side on a snowy street at night, each with a warm porch light and a small doormat, peaceful."),
    ('I02', 'раскрытый Коран на подставке, мягкий свет', f"{QURAN}, on a soft carpet near a window, a small lamp, calm night light."),
    ('I03', 'пять светящихся камней через тёмное озеро к освещённым воротам', "Five glowing stepping stones crossing a dark still lake toward an ornate arched gate full of warm light, mist on the water."),
    ('I04', 'раскрытая коробка с подарком, из неё льётся свет; в окне полумесяц', "An opened gift box with a golden ribbon on a wooden table, warm light pouring out of it, a crescent moon visible through the window behind."),
    # ---------- часть 1 ----------
    ('K01', 'пять серебряных фонарей в тёмной арочной галерее', f"Five {LANTERN.replace('a traditional', 'traditional')}s hanging in a row in a long dark arched stone gallery, their light making patterns on the floor."),
    ('A101', 'старый двор Медины в сумерках, пальмы, глиняные стены, лампа', f"A quiet courtyard in {MEDINA} at dusk, mud-brick walls, two palm trees, a small oil lamp glowing on a ledge."),
    ('A102', 'стопка старых кожаных книг хадисов на резной полке, лампа', "A stack of old leather-bound books with plain spines on a carved wooden shelf in an old library, a brass oil lamp beside them, warm light."),
    ('A103', 'лупа над старым пергаментом, свет лампы', "A brass magnifying glass resting over an old blank parchment on a desk, lamp light gleaming in the lens."),
    ('A104', 'пустой стадион ночью, на кресле — футболка и шарф клуба без логотипов', "An empty football stadium at night under floodlights, a plain team jersey and a striped scarf without any logos draped over one seat in the stands, coloured flags without symbols."),
    ('A105', 'окно на улице, увешанное флагами и шарфами одного клуба', "A city apartment window and balcony decorated entirely with plain striped flags and scarves in the same two club colours, no logos, evening light."),
    ('A106', 'следы, ступающие точно в чужие следы на снегу', "Footprints in fresh snow on a quiet path where a second set of footprints steps exactly inside the first ones, lit by a street lamp."),
    ('A107', 'стрелка компаса поворачивается на деревянном столе', "An antique brass compass on a wooden table, its needle turning, a soft glow around it, night."),
    ('A108', 'луч маяка в тумане ночью', "A lighthouse on a rocky shore at night, its strong beam cutting through thick fog over a dark sea."),
    ('A109', 'классическая исламская библиотека с высокими полками и лампами', "A classical Islamic library hall with tall carved wooden bookshelves, rolling ladders, hanging brass lamps and patterned carpets, warm light."),
    ('A110', 'три закрытые резные двери разного стиля в полутёмном зале', "Three closed wooden doors of different shapes standing side by side in a dim stone hall: one round-arched, one square, one with a horseshoe arch; plain planks with iron studs, simple round ring handles and only geometric star patterns, each lit by its own small lantern."),
    ('A111', 'телефон, ключи от машины, стетоскоп и пальто на столе', "A modern still life on a wooden table: a smartphone with a dark screen, car keys, a stethoscope and a folded winter coat, soft daylight."),
    ('A112', 'современная машина на заснеженной улице под фонарями', "A modern car parked on a quiet snowy street under warm street lamps at night, snowflakes in the light."),
    ('A113', 'свёрнутое письмо с восковой печатью на старом столе, перо и чернила', "A rolled letter tied with a cord and sealed with dark red wax on an old wooden desk, a reed pen and an ink pot, oil lamp light."),
    ('A114', 'простой серебряный перстень-печать рядом с оттиском на пергаменте', "A simple silver signet ring lying next to a round dark wax seal impression on parchment, the seal has no letters, soft lamp light."),
    ('A115', 'старая латунная астролябия и свиток', "An old brass astrolabe and a rolled scroll on a wooden table by a window, morning light."),
    ('A116', 'развилка двух дорог ночью в снегу, одна освещена фонарями', "A fork of two paths in a snowy landscape at night: one path dark, the other lined with warm glowing lanterns leading forward."),
    ('A117', 'фейерверк над пустой площадью с башней часов без цифр', f"An empty city square in the snow at midnight with a tall square clock tower with a flat stone top (no spire, no roof, nothing on top), its clock face has no numbers, only plain marks, {FIREWORKS} above."),
    # ---------- часть 2 ----------
    ('K02', 'руины римского форума ночью под звёздами, снег', "Ancient Roman forum ruins with tall broken marble columns at night under a sky full of stars, light snow on the stones."),
    ('B201', 'зимнее поле на рассвете, низкое солнце', "A frozen winter field at sunrise, a low pale sun on the horizon, frost on every blade of grass, ordinary and quiet."),
    ('B202', 'солнце и луна в одном небе над заснеженным полем', "The sun and a pale moon both visible in the same winter sky above a snowy field and a line of bare trees."),
    ('B203', 'руины римского форума с колоннами в снегу днём', "Ancient Roman forum ruins with columns and arches in soft winter daylight, snow on the steps."),
    ('B204', 'мраморные солнечные часы и свиток в римском дворе', "An ancient marble sundial without numbers in a Roman courtyard with columns, a rolled scroll on a stone bench beside it."),
    ('B205', 'огромная древняя двустворчатая дверь, приоткрытая, свет изнутри', "A huge ancient double wooden door in a Roman stone archway, slightly open, warm light spilling out from inside; plain iron ring handles fixed directly to the wood, no animal heads, no faces, no statues."),
    ('B206', 'из арки две дороги: одна в тёмное прошлое, другая в светлое', "Seen through an ancient stone archway, a road splits in two: one way disappears into dark evening mist, the other leads toward a bright morning horizon."),
    ('B207', 'маленькие подарки в ткани, монеты, мёд и лавровые ветви на каменном столе', "Small gifts wrapped in cloth, a few old bronze coins, little jars of honey, dates, figs and laurel branches on an ancient stone table."),
    ('B208', 'современные подарки с лентами на столе во французской квартире, снег за окном', "Wrapped presents with ribbons on a table in a cosy Parisian apartment, a tall window with snow falling outside, no Christmas tree."),
    ('B209', 'старый раскрытый альманах на столе со свечой', "An old 16th-century almanac book lying open on a wooden desk, its pages blank, a candle and a quill beside it."),
    ('B210', 'страницы старого календаря трепещут на ветру', "Pages of an old paper calendar without numbers fluttering in the wind and flying across a dark winter sky."),
    ('B211', 'королевский свиток с красной печатью на бархатном столе у окна замка', "An official decree scroll with a plain red wax seal and a ribbon on a dark blue velvet desk beside a tall window looking out on a snowy city at night; the scroll is blank; no emblems, no coats of arms, no lilies, no towers with spires."),
    ('B212', 'дорога в снегу от древних руин к огням современного города', "A long winding road in the snow leading from ancient stone ruins in the foreground to the lights of a modern city far away."),
    ('B213', 'пустая улица ночью с гирляндами огней', "An empty city street at night decorated with strings of golden lights between the buildings, snow on the pavement, nobody there."),
    ('B214', 'фейерверк над рекой и мостами, пустая набережная', f"{FIREWORKS} above a river with stone bridges, an empty quay with lamps, reflections in the water."),
    ('B215', 'конфетти и серпантин на пустом полу после праздника, часы без цифр', "Confetti and paper streamers scattered on an empty wooden floor after a party, a wall clock with no numbers near midnight, night light from a window."),
    ('B216', 'старая Медина на рассвете, пальмовая роща, дорога к ней', f"Dawn over {MEDINA}, a sandy path leading toward the palm grove, soft pink and gold sky."),
    # ---------- пауза 1 ----------
    ('X01', 'песочные часы наполовину пусты на подоконнике', f"{HOURGLASS} half emptied on a frosty windowsill, night city lights blurred behind."),
    # ---------- часть 3 ----------
    ('K03', 'праздничный двор с фонарями на закате', f"A festive courtyard with arches at sunset, many {LANTERN.replace('a traditional', 'traditional')}s hanging, a small fountain, joyful."),
    ('C301', 'Медина на рассвете: глиняные дома и пальмы', f"{MEDINA} at sunrise, wide view, golden light on the mud-brick houses and palm trees."),
    ('C302', 'пустая древняя площадь в пустыне с цветными тканями', "An empty ancient Arabian market square at dusk decorated with colourful cloths hanging between palm trunks."),
    ('C303', 'две финиковые пальмы рядом в сумерках Медины', "Two date palm trees side by side in the warm dusk of an old oasis town, a crescent moon rising."),
    ('C304', 'древние шатры в пустыне на закате', "Old cloth tents of a desert camp at sunset, lanterns hanging at the entrances, sand dunes behind."),
    ('C305', 'двор ранней мечети: стволы пальм, кровля из листьев, лучи света', "The courtyard of an early simple mosque with columns made of palm trunks and a roof of palm fronds, rays of sunlight falling through, sandy floor."),
    ('C306', 'старая деревянная дверь открывается в светлый сад', "An old wooden door opening onto a bright lush garden with flowers and a fountain, light streaming in."),
    ('C307', 'глиняная миска, полная свежих фиников', "A clay bowl overflowing with fresh shiny dates and a pomegranate on a wooden tray, warm light."),
    ('C308', 'засохший цветок в горшке рядом с пышно цветущим', "On a sunny windowsill, a small withered plant in a pot beside a pot overflowing with fresh blooming flowers."),
    ('C309', 'утро Ида: мечеть на рассвете с фонарями и полумесяцем', "Eid morning: a beautiful mosque with a dome and minaret at sunrise, festive lanterns and garlands, a thin crescent moon fading in the sky."),
    ('C310', 'новая сложенная одежда и подарки на кровати, утренний свет', "Neatly folded new festive clothes and wrapped gifts with ribbons on a bed in morning light, a paper lantern hanging by the window."),
    ('C311', 'длинный праздничный стол: блюда, финики, чайники, сладости', "A long festive table set for a family feast: dishes, dates, sweets, teapots and glasses of tea, flowers, warm light, nobody seated."),
    ('C312', 'детская обувь у двери, воздушные шары и подарочные пакетики', "Small children's shoes lined up by a front door with colourful balloons and little gift bags, Eid paper lanterns, morning light."),
    ('C313', 'золотой полумесяц над минаретом на закате, фонари', "A golden crescent moon above a minaret at sunset, festive lanterns glowing along the mosque wall."),
    ('C314', 'мечеть в пятничный полдень, ряды обуви у входа', "A mosque entrance at Friday noon in bright sunlight, wooden shoe racks full of many pairs of shoes, nobody visible."),
    ('C315', 'ряды маленьких светящихся фонарей вдоль стены мечети', "Rows and rows of many small glowing lanterns along the wall of a mosque courtyard at dusk."),
    ('C316', 'старинная исламская улица ночью с фонарями и гирляндами', "A beautiful old Islamic street at night with lantern garlands, arches and patterned tiles, warm and joyful."),
    # ---------- часть 4 ----------
    ('K04', 'следы на песке пустыни уходят вдаль', "Footprints in desert sand leading far into the distance under an evening sky."),
    ('D401', 'пустыня в сумерках: цепочка следов идёт за другой цепочкой', "Desert at dusk: one long line of footprints following exactly another line of footprints over the dunes."),
    ('D402', 'много следов, ступающих в одни и те же следы', "Close view of sand where many footprints step precisely into the same footprints, one after another, low warm light."),
    ('D403', 'узкая тёмная расщелина в скале пустыни', "A narrow dark crack at the foot of a desert rock, small and empty, dust and pebbles around it, nothing inside."),
    ('D404', 'пальмовая роща Медины вечером с простой лампой', f"The palm grove of {MEDINA} in the evening, a simple oil lamp glowing on a low wall."),
    ('D405', 'та же узкая расщелина вблизи, пустая и пыльная', "Close-up of a narrow, dusty, dark crack in a rock, cramped and empty, a beam of light showing there is nothing of value inside."),
    ('D406', 'длинная цепочка следов уходит прямо в расщелину', "A long trail of footprints in the sand leading straight into a narrow dark crack in a rock."),
    ('D407', 'ряды одинаковых праздничных колпаков на пустых стульях', "Rows of identical party hats placed on rows of identical empty chairs in a dim hall, repetitive and strange."),
    ('D408', 'река вытекает из источника, скрытого в тумане', "A river flowing toward the viewer from a source hidden in thick fog, unknown origin, cold dawn light."),
    ('D409', 'раскрытый Коран на подставке у окна на рассвете', f"{QURAN} by a window at dawn, soft light falling across it."),
    ('D410', 'стопка старых томов тафсира и масляная лампа в углу мечети', "A stack of old thick volumes of Quran commentary and a brass oil lamp in a quiet corner of a mosque, carpets, warm light."),
    ('D411', 'тропа уходит от шумного города с фейерверком к тихой мечети на холме', f"A path that turns away from a city lit by {FIREWORKS} and leads up toward a calm small mosque on a hill under the moon."),
    # ---------- пауза 2 ----------
    ('X02', 'песочные часы почти пусты', f"{HOURGLASS} with the upper bulb almost empty, a last thin stream of sand, dark blue background."),
    # ---------- часть 5 ----------
    ('K05', 'рассвет над заснеженными холмами, песочные часы на камне', f"Sunrise over snowy hills, {HOURGLASS} standing on a rock in the foreground, warm light touching the snow."),
    ('E501', 'два соседних балкона с цветами, на одном фонарь, снег', f"Two neighbouring balconies with potted plants, one with {LANTERN}, snow falling softly, friendly evening light."),
    ('E502', 'тарелка домашней выпечки, накрытая салфеткой, у двери соседа', "A plate of homemade pastries covered with an embroidered napkin, placed on a doormat in front of a neighbour's door, warm hallway light; plain cloth with a simple blue geometric border. No holly, no red berries, no pine sprigs, no Christmas decorations."),
    ('E503', 'офисный стол с двумя чашками кофе и растением', "An office desk with two cups of coffee side by side, a small green plant and a laptop, warm morning light, nobody there."),
    ('E504', 'дверь с праздничной гирляндой и спокойная дверь с фонарём', f"Two doors in a corridor: one decorated only with paper triangle bunting and shiny silver streamers, the other simple and calm with {LANTERN} beside it. No holly, no red berries, no pine sprigs, no Christmas decorations. No baubles."),
    ('E505', 'комната ночью: молитвенный коврик к окну, лампа, снег, вдали фейерверк', f"A calm bedroom at night: a prayer rug laid out toward the window, a small lamp, snow outside and {FIREWORKS} very far away."),
    ('E506', 'песочные часы: весь песок пересыпался', f"{HOURGLASS} in which all the sand has fallen to the bottom, the upper bulb empty, still and silent."),
    ('E507', 'листы календаря улетают над тёмным морем', f"Blank pages torn from {CAL.replace('a thick', 'thick')} flying away over a dark sea at night, carried by the wind toward the horizon."),
    ('E508', 'берег реки в Басре в сумерках, пальмы, лодки из тростника', "An old riverside in Basra at dusk with palm trees and empty reed boats tied to the bank, calm water reflecting the sky."),
    ('E509', 'солнце садится, с календаря падает лист', f"A sunset seen through a window while a single blank page falls from {CAL} on the sill. No holly, no red berries, no pine sprigs, no Christmas decorations."),
    ('E510', 'фейерверк над городом отражается в воде', f"{FIREWORKS} above the city reflected in still dark water, empty embankment."),
    ('E511', 'песочные часы крупно: внизу полно, вверху почти пусто', f"Close-up of {HOURGLASS}: the lower bulb nearly full, the upper bulb nearly empty, sand still running."),
    ('E512', 'стакан воды, свежие фрукты и открытые карманные часы без цифр', "A glass of water, fresh fruit and an open silver pocket watch without numbers on a table in bright morning light."),
    ('E513', 'пустынная дорога между горами на рассвете', "A desert road winding between dark rocky mountains at dawn, the sky turning gold."),
    ('E514', 'одинокая тропа через горы к зелёному оазису с пальмами на рассвете', "A lone path through desert mountains leading down toward a green oasis of palm trees at sunrise."),
    ('E515', 'тонкий полумесяц над минаретом зимней ночью', "A thin crescent moon above a minaret in a clear winter night sky full of stars."),
    ('E516', 'рамаданский фонарь, финики и стакан воды, полумесяц в окне', f"{LANTERN} on a table with a plate of dates and a glass of water, a crescent moon visible through the window."),
    ('E517', 'четыре больших фонаря в ряд на огромной равнине под звёздами', f"Four large {LANTERN.replace('a traditional', 'traditional')}s standing in a row on a vast quiet plain under a starry sky."),
    ('E518', 'песочные часы на камне', f"{HOURGLASS} standing on a flat stone in a quiet landscape, soft light."),
    ('E519', 'раскрытые книги и лампа', "Several open books with blank pages and a brass oil lamp on a wooden desk, a calm study corner."),
    ('E520', 'монеты и старый кожаный кошелёк на столе', "Gold and silver coins spilling from an old leather purse on a wooden table, lamp light."),
    ('E521', 'пара поношенной обуви на пороге на рассвете', "A pair of well-worn walking shoes on a doorstep at dawn, a long road leading away from the door."),
    ('E522', 'высокая стопка пустых листов календаря, сверху фонарь', f"A tall stack of blank calendar pages with {LANTERN} placed on top, glowing in the dark."),
    # ---------- три дела ----------
    ('F01', 'блокнот и ручка на столе у окна ночью, снег, лампа', "A notebook with blank pages and a pen on a desk by a window at night, snow falling outside, a small lamp."),
    ('F02', 'прикроватная тумбочка: блокнот, лампа, сложенный коврик', "A bedside table with a small notebook and a warm lamp, a folded prayer rug beside the bed, quiet night."),
    ('F03', 'латунные весы на деревянном столе в свете лампы', "Old brass balance scales on a wooden table in lamp light, perfectly still."),
    ('F04', 'фонарь Рамадана на подоконнике, раскрытый Коран, финики', f"{LANTERN} on a windowsill, {QURAN.replace('an open', 'an open')} and a bowl of dates beside it, evening."),
    ('F05', 'детская комната с украшениями к Иду: бумажные фонарики, полумесяцы', "A children's bedroom decorated for Eid with paper lanterns, a garland of crescents and stars, and small gift bags, morning light, nobody there."),
    # ---------- призыв ----------
    ('T01', 'телефон на столе рядом с чашкой чая', "A smartphone with a softly glowing blank screen on a wooden table next to a cup of tea, cosy evening. No holly, no red berries, no pine sprigs, no Christmas decorations."),
    ('T02', 'полумесяц и звёзды над пустыней ночью', "A crescent moon and bright stars above desert dunes at night."),
    ('T03', 'яркий рассвет над пальмовым оазисом', "A bright sunrise over a palm oasis, golden light, hopeful."),
    ('T04', 'песочные часы в золотом утреннем свете', f"{HOURGLASS} in golden morning light, the sand glowing, peaceful."),
    # ---------- обложка ----------
    ('COV', 'обложка: слева фейерверк над пустым городом, справа большие серебряные песочные часы и полумесяц', f"Left half: {CITY} with bright {FIREWORKS}. Right half: a large {HOURGLASS.replace('a tall ', '')} and a thin golden crescent moon in a deep blue sky. Strong contrast, lots of empty dark sky at the top for a title."),
]
WARM_IDS = {'A101', 'B216', 'K03', 'C301', 'C302', 'C303', 'C304', 'C305', 'C306', 'C307', 'C308', 'C309', 'C310', 'C311',
            'C312', 'C313', 'C314', 'C315', 'C316', 'K04', 'D401', 'D402', 'D403', 'D404', 'D405', 'D406', 'E508', 'E513',
            'E514', 'T02', 'T03'}

PLACE = [
    # крючок
    ("Dix. Neuf. Huit", 'H01'),
    ("Le 31 décembre", 'H02'),
    ("Et beaucoup de musulmans", 'H03'),
    ("Pourtant, le Prophète", 'H04'),
    ("Et reste jusqu'au bout", 'H05'),
    ("Personne n'y échappera", 'H06'),
    # вступление
    ("Avant de commencer", 'I01'),
    ("On ouvre le Coran", 'I02'),
    ("Aujourd'hui, cinq parties", 'I03'),
    ("Puis ce que le Prophète", 'C301'),
    ("Parce que l'islam", 'I04'),
    # часть 1
    ("Partie un", 'K01'),
    ("Abdallah ibn Omar", 'A101'),
    ("Ce hadith est rapporté", 'A102'),
    ("Cinq mots. Mais regarde", 'A103'),
    ("Pense à quelqu'un", 'A104'),
    ("Personne n'a besoin", 'A105'),
    ("L'imitation, ce n'est jamais", 'A106'),
    ("Et souvent, le cœur", 'A107'),
    ("Mais attention", 'A108'),
    ("Les savants expliquent", 'A109'),
    ("ses fêtes religieuses", 'A110'),
    ("La voiture, le téléphone", 'A111'),
    ("Ce n'est pas de l'imitation", 'A112'),
    ("Le Prophète paix et salut sur lui lui-même", 'A113'),
    ("Alors il s'est fait faire", 'A114'),
    ("Un outil utile", 'A115'),
    ("La vraie question, c'est", 'A116'),
    ("Et c'est là que", 'A117'),
    # часть 2
    ("Partie deux", 'K02'),
    ("Pourquoi l'année", 'B201'),
    ("Ce n'est pas la nature", 'B202'),
    ("C'est un choix des Romains", 'B203'),
    ("Il y a plus de deux mille ans", 'B204'),
    ("Et le mois de janvier", 'B205'),
    ("qu'ils représentaient", 'B206'),
    ("Ce jour-là, les Romains", 'B207'),
    ("D'ailleurs, le mot", 'B208'),
    ("Beaucoup plus tard", 'B209'),
    ("Et dans le calendrier de l'Église", 'B210'),
    ("En France", 'B211'),
    ("Je ne te dis pas", 'B212'),
    ("C'est une fête, avec", 'B213'),
    ("Le compte à rebours", 'B214'),
    ("chacun de ces gestes", 'B215'),
    ("Alors la question devient", 'B216'),
    # пауза 1
    ("Deux parties sur cinq", 'X01'),
    # часть 3
    ("Partie trois", 'K03'),
    ("Anas ibn Mâlik", 'C301'),
    ("les gens avaient deux jours", 'C302'),
    ("Il a demandé", 'C303'),
    ("Ils ont répondu", 'C304'),
    ("Alors le Prophète paix et salut sur lui a dit : « Allah", 'C305'),
    ("Regarde bien ce qu'il a fait", 'C306'),
    ("L'islam ne laisse jamais", 'C307'),
    ("Il la remplace", 'C308'),
    ("Deux Aïds par an", 'C309'),
    ("les habits neufs", 'C310'),
    ("les repas partagés", 'C311'),
    ("les enfants qui attendent", 'C312'),
    ("Des fêtes qu'Allah", 'C313'),
    ("Et ce n'est pas tout", 'C314'),
    ("Une fête chaque semaine", 'C315'),
    ("Nous ne sommes pas", 'C316'),
    # часть 4
    ("Partie quatre", 'K04'),
    ("Le Prophète paix et salut sur lui savait", 'D401'),
    ("Vous suivrez certainement", 'D402'),
    ("au point que s'ils entraient", 'D403'),
    ("Les compagnons ont demandé", 'D404'),
    ("Le trou d'un lézard", 'D405'),
    ("Et pourtant, on suivrait", 'D406'),
    ("C'est exactement ce qui se passe", 'D407'),
    ("sans jamais se demander", 'D408'),
    ("Et dans la sourate", 'D409'),
    ("Plusieurs savants", 'D410'),
    ("Ils n'y assistent pas", 'D411'),
    # пауза 2
    ("Quatre parties sur cinq", 'X02'),
    # часть 5
    ("Partie cinq", 'K05'),
    ("D'abord, une chose", 'E501'),
    ("Allah dit, traduction du sens : « Allah ne vous défend", 'E502'),
    ("Ton voisin, ton collègue", 'E503'),
    ("Simplement, cette fête", 'E504'),
    ("Pour toi, la nuit", 'E505'),
    ("Mais il y a une vérité", 'E506'),
    ("Et elle ne reviendra jamais", 'E507'),
    ("Al-Hasan al-Basrî disait", 'E508'),
    ("Chaque fois qu'un jour", 'E509'),
    ("Le monde fête une année", 'E510'),
    ("Mais en réalité", 'E511'),
    ("Le Prophète paix et salut sur lui a dit : « Il y a deux", 'E512'),
    ("Et sais-tu d'où part", 'E513'),
    ("mais à partir de son arrivée", 'E514'),
    ("Notre année ne commence pas", 'E514b'),
    ("Et en ce moment même", 'E515'),
    ("Et Ramadan arrive", 'E516'),
    ("Alors voici ce que je t'ai promis", 'E517'),
    ("Sur sa vie", 'E518'),
    ("Sur son savoir", 'E519'),
    ("Sur ses biens", 'E520'),
    ("Et sur son corps", 'E521'),
    ("Quatre questions. Pas sur", 'E522'),
    # три дела
    ("Alors cette année", 'F01'),
    ("Un : chaque soir", 'F02'),
    ("Omar, qu'Allah l'agrée, disait", 'F03'),
    ("Deux : prépare Ramadan", 'F04'),
    ("Trois : apprends", 'F05'),
    # призыв
    ("Si cette vidéo", 'T01'),
    ("Et écris", 'T02'),
    ("Abonne-toi", 'T03'),
    ("Qu'Allah bénisse", 'T04'),
]
P.append(('E514b', 'дорога хиджры: одинокая тропа в горах под звёздами перед рассветом',
          "A lone narrow path through dark desert mountains under fading stars just before dawn, a long journey ahead, the first light on the horizon."))
WARM_IDS.add('E514b')

# центр вертикального кадра для Shorts (доля ширины), если главное не в середине
VCX = {'COV': 0.7, 'H01': 0.5}


def prompt(pid):
    for x in P:
        if x[0] == pid:
            return x[2] + ' ' + (WARM_STYLE if pid in WARM_IDS else STYLE)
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
