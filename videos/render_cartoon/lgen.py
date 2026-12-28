#!/usr/bin/env python3
"""Генерация картинок через Lumean AI gateway (GPT Image 2.6), документированные ручки §14.
usage: lgen.py OUTDIR ID PROMPT_FILE [--ref REF.png] [--aspect 16:9|1:1|9:16]
Пишет OUTDIR/ID.png и OUTDIR/ID.json (ответ без данных картинки)."""
import json, subprocess, sys, os, base64, time
out, pid, pf = sys.argv[1], sys.argv[2], sys.argv[3]
ref = sys.argv[sys.argv.index('--ref') + 1] if '--ref' in sys.argv else None
asp = sys.argv[sys.argv.index('--aspect') + 1] if '--aspect' in sys.argv else '16:9'
prompt = open(pf).read().strip()
B = 'https://api.lumean.app/v1/images/'
if ref:
    cmd = ['curl', '-sS', '-m', '300', B + 'edits', '-F', 'model=gpt-image-2.6', '--form-string', 'prompt=' + prompt,
           '-F', 'aspect_ratio=' + asp, '-F', 'image=@' + ref]
else:
    body = json.dumps({'model': 'gpt-image-2.6', 'prompt': prompt, 'aspect_ratio': asp})
    cmd = ['curl', '-sS', '-m', '300', B + 'generations', '-H', 'Content-Type: application/json', '--data-binary', body]
r = subprocess.run(cmd + ['-w', '\n%{http_code}'], capture_output=True, text=True)
txt, code = r.stdout.rsplit('\n', 1) if '\n' in r.stdout else (r.stdout, '000')
try:
    d = json.loads(txt)
except Exception:
    print(pid, 'HTTP', code, txt[:300]); sys.exit(1)
if code != '200':
    print(pid, 'HTTP', code, json.dumps(d)[:400]); sys.exit(1)
item = d['data'][0]
dst = os.path.join(out, pid + '.png')
meta = {k: v for k, v in d.items() if k != 'data'}
meta['url'] = item.get('url'); meta['revised_prompt'] = item.get('revised_prompt')
json.dump(meta, open(os.path.join(out, pid + '.json'), 'w'), ensure_ascii=False)  # ссылку сохраняем до скачивания
if item.get('url'):
    for k in range(5):  # сбой сети при скачивании не должен стоить новой картинки
        if subprocess.run(['curl', '-sS', '-m', '120', '-L', '-o', dst, item['url']]).returncode == 0:
            break
        time.sleep(3 * (k + 1))
    else:
        print(pid, 'download failed', item['url']); sys.exit(1)
elif item.get('b64_json'):
    open(dst, 'wb').write(base64.b64decode(item['b64_json']))
print(pid, 'ok', os.path.getsize(dst))
