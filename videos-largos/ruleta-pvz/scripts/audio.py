# nivel de efectos/mezcla frente a la voz, LUFS por bloque, pitidos y silencio de la jugada final
import subprocess as sp,numpy as np,json
D='/home/user/trabajo/fase3/out/'
def au(f):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',D+f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
def rms(x,w):
    c=np.concatenate([[0],np.cumsum((x**2).max(1).astype(float))]);i=np.arange(0,len(x)-w,480);return i/48000,np.sqrt((c[i+w]-c[i])/w)
for n in '12345':
    b='bloque'+n;x=au(b+'.wav');s=au(b+'_solo.wav')
    _,r=rms(s,480);ref=np.sqrt((r[r>.02]**2).mean());o=[]
    for w in(.05,.4):
        t,k=rms(x,int(w*48000));d=20*np.log10(np.maximum(k,1e-6)/ref);i=np.argmax(d);o.append(f'{w}s max {d[i]:+.1f} dB en {t[i]:.1f}s')
    tv,kv=rms(s,int(.05*48000));dv=20*np.log10(kv.max()/ref)
    L=[l for l in sp.run(['ffmpeg','-i',D+b+'.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.splitlines() if 'I:' in l or 'Peak:' in l][-2:]
    j=json.load(open(D+b+'.json'))
    print(b,round(len(x)/48000,2),o,'| voz sola .05 max %+.1f'%dv,' '.join(l.strip() for l in L),'| voz bajo pitido',[f'{p[0]:.2f}: {abs(s[int((p[0]+.004)*48000):int((p[0]+.25)*48000)]).max():.4f}' for p in j['pit']])
    if n=='5':
        e=[f for f in j['fr'] if f[0]==56][0][1];q=np.abs(x).max(1);z=j['esc']['56'][0];y=q[int((z+.3)*48000):int((e-.2)*48000)];print('silencio jugada',round(z+.3,2),round(e-.2,2),'pico',float(y.max()))
