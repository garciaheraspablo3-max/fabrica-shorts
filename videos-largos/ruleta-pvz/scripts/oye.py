import sys,json,re,difflib,unicodedata,subprocess as sp,numpy as np
from faster_whisper import WhisperModel
b=sys.argv[1];D='/home/user/trabajo/fase3/out/'
m=WhisperModel('small',device='cpu',compute_type='int8',download_root='/home/user/trabajo/fase3/modelos',local_files_only=True,cpu_threads=2)
def au(f):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',D+f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
j=json.load(open(D+b+'.json'));x=au(b+'_solo.wav');y=au(b+'.wav')
n=lambda s:re.sub('[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).split()
A=[];B=[]
for e in sorted({f[0] for f in j['fr']}):
    F=[f for f in j['fr'] if f[0]==e];a,z=F[0][1]-.2,F[-1][2]+.3
    g=lambda q:' '.join(s.text for s in m.transcribe(q[max(0,int(a*16000)):int(z*16000)],language='es',beam_size=1,condition_on_previous_text=False)[0])
    t=g(x);u=g(y);w=n(' '.join(f[3] for f in F));r=[difflib.SequenceMatcher(None,w,n(k)).ratio() for k in (t,u)]
    print(e,'voz %.2f mezcla %.2f'%tuple(r),(t+' || MEZCLA: '+u) if min(r)<.85 or any(k in n(t+' '+u) for k in('puta','cono','puto')) else '',flush=True)
