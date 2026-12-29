"""hoja.py video salida t0 t1 paso cols ancho"""
import sys,subprocess as sp,numpy as np,cv2
f,o=sys.argv[1:3];a,b,p=map(float,sys.argv[3:6]);c,w=int(sys.argv[6]),int(sys.argv[7]);h=w*9//16
n=int((b-a)/p);r=sp.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a+.1),'-i',f,'-vf',f'fps={1/p}:round=down:start_time=0,scale={w}:{h}','-pix_fmt','bgr24','-f','rawvideo','-'],capture_output=True).stdout
q=np.frombuffer(r,np.uint8);n=min(n,len(q)//(w*h*3));R=[]
for i in range(n):
    k=q[i*w*h*3:(i+1)*w*h*3].reshape(h,w,3).copy();s=f'{a+(i)*p:.1f}';cv2.putText(k,s,(4,16),0,.5,(0,0,0),4);cv2.putText(k,s,(4,16),0,.5,(0,255,255),1);R.append(k)
while len(R)%c:R.append(R[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]))
