# envolvente de cada palabrota en la voz original, para cortar en la silaba
import sys;sys.path.insert(0,'/home/user/fabrica-shorts/videos-largos/ruleta-pvz/scripts')
from base_ruleta import *
import json
for b in ('b1','b2','b3','b4','b5'):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',str(F3/f'voz/{b}.mp3'),'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    F=json.load(open(F3/f'voz/{b}_frases.json'))
    for p,q,e in TACOS[b]:
        w=[(w['w'],round(w['ini'],2),round(w['fin'],2)) for f in F for w in f['pal'] if w['fin']>p-.25 and w['ini']<q+.25]
        print(b,p,q,w)
        a=p-.1;L=[]
        while a<q+.12:
            y=x[int(a*48000):int((a+.02)*48000)];z=int((np.diff(np.sign(y))!=0).sum());L.append(f'{a:.2f}:{20*np.log10(np.sqrt((y**2).mean())+1e-5):.0f}/{z}');a+=.02
        print('   ',' '.join(L))
