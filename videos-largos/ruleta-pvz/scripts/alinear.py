import json,re,unicodedata,difflib,sys,subprocess as sp,numpy as np
import frases
def norm(w):
    w=unicodedata.normalize('NFD',w.lower());return re.sub('[^a-z0-9]','',''.join(c for c in w if unicodedata.category(c)!='Mn'))
for b,txt,esc0 in [q for q in (('b1',frases.B1,1),('b2',frases.B2,11),('b3',frases.B3,23),('b4',frases.B4,35),('b5',frases.B5,42)) if q[0] in sys.argv[1:]]:
    a=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f'voz/{b}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    e=np.array([np.sqrt((a[i:i+160]**2).mean()) for i in range(0,len(a)-160,80)])   # 5ms
    # huecos de silencio >=40ms
    q=e<0.045;gaps=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if (j-i)*.005>=.045:gaps.append((i*.005,j*.005))
            i=j
        else:i+=1
    W=[w for g in json.load(open(f'voz/{b}_seg.json')) for w in g['pal']]
    wn=[norm(w['w']) for w in W]
    F=[];P=[];sc=esc0
    for l in txt.split('\n'):
        if not l.strip(): sc+=1;continue
        ws=l.split();F.append(dict(esc=sc,txt=l,i=len(P)));P+=[dict(w=x) for x in ws];F[-1]['j']=len(P)
    pn=[norm(p['w']) for p in P]
    # cadena de letras: alinea a nivel de caracter (aguanta palabras partidas)
    A=''.join(pn);BB=''.join(wn);ta=[];
    for w,n in zip(W,wn):
        for k in range(len(n)): ta.append(w['ini']+(w['fin']-w['ini'])*k/len(n))
    sm=difflib.SequenceMatcher(None,A,BB,autojunk=False);mp=[None]*len(A)
    for x,y,n in sm.get_matching_blocks():
        for k in range(n):mp[x+k]=ta[y+k]
    xs=[i for i,v in enumerate(mp) if v is not None];mp=np.interp(range(len(A)),xs,[mp[i] for i in xs])
    c=0
    for p,n in zip(P,pn): p['ini']=float(mp[c]) if n else 0;c+=len(n)
    for k in range(len(P)): P[k]['fin']=P[k+1]['ini'] if k+1<len(P) else len(a)/16000
    # limites de frase: al hueco de silencio mas cercano
    prev=0
    for k,f in enumerate(F):
        t=P[f['i']]['ini']
        if k==0: f['ini']=gaps[0][1] if gaps[0][0]<.02 else 0;continue
        c=[g for g in gaps if g[0]>=F[k-1]['ini']+.1]
        g=min(c,key=lambda g:abs(g[1]-t)-1.2*min(.3,g[1]-g[0]))
        f['ini']=g[1];F[k-1]['fin']=g[0];f['dt']=round(g[1]-t,2);f['hueco']=round(g[1]-g[0],2)
    F[-1]['fin']=max([g[0] for g in gaps if g[0]>F[-1]['ini']+.35] or [len(a)/16000]) if gaps[-1][1]>len(a)/16000-.1 else len(a)/16000
    for f in F:
        ws=P[f.pop('i'):f.pop('j')];
        for w in ws: w['ini']=round(min(max(w['ini'],f['ini']),f['fin']),3);w['fin']=round(min(max(w['fin'],w['ini']+.05),f['fin']),3)
        ws[0]['ini']=round(f['ini'],3);ws[-1]['fin']=round(f['fin'],3)
        for u,v in zip(ws,ws[1:]):u['fin']=v['ini']
        f['pal']=ws;f['ini']=round(f['ini'],3);f['fin']=round(f['fin'],3)
        print(f['esc'],f"{f['ini']:7.2f}-{f['fin']:7.2f} {f['fin']-f['ini']:5.2f}s hueco {f.get('hueco')} dt {f.get('dt')}",f['txt'])
    json.dump(F,open(f'voz/{b}_frases.json','w'),ensure_ascii=False,indent=0)
