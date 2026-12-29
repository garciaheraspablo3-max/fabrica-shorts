import subprocess as sp,numpy as np,json
D='/home/user/trabajo/fase3/out/'
def au(f):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',D+f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for b in('bloque1','bloque5'):
    x,v=au(b+'.wav'),au(b+'_voz.wav');o=[];L=[]
    for f in json.load(open(D+b+'.json'))['fr']:
        i,j=int(f[1]*16000),int(f[2]*16000);q=v[i:j];X=x[i-800 if i>800 else 0:j+800];c=np.correlate(X,q,'valid');l=int(np.argmax(c));L.append(round((l-min(i,800))/16,2))
        y=X[l:l+len(q)];g=(y@q)/(q@q);r=y-g*q;o.append((round(float(10*np.log10(g*g*(q@q)/(r@r+1e-9))),1),f[0],f[3][:26],round(float(g),2)))
    print(b,'desfase ms',min(L),max(L),'mediana dB',np.median([q[0] for q in o]),sorted(o)[:16])
