# nivel de efectos (+musica) donde no hay voz, frente al nivel medio de la voz (ventana 50 ms)
import json,subprocess as sp,numpy as np
D='/home/user/trabajo/fase3/out/'
au=lambda f:np.frombuffer(sp.run(['ffmpeg','-v','error','-i',D+f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
for n in '12345':
    b='bloque'+n;x=au(b+'.wav');s=au(b+'_solo.wav');m=au(b+'_a.wav');j=json.load(open(D+b+'.json'))
    vm=np.sqrt((s[:len(s)//480*480]**2).max(1).reshape(-1,480).mean(1));ref=np.sqrt((vm[vm>.02]**2).mean());o=[]
    db=lambda y:round(float(20*np.log10(np.sqrt((y**2).max(1).mean())/ref+1e-9)),1)
    for t in range(0,min(len(x),len(m))-2400,480):
        if np.abs(s[t:t+2400]).max()<.003 and not any(p[0]-.06<t/48000<p[1] for p in j['pit']): o.append((db(x[t:t+2400]),db(m[t:t+2400]),round(t/48000,2)))
    print(b,'max (dB, solo musica, s)',sorted(o)[::-1][:1],sorted(o)[::-1][40:41],'| pitidos',[(round(p[0],2),db(x[int((p[0]+.05)*48000):int((p[1]-.02)*48000)])) for p in j['pit']])
