#!/usr/bin/env python3
"""Сводит голос и звуки (без музыки) в два прохода loudnorm до −14 LUFS и кладёт под видео.
usage: mix.py VIDEO.mp4 VOICE.wav SFX.wav OUT.mp4 [--sfx-gain 0.45]"""
import json, re, subprocess, sys
v, voice, sfx, out = sys.argv[1:5]
g = sys.argv[sys.argv.index('--sfx-gain') + 1] if '--sfx-gain' in sys.argv else '0.45'
base = f"[2:a]volume={g}[s];[1:a][s]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11"
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', v, '-i', voice, '-i', sfx, '-filter_complex',
                    base + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True)
m = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr)[-1])
f = (base + f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
     f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000[a]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', v, '-i', voice, '-i', sfx, '-filter_complex', f,
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
print('I', re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1], 'LUFS')
