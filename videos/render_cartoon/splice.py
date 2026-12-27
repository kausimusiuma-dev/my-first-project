#!/usr/bin/env python3
"""Заменяет куски готового ролика заново отрисованными кадрами (границы — по ключевым кадрам, без перекодирования).
usage: splice.py SPEC FRAMES_DIR WORDS VIDEO.mp4 OUT.mp4 A:B [A:B ...]   (A, B — номера ключевых кадров)"""
import subprocess, sys, os
spec, frames, words, video, out = sys.argv[1:6]
rng = sorted(tuple(int(x) for x in r.split(':')) for r in sys.argv[6:])
R = os.path.dirname(os.path.abspath(sys.argv[0]))
cart = '/home/user/my-first-project/videos/render_cartoon/cartoon.py'
fps = 30
n_all = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries',
                            'stream=nb_read_packets', '-of', 'csv=p=0', video], capture_output=True, text=True).stdout)
parts, pos = [], 0
for k, (a, b) in enumerate(rng):
    if a > pos:
        p = f'sp_orig{k}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y'] + (['-ss', '%.6f' % (pos / fps)] if pos else []) +
                       ['-i', video, '-frames:v', str(a - pos), '-c', 'copy', p], check=True); parts.append(p)
    p = f'sp_new{k}.mp4'
    subprocess.run(['python3', cart, spec, frames, words, p, '--frames', f'{a}:{b}'], check=True); parts.append(p)
    pos = b
if pos < n_all:
    p = 'sp_tail.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.6f' % (pos / fps), '-i', video, '-c', 'copy', p], check=True)
    parts.append(p)
with open('sp_list.txt', 'w') as f:
    f.writelines(f"file '{os.path.abspath(x)}'\n" for x in parts)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'sp_list.txt', '-c', 'copy', out], check=True)
n = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries',
                    'stream=nb_read_packets', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip()
print('frames', n, 'of', n_all)
for x in parts:
    os.remove(x)
