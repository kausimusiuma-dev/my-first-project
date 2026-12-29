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

# Порядок показа (проба 29.12: крючок и «весы»; дальше допишу после утверждения пробы)
PLACE = [
    ("Dans la vidéo précédente", 'file:R01'),          # картинка из серии 3: горы рассыпаются
    ("Aujourd'hui, je te montre", 'Q01'),
    ("Des actions qui prennent", 'Q02'),
    ("et qui pèsent des montagnes", 'clip:c1'),        # клип vidIQ из Q03: зёрнышко разгорается, чаша опускается
    ("Ce ne sont pas des astuces", 'Q04'),
    ("Sept actions. La septième", 'Q05'),
    ("Et à la fin, je te propose", 'Q06'),
    ("D'abord, une vérité", 'Q07'),
    ("Allah dit, traduction du sens", 'Q04'),
    ("Nulle âme ne sera lésée", 'Q03'),
    ("fût-ce du poids", 'Q08'),
    ("Et Nous suffisons largement", 'Q07'),
    ("Un grain de moutarde", 'Q08'),
    ("Alors imagine ce que pèse", 'clip:c1'),
    ("Et la bonne nouvelle", 'Q01'),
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
