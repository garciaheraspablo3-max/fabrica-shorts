import sys,json,subprocess as sp,numpy as np,glob,os,cv2
sys.path.insert(0,'/home/user/trabajo/pc/scripts')
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import girasol_chroma as gc
os.chdir('/home/user/trabajo/fase3');os.makedirs('gir',exist_ok=True);os.makedirs('sfx',exist_ok=True);os.makedirs('mem',exist_ok=True);os.makedirs('car',exist_ok=True)
N=dict(zip(range(10),'saluda facepalm piensa_a encoge enfado pulgares susto risa brazos piensa_b'.split()))
def g(a):
    i,f=a;r,_,_=gc.recortar(f);ys,xs=np.where(r[...,3]>20);im=Image.fromarray(r).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));im.save(f'gir/{N[i]}.png');return N[i],im.size,round(gc.restos(r)[0],4)
C=json.load(open('../pc/catalogo.json'))
def s(x):
    a,b=x['rotulo_en_pantalla'];o=f"sfx/{x['id']}.wav"
    raw=sp.run(['ffmpeg','-v','error','-ss',str(max(0,a-.15)),'-t',str(b-a+.2),'-i','packs/8500.webm','-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    y=np.frombuffer(raw,np.float32).reshape(-1,2);e=np.abs(y).max(1);v=480;bl=e[:len(e)//v*v].reshape(-1,v).max(1);on=np.where(bl>.0056)[0]
    if not len(on):return x['id'],'vacio'
    y=y[max(0,on[0]-1)*v:(on[-1]+3)*v];sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-',o],input=y.tobytes());return x['id'],round(len(y)/48000,2),x['duracion']
D={x['id']:x for x in C['clips']}
def m(i):
    x=D[i];f=glob.glob('packs/'+x['fuente']+'.*')[0]
    if x['tipo']=='imagen':
        b=sp.run(['ffmpeg','-v','error','-ss',str(x['inicio_fuente']+x['duracion']/2),'-i',f,'-frames:v','1','-pix_fmt','rgb24','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
        im=cv2.imdecode(np.frombuffer(b,np.uint8),1);k=im.max(2)>24;c=np.where(k.mean(0)>.15)[0];r=np.where(k.mean(1)>.15)[0];cv2.imwrite(f'mem/{i}.png',im[r[0]+2:r[-1]-1,c[0]+3:c[-1]-2]);return i,(c[-1]-c[0],r[-1]-r[0])
    v=x.get('chroma_filtro') or 'format=yuva420p'
    sp.run(['ffmpeg','-y','-v','error','-ss',str(x['inicio_fuente']),'-t',str(x['duracion']),'-i',f,'-vf',v+',fps=30,format=rgba','-an','-c:v','png',f'mem/{i}.mov'])
    sp.run(['ffmpeg','-y','-v','error','-ss',str(x['inicio_fuente']),'-t',str(x['duracion']),'-i',f,'-vn','-ar','48000',f'mem/{i}.wav']);return i,'mov'
with ThreadPoolExecutor(4) as e:
    for r in e.map(g,enumerate(sorted(glob.glob('img/girasoles*')))):print(r)
    print(list(e.map(s,C['sonidos'])))
    print(list(e.map(m,'8503_311 8503_298 8503_163 8503_179 8503_224 8503_073 8494_020 8494_007 8494_024 8494_021 8495_095'.split())))
