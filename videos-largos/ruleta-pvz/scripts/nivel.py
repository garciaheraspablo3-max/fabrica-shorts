# niveles por bloque: musica respecto a voz hablando / en huecos, tramos sin musica, golpes de efectos y saltos
import sys,json,numpy as np;sys.path.insert(0,'/home/user/fabrica-shorts/videos-largos/ruleta-pvz/scripts')
from base_ruleta import _lee,F3
off=0
for b in sys.argv[1:] or ['bloque1','bloque2','bloque3','bloque4','bloque5']:
    J=json.load(open(F3/f'out/{b}.json'));mu,ef,mx=[_lee(F3/f'out/{b}{s}.wav') for s in ('_mu','_ef','')]
    so=_lee(F3/f'out/{b}_solo.wav');K=4800;n=min(map(len,(mu,ef,mx,so)))//K
    R=lambda x:np.sqrt((x[:n*K].reshape(n,K,2)**2).mean((1,2)));mu,ef,mx,so=map(R,(mu,ef,mx,so));d=lambda x:20*np.log10(x+1e-7)
    act=np.zeros(n,bool)
    for e,a,z,t in J['fr']:act[int(a*10):int(z*10)+1]=1
    ref=np.sqrt((so[act&(so>.01)]**2).mean());neg=np.zeros(n,bool)
    L=d(mu/ref);E=d(ef/ref);M=d(mx/ref)
    print(b,'voz %.1f dB'%d(ref),'musica hablando p10/50/90',np.percentile(L[act],[10,50,90]).round(1),'huecos',np.percentile(L[~act],[10,50,90]).round(1),'efecto max +%.1f'%E.max(),'mezcla en huecos max +%.1f'%M[~act].max(),'pico',round(float(np.abs(_lee(F3/f'out/{b}.wav')).max()),2))
    def tr(q,m):
        o=[];i=0
        while i<n:
            if q[i]:
                j=i
                while j<n and q[j]:j+=1
                if j-i>=m:o.append(f'{(off+i/10)//60:.0f}:{(off+i/10)%60:04.1f}-{(off+j/10)//60:.0f}:{(off+j/10)%60:04.1f}')
                i=j
            else:i+=1
        return o
    print('   musica < -26:',tr(L<-26,4),'| sin efecto >3,5 s:',tr(E<-30,35),'| silencio:',tr(M<-45,2));off+=J['dur']
