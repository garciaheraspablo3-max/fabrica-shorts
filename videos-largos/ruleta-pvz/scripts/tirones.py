# fotogramas repetidos en el video ya montado (zona de juego sin subtitulos)
import sys,subprocess as sp,numpy as np
f=sys.argv[1];off=float(sys.argv[2]) if len(sys.argv)>2 else 0;W,H=320,180
p=sp.Popen(['ffmpeg','-v','error','-i',f,'-vf',f'scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdout=sp.PIPE);a=None;D=[]
while len(b:=p.stdout.read(W*H))==W*H:
    b=np.frombuffer(b,np.uint8).astype(np.int16)
    D.append(99 if a is None else np.abs(b-a).mean());a=b
D=np.array(D);r=D<.03;i=0;o=[]
while i<len(r):
    if r[i]:
        j=i
        while j<len(r) and r[j]:j+=1
        if j-i>=3:o.append((i,j))
        i=j
    else:i+=1
u=lambda k:f'{(off+k/30)//60:.0f}:{(off+k/30)%60:05.2f}'
print(f[-16:],'repetidos %.1f%%'%(100*r.mean()),[f'{u(i)} ({(j-i)/30:.2f}s)' for i,j in o])
# trompicones: por segundo, proporcion de repetidos
s=[(k,r[k*30:k*30+30].mean()) for k in range(len(r)//30)];print('   segundos con >25%:',[(u(k*30),round(float(q),2)) for k,q in s if q>.25])
