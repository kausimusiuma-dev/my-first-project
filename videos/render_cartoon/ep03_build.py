#!/usr/bin/env python3
"""Серия 3: спека для cartoon.py из плана картинок (картинка под каждую смысловую фразу).

usage:
  ep03_build.py hook OUT_SPEC.json OUT_CUES.json
      только крючок 0–40,6 с (время голоса = время ролика).
  ep03_build.py long OUTDIR HOOK.mp3 LONG.mp3
      весь лонг ≈ 10 мин: spec.json, cues.json, words_video.json, voice.wav, dua_card.png в OUTDIR.
      В озвучку вставляются тишина 1 с после каждого штампа, перебивка 3 с после каждой ошибки
      (ряд из шести плиток, плитка ошибки краснеет), затемнение 1 с после паузы под рекламу
      и заставка 20 с в конце — как в таймкодах ep03-erreurs-effacent.md.

Картинки берутся из FRAMES_DIR как <id>.jpg (повтор — по id исходной картинки).
Стык двух картинок — посередине паузы между фразами; камера у соседних картинок
движется в разные стороны, чтобы ролик не казался слайд-шоу.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# движение камеры по кругу: приближение, отдаление, сдвиги
MOVES = [
    dict(zoom=[1.0, 1.1], focus=[0.5, 0.5]),
    dict(zoom=[1.12, 1.02], focus=[0.5, 0.45]),
    dict(zoom=[1.08, 1.08], focus=[[0.42, 0.5], [0.58, 0.5]]),
    dict(zoom=[1.0, 1.12], focus=[[0.5, 0.55], [0.5, 0.45]]),
    dict(zoom=[1.08, 1.08], focus=[[0.58, 0.5], [0.42, 0.5]]),
]
SPECIAL = {  # картинки, где важна точка: на неё и наезжаем
    'P07': dict(zoom=[1.0, 1.18], focus=[[0.5, 0.5], [0.8, 0.5]]),
    'P08': dict(zoom=[1.0, 1.12], focus=[[0.5, 0.5], [0.7, 0.5]]),
}


def src_id(p, plan_by_id):
    r = p['reuse']
    while r and r in plan_by_id and plan_by_id[r]['reuse']:
        r = plan_by_id[r]['reuse']
    if r == 'scene-02':
        return 'P01'
    if r == 'scene-04':
        return 'P02'
    return r or p['id']


def shots_for(plan, t_end):
    by = {p['id']: p for p in plan}
    seq = [p for p in plan if p['start'] is not None and p['start'] < t_end]
    shots = []
    for i, p in enumerate(seq):
        a = 0.0 if i == 0 else round((seq[i - 1]['end'] + p['start']) / 2, 3)
        b = t_end if i + 1 == len(seq) else round((p['end'] + seq[i + 1]['start']) / 2, 3)
        mv = SPECIAL.get(p['id'], MOVES[i % len(MOVES)])
        shots.append(dict(img=src_id(p, by) + '.jpg', cut=[a, b], id=p['id'], **mv))
    return shots


def hook(out_spec, out_cues):
    plan = json.load(open(os.path.join(HERE, 'ep03_pictures_plan.json')))
    old = json.load(open(os.path.join(HERE, 'ep03_crochet.json')))
    T = old['total']
    shots = shots_for(plan, T)
    spec = dict(W=1920, H=1080, fps=30, total=T, xfade=0.6, fade_in=0.25, fade_out=0.45,
                shots=shots, pills=old['pills'], stamp=old['stamp'],
                captions=dict(size=52, baseline=1012, mode='meaning', max_words=7, voice_window=[0, T]))
    json.dump(spec, open(out_spec, 'w'), ensure_ascii=False, indent=1)
    oc = json.load(open(os.path.join(HERE, 'ep03_crochet_cues.json')))['cues']
    # звуки клипов (карточки, плитки по одной) убираем; на стыках картинок — мягкий свист
    keep = [c for c in oc if c['type'] in ('pop', 'chime', 'stamp', 'thud', 'off', 'unlock')]
    keep += [dict(t=round(s['cut'][0] - 0.25, 2), type='whoosh', g=0.3) for s in shots[1:]]
    json.dump(dict(cues=sorted(keep, key=lambda c: c['t'])), open(out_cues, 'w'), indent=1)
    for s in shots:
        print(s['id'], s['img'], s['cut'])


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'hook':
        hook(sys.argv[2], sys.argv[3])


# ---------------- весь лонг ----------------
import re
import subprocess
import unicodedata

LONG_OFF = 41.6          # начало озвучки лонга в общем времени (крючок 40,6 с + 1 с)
HOLD, TRANS, BLACK, END_CARD = 1.0, 3.0, 1.0, 20.0

# штампы источников: строка из сценария → три строки штампа
STAMPS = {
    'Sahih Muslim · n°2985': ('HADITH AUTHENTIQUE', 'Sahih Muslim n°2985', 'hadith qudsi'),
    'Sahih Muslim · n°1905': ('HADITH AUTHENTIQUE', 'Sahih Muslim n°1905', ''),
    'Coran · Al-Baqara · 2:264': ('CORAN', 'Al-Baqara · 2:264', 'traduction du sens'),
    'Sahih Muslim · n°106': ('HADITH AUTHENTIQUE', 'Sahih Muslim n°106', ''),
    'Sahih Muslim · n°2581': ('HADITH AUTHENTIQUE', 'Sahih Muslim n°2581', ''),
    'Sahih Muslim · n°2589': ('HADITH AUTHENTIQUE', 'Sahih Muslim n°2589', ''),
    'Sahih Al-Boukhari · n°553': ('HADITH AUTHENTIQUE', 'Al-Boukhari n°553', ''),
    'Al-Boukhari n°552 · Muslim n°626': ('HADITH AUTHENTIQUE', 'Al-Boukhari n°552', 'et Muslim n°626'),
    'Sahih Muslim · n°2621': ('HADITH AUTHENTIQUE', 'Sahih Muslim n°2621', ''),
    'Abou Dawoud · n°4901 · authentifié par al-Albânî': ('HADITH AUTHENTIQUE', 'Abou Dawoud n°4901', 'authentifié par al-Albânî'),
    'Sunan Ibn Mâja · n°4245': ('HADITH AUTHENTIQUE', 'Ibn Mâja n°4245', ''),
    'sahih · al-Albânî': ('HADITH AUTHENTIQUE', 'Ibn Mâja n°4245', 'authentifié par al-Albânî'),
    "Coran · Al-'Alaq · 96:14": ('CORAN', "Al-'Alaq · 96:14", 'traduction du sens'),
    'At-Tirmidhi · n°1987 · hasan': ('HADITH HASAN', 'At-Tirmidhi n°1987', ''),
    'Coran · Houd · 11:114': ('CORAN', 'Houd · 11:114', 'traduction du sens'),
    'Coran · Az-Zumar · 39:53': ('CORAN', 'Az-Zumar · 39:53', 'traduction du sens'),
    'Al-Adab al-Mufrad · n°716 · sahih': ('HADITH AUTHENTIQUE', 'Al-Adab al-Mufrad n°716', 'al-Boukhari'),
}
STAMP_WORDS = ('rapport', 'sourate', 'muslim', 'boukhari', 'tirmidhi', 'dawoud', 'maja', 'albani')
GOLD = ('ERREUR', 'LE REMÈDE', '3 / 6', 'NON.')
RED = ('« TU AS MENTI »', 'ALLAH NE LUI PARLERA PAS', '« IL NE SERA PAS PARDONNÉ »', 'POUSSIÈRE DISPERSÉE')
NUM = {'1': 'un', '2': 'deux', '3': 'trois', '4': 'quatre', '5': 'cinq', '6': 'six'}
STOP = {'pour', 'dans', 'avec', 'tout', 'plus', 'sans', 'sont', 'cette', 'elle', 'etre', 'leur', 'leurs', 'mais',
        'comme', 'apres', 'tous', 'toute', 'meme', 'vrai'}
DUA_AR = 'اللَّهُمَّ إِنِّي أَعُوذُ بِكَ أَنْ أُشْرِكَ بِكَ وَأَنَا أَعْلَمُ، وَأَسْتَغْفِرُكَ لِمَا لَا أَعْلَمُ'
DUA_TR = "Allâhumma innî a'ûdhu bika an ushrika bika wa anâ a'lam, wa astaghfiruka limâ lâ a'lam"


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if c.isalnum())


def align_beats(script, words):
    """Каждому биту сценария — его слова в озвучке (по буквам, без пробелов и знаков)."""
    wn = [norm(w[0]) for w in words]
    i = next(k for k, w in enumerate(words) if w[1] >= LONG_OFF - 0.5)
    out = []
    for p in script['parts']:
        if p['id'] == 'hook':
            continue
        for bi, b in enumerate(p['beats']):
            need = len(norm(b['fr'].replace('ﷺ', 'paix et salut sur lui')))
            j, acc = i, 0
            while j < len(words) and acc < need:
                acc += len(wn[j]); j += 1
            while j < len(words) and not wn[j]:  # знаки препинания после последнего слова — тоже этого бита
                j += 1
            if acc != need:
                print('  ! бит', p['id'], bi + 1, 'буквы', acc, 'из', need)
            out.append(dict(part=p['id'], i=bi, beat=b, w0=i, w1=j))
            i = j
    assert i == len(words), (i, len(words))
    return out


def sentence_end(words, k, k1):
    for q in range(k, k1):
        if words[q][0].rstrip('»').rstrip()[-1:] in '.?!…':
            return q
    return k1 - 1


def make_dua_card(path):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    W, H = 1500, 360
    img = Image.new('RGBA', (W + 80, H + 80), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((40, 52, 40 + W, 52 + H), radius=40, fill=(0, 0, 0, 150))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, 40, 40 + W, 40 + H), radius=40, fill=(12, 16, 34, 222), outline=(232, 186, 82, 255), width=4)
    d.rounded_rectangle((56, 56, 24 + W, 24 + H), radius=30, outline=(232, 186, 82, 110), width=2)
    fa = ImageFont.truetype('/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf', 62,
                            layout_engine=ImageFont.Layout.RAQM)
    l1, l2 = DUA_AR.split('، ')
    d.text((40 + W / 2, 150), l1 + '،', font=fa, fill=(255, 214, 110), anchor='mm', direction='rtl')
    d.text((40 + W / 2, 250), l2, font=fa, fill=(255, 214, 110), anchor='mm', direction='rtl')
    ft = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf', 30)
    d.text((40 + W / 2, 340), DUA_TR, font=ft, fill=(236, 236, 240), anchor='mm')
    img.save(path)


def decode(path):
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def long(outdir, hook_mp3, long_mp3):
    import numpy as np
    sys.path.insert(0, HERE)
    import cartoon
    cartoon.G['fonts'] = {}
    os.makedirs(outdir, exist_ok=True)
    plan = json.load(open(os.path.join(HERE, 'ep03_pictures_plan.json')))
    script = json.load(open(os.path.join(HERE, 'ep03_long_script.json')))
    words = [[w['w'], w['s'], w['e']] if isinstance(w, dict) else w
             for w in json.load(open(os.path.join(HERE, 'ep03_words.json')))]
    for k in range(1, len(words)):  # отдельный знак («?», «:», «»») ставим вплотную к предыдущему слову
        if not norm(words[k][0]):
            words[k][1] = words[k][2] = words[k - 1][2]
    beats = align_beats(script, words)

    # 1) вставки тишины во время голоса
    ins = []   # (время голоса, длительность, вид, данные)
    stamp_marks = []
    for bt in beats:
        b, w0, w1 = bt['beat'], bt['w0'], bt['w1']
        if b.get('stamp'):
            k = next((q for q in range(w0, w1) if any(norm(words[q][0]).startswith(x) for x in STAMP_WORDS)), None)
            appear = words[k][1] - 0.1 if k is not None else words[w0][1] + 0.3
            q = sentence_end(words, k if k is not None else w0, w1)
            nxt = words[q + 1][1] if q + 1 < len(words) else words[q][2] + 1
            t = min(words[q][2] + 0.12, (words[q][2] + nxt) / 2)
            ins.append((t, HOLD, 'hold', None)); stamp_marks.append((appear, t, b['stamp'][0], bt['part']))
    parts = [p['id'] for p in script['parts'] if p['id'] != 'hook']
    for pid in parts:
        last = [bt for bt in beats if bt['part'] == pid][-1]
        q = last['w1'] - 1
        nxt = words[q + 1][1] if q + 1 < len(words) else words[q][2] + 1
        t = min(words[q][2] + 0.15, (words[q][2] + nxt) / 2) + 0.001
        if pid.startswith('e'):
            ins.append((t, TRANS, 'trans', int(pid[1])))
        if pid == 'pause':
            ins.append((t, BLACK, 'black', None))
    ins.sort(key=lambda x: x[0])

    def V(t):  # время голоса → время ролика
        return t + sum(d for a, d, _, _ in ins if a <= t)

    def V0(a):  # начало вставки в ролике
        return a + sum(d for x, d, _, _ in ins if x < a)

    voice_end = words[-1][2]
    end_start = V(voice_end) + 0.6
    total = round(end_start + END_CARD, 2)

    # 2) картинки
    by = {p['id']: p for p in plan}
    seq = [p for p in plan if p['start'] is not None]
    shots = []
    for i, p in enumerate(seq):
        a = 0.0 if i == 0 else (seq[i - 1]['end'] + p['start']) / 2
        b = voice_end + 0.6 if i + 1 == len(seq) else (p['end'] + seq[i + 1]['start']) / 2
        mv = SPECIAL.get(p['id'], MOVES[i % len(MOVES)])
        shots.append(dict(img=src_id(p, by) + '.jpg', cut=[round(V(a), 3), round(V(b), 3)], id=p['id'], **mv))
    shots[-1]['cut'][1] = round(end_start, 3)
    endp = next(p for p in plan if p['start'] is None)
    shots.append(dict(img=src_id(endp, by) + '.jpg', cut=[round(end_start, 3), total], id=endp['id'],
                      zoom=[1.0, 1.06], focus=[0.5, 0.5]))
    overlays, cues = [], []
    for a, d, kind, k in ins:
        ts = V0(a)
        if kind == 'trans':
            j = next(j for j, s in enumerate(shots) if s['cut'][0] < ts < s['cut'][1])
            s = shots[j]; tail = s['cut'][1]
            s['cut'][1] = round(ts, 3)
            shots.insert(j + 1, dict(img='P02.jpg', cut=[round(ts, 3), tail], id='trans%d' % k,
                                     zoom=[1.04, 1.14], focus=[0.5, 0.5]))
            overlays.append(dict(type='tiles', t=[round(ts + 0.15, 2), round(ts + d + 0.25, 2)],
                                 red=list(range(1, k)), turn=k, at=round(ts + 1.2, 2), y=500))
            cues += [dict(t=round(ts, 2), type='whoosh', g=0.45), dict(t=round(ts + 0.2, 2), type='pop', g=0.35),
                     dict(t=round(ts + 1.2, 2), type='thud', g=0.6), dict(t=round(ts + 1.25, 2), type='off', g=0.35)]
        if kind == 'black':
            overlays.append(dict(type='black', t=[round(ts - 0.2, 2), round(ts + d + 0.2, 2)], fade=0.35))
            cues.append(dict(t=round(ts - 0.1, 2), type='off', g=0.45))

    # 3) плашки сверху
    old = json.load(open(os.path.join(HERE, 'ep03_crochet.json')))
    pills = list(old['pills'])
    for n, bt in enumerate(beats):
        b, w0, w1 = bt['beat'], bt['w0'], bt['w1']
        if not b.get('pills'):
            continue
        bs, be = V(words[w0][1]), V(words[w1 - 1][2])
        nb = V(words[w1][1]) if w1 < len(words) else total
        times, k0 = [], w0
        for pi, (txt, _) in enumerate(b['pills']):
            m = re.match(r'(\d) ·', txt)
            toks = [NUM[m.group(1)]] if m else [x for x in (norm(y) for y in re.split(r"[\s'’·/]+", txt))
                                                 if len(x) >= 4 and x not in STOP]
            hit = None
            for q in range(k0, w1):
                wq = norm(words[q][0])
                if any(wq == x or (len(x) >= 5 and wq.startswith(x[:len(x) - 2])) for x in toks):
                    hit = q; break
            if hit is not None:
                times.append(V(words[hit][1]) - 0.1); k0 = hit + 1
            else:
                times.append(None)
        nP = len(times)
        for pi in range(nP):  # без совпадения — равномерно по биту
            if times[pi] is None:
                times[pi] = bs + (be - bs) * pi / max(nP, 1) * 0.8
        for pi in range(1, nP):
            times[pi] = max(times[pi], times[pi - 1] + 0.35)
        end = min(be + 0.3, nb - 0.05, max(times[-1] + 6.0, times[0] + 4.0))
        end = max(end, times[-1] + 1.6)
        x, y = 80, 56
        for (txt, _), t0 in zip(b['pills'], times):
            st = 'g' if txt.startswith(GOLD) else 'r' if txt in RED else 'w'
            size = 60 if st == 'g' else 54
            img, pad = cartoon.make_pill(txt, st, size)
            w = img.size[0] - 2 * pad
            if x + w > 1840 and x > 80:
                x, y = 80, y + 104
            pills.append(dict(t=[round(t0, 2), round(end, 2)], text=txt, x=x, anchor='L', y=y, size=size, style=st))
            cues.append(dict(t=round(t0, 2), type='pop', g=0.28))
            x += w + 22

    # 4) штампы, карточка дуа
    stamps = []
    for k, (appear, hold_t, key, part) in enumerate(stamp_marks):
        l1, l2, l3 = STAMPS[key]
        a = V(appear); end = max(V0(hold_t) + HOLD + 1.3, a + 4.5)
        right = part not in ('doua',)
        stamps.append(dict(t=[round(a, 2), round(end, 2)], center=[1450, 360] if right else [1450, 360],
                           angle=-6 if k % 2 else 6, line1=l1, line2=l2, line3=l3))
        cues.append(dict(t=round(a + 0.05, 2), type='stamp', g=0.6))
    card = os.path.join(os.path.abspath(outdir), 'dua_card.png')
    make_dua_card(card)
    dua = next(bt for bt in beats if bt['part'] == 'doua')
    k = next(q for q in range(dua['w0'], dua['w1']) if norm(words[q][0]).startswith('apprends'))
    c0, c1 = V(words[k][1]) - 0.2, V(words[dua['w1'] - 1][2]) + 0.8
    overlays.append(dict(type='card', img=card, t=[round(c0, 2), round(c1, 2)], center=[960, 470]))
    cues.append(dict(t=round(c0, 2), type='chime', g=0.35))
    for st in stamps:  # штамп дуа уходит до карточки
        if st['t'][0] < c0 < st['t'][1]:
            st['t'][1] = round(c0 - 0.05, 2)

    # заставка
    pills.append(dict(t=[round(end_start + 0.5, 2), round(total - 0.4, 2)], text='LAISSE UNE TRACE', x=960, anchor='C',
                      y=70, size=84, style='g'))
    pills.append(dict(t=[round(end_start + 1.2, 2), round(total - 0.4, 2)], text="S'ABONNER", x=960, anchor='C',
                      y=196, size=58, style='r'))
    cues += [dict(t=round(end_start + 0.5, 2), type='chime', g=0.4), dict(t=round(end_start + 1.2, 2), type='pop', g=0.35)]

    # звуки крючка и стыков картинок
    oc = json.load(open(os.path.join(HERE, 'ep03_crochet_cues.json')))['cues']
    cues += [c for c in oc if c['type'] in ('pop', 'chime', 'stamp', 'thud', 'off', 'unlock')]
    cues += [dict(t=round(s['cut'][0] - 0.25, 2), type='whoosh', g=0.22)
             for s in shots[1:] if not s['id'].startswith('trans')]

    spec = dict(W=1920, H=1080, fps=30, total=total, xfade=0.6, fade_in=0.25, fade_out=0.8,
                shots=[{k: v for k, v in s.items()} for s in shots], pills=pills, stamp=old['stamp'], stamps=stamps,
                overlays=overlays, captions=dict(size=52, baseline=1012, mode='meaning', max_words=7))
    json.dump(spec, open(os.path.join(outdir, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(dict(cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(outdir, 'cues.json'), 'w'), indent=1)
    json.dump([[w, round(V(a), 3), round(V(b), 3)] for w, a, b in words],
              open(os.path.join(outdir, 'words_video.json'), 'w'), ensure_ascii=False)

    # 5) голос с паузами
    SR = 48000
    hook, lng = decode(hook_mp3), decode(long_mp3)
    buf = np.zeros(int(total * SR) + SR, dtype=np.float32)
    buf[:len(hook)] = hook[:int(LONG_OFF * SR)]
    # по кускам: [LONG_OFF, ins1), [ins1, ins2) … каждый кусок ставим со сдвигом
    cuts = [LONG_OFF] + [a for a, _, _, _ in ins] + [LONG_OFF + len(lng) / SR]
    for x0, x1 in zip(cuts[:-1], cuts[1:]):
        seg = lng[int((x0 - LONG_OFF) * SR):int((x1 - LONG_OFF) * SR)]
        o = int(V(x0 + 1e-4) * SR) if x0 > LONG_OFF else int(LONG_OFF * SR)
        n = min(len(seg), len(buf) - o)
        buf[o:o + n] += seg[:n]
    buf = buf[:int(total * SR)]
    import wave
    with wave.open(os.path.join(outdir, 'voice.wav'), 'wb') as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((np.clip(buf, -1, 1) * 32767).astype('<i2').tobytes())
    print('total %.2f s = %d:%05.2f' % (total, total // 60, total % 60))
    for a, d, kind, k in ins:
        print('  вставка %-5s %4.1f с в %7.2f (ролик %7.2f)' % (kind, d, a, V0(a)))
    pz = [x for x in ins if x[2] == 'black'][0]
    print('пауза под рекламу %d:%05.2f' % (V0(pz[0]) // 60, V0(pz[0]) % 60))
    print('shots', len(shots), 'pills', len(pills), 'stamps', len(stamps), 'overlays', len(overlays))


if __name__ == '__main__' and sys.argv[1] == 'long':
    long(*sys.argv[2:5])
