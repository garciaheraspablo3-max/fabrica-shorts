"""hacer.py bloqueN audio | parte i n | fotos t1 t2 ...   (prueba en baja calidad)"""
import sys, importlib
from base_ruleta import *
b, q = sys.argv[1], sys.argv[2]
v, C, S, MU = importlib.import_module(b).monta()
if q == 'audio':
    v.guarda(F3 / f'out/{b}_voz.wav'); v.guarda(F3 / f'out/{b}_solo.wav', v.solo)
    mezcla(b, v, S, MU)
    json.dump(dict(dur=v.dur, esc={k: [round(x['ini'], 2), round(x['fin'], 2)] for k, x in v.esc.items()}, pit=v.pit, fr=[(f['esc'], round(f['ini'], 2), round(f['fin'], 2), f['txt']) for f in v.fr]), open(F3 / f'out/{b}.json', 'w'), ensure_ascii=False)
    print('dur', round(v.dur, 2), {k: (round(x['ini'], 1), round(x['fin'], 1)) for k, x in v.esc.items()}, 'pitidos', v.pit)
elif q == 'revisa': print(b, round(v.dur, 2), {k: round(x['ini'], 1) for k, x in v.esc.items()}); revisa(C, v.dur)
elif q == 'parte': render(b, C, 0, v.dur, None, int(sys.argv[4]), int(sys.argv[3]))
elif q == 'final': render(b, C, 0, v.dur, None, int(sys.argv[4]), int(sys.argv[3]), (1920, 1080), 20.8, 'medium', 'final_')
