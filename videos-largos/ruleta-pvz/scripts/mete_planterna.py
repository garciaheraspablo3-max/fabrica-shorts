"""Mete la frase nueva de la Planterna en la voz del bloque 4, entre 'que es gratis' y 'Ya esta' (a la misma sonoridad que el resto)."""
import json, subprocess as sp, numpy as np, sys
sys.path.insert(0, '/home/user/trabajo/pc/scripts'); import motor as M
V = '/home/user/trabajo/fase3/voz/'; SR = 48000; C = 19.12          # punto de corte: silencio entre las dos frases
lee = lambda f: np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', V + f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
x = lee('b4_sin_planterna.mp3'); p = lee('planterna.mp3'); r = lambda q: float(M.lufs(q))
sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '/tmp/claude-0/p.wav'], input=p.tobytes(), check=True)
g = 10 ** ((r(V + 'b4_sin_planterna.mp3') - r('/tmp/claude-0/p.wav')) / 20)
n = np.zeros(int(.12 * SR), np.float32); i = int(C * SR); ins = np.concatenate([n, p * g, n]); d = len(ins) / SR; o = C + .12
sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-f', 'wav', V + 'b4.mp3'], input=np.concatenate([x[:i], ins, x[i:]]).tobytes(), check=True)
W = [('Y', 0, .1), ('ya', .1, .24), ('que', .24, .34), ('estoy,', .34, .56), ('me', .66, .78), ('pillo', .78, 1.06), ('también', 1.06, 1.3), ('la', 1.3, 1.5), ('Planterna,', 1.5, 2.12)], [('que', 2.24, 2.36), ('con', 2.36, 2.58), ('esta', 2.58, 2.76), ('niebla', 2.76, 3.16), ('no', 3.16, 3.32), ('veo', 3.32, 3.46), ('un', 3.46, 3.68), ('carajo', 3.68, 4.09)]
F = json.load(open(V + 'b4_sin_planterna_frases.json')); k = next(j for j, f in enumerate(F) if f['txt'].startswith('Ya está'))
for f in F[k:]:
    for q in [f] + f['pal']: q['ini'] += d; q['fin'] += d
F[k:k] = [dict(esc=36, txt=' '.join(w for w, _, _ in P), ini=o + P[0][1], fin=o + P[-1][2], pal=[dict(w=w, ini=o + a, fin=o + b) for w, a, b in P]) for P in W]
json.dump(F, open(V + 'b4_frases.json', 'w'), ensure_ascii=False); print('desplazamiento', round(d, 4), 'ganancia', round(20 * np.log10(g), 1))
