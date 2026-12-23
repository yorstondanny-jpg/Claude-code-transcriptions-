"""Official wording (Oyez turns, checked against the Alderson PDF), times from faster-whisper medium.en windows, aligned word by word."""
import json,re,glob,difflib,sys
P='/home/user/claude-code-transcriptions-/projects/ladue-window-sign/'
src=open('../../../research/batch/2026-12-23b/tapes/ownland-window-sign.oyez.txt').read()
turns=[]
for l in src.splitlines():
    m=re.match(r'\[(\d+):(\d+\.\d)\] (.*?): (.*)$',l)
    if m: turns.append([int(m[1])*60+float(m[2]),m[3],m[4]])
def nm(s):
    if s.startswith('J '):
        p=s.split(); return 'JUSTICE '+p[-1].upper()
    return {'Jordan B. Cherrick':'MR. CHERRICK','Gerald P. Greiman':'MR. GREIMAN','Paul Bender':'MR. BENDER'}.get(s,s.upper())
norm=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
CROPS={'1405.0':(1405,1412.7),'1428.8':(1428.9,1438.3),'1449.0':(1449.0,1462),'675.0':(677.1,692),'970.0':(970,981),'981.0':(981,988.6),'1016.0':(1017.5,1029),'873.0':(881.1,884.5),'1345.0':(1345.4,1352),'2586.0':(2586.2,2599)}
OUT=[];rep=[]
for f in sorted(glob.glob('asr/*.medium.en.json'),key=lambda f:int(re.search(r'(\d+)\.',f)[1])):
    A=json.load(open(f)); a,b=A[0]['s'],A[-1]['e']
    for c,(lo,hi) in CROPS.items():
        if a<=lo and hi<=b+3:
            N=[{'w':w,'s':q,'e':e} for w,q,e in json.load(open(f'asr/crop{c}.json')) if lo<=q<hi and e>q-0.001]
            A=[x for x in A if not lo<=(x['s']+x['e'])/2<hi]+N; A.sort(key=lambda x:x['s'])
    O=[]
    for i,(t,s,x) in enumerate(turns):
        t2=turns[i+1][0] if i+1<len(turns) else t+5
        if t2<a-1 or t>b+1: continue
        x=re.sub(r'\[Laughter\]','(Laughter.)',x); x=re.sub(r'^--|--$','',x.strip()).strip(); x=x.replace('...',' ... ')
        for w in x.split():
            if w=='...':
                if O: O[-1]['w']+='...'
                continue
            O.append({'w':w,'speaker':nm(s),'t':t})
    sm=difflib.SequenceMatcher(None,[norm(o['w']) for o in O],[norm(x['w']) for x in A],autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal':
            for k in range(i2-i1): O[i1+k].update(s=A[j1+k]['s'],e=A[j1+k]['e'],ok=1)
        elif op=='replace':
            s,e=A[j1]['s'],A[j2-1]['e'];n=i2-i1
            L=[max(1,len(norm(O[k]['w']))) for k in range(i1,i2)];T=sum(L);c=0
            for q,k in enumerate(range(i1,i2)): O[k].update(s=s+(e-s)*c/T,e=s+(e-s)*(c+L[q])/T); c+=L[q]
            rep.append((round(s,2),' '.join(o['w'] for o in O[i1:i2]),'<asr>',' '.join(x['w'] for x in A[j1:j2])))
        elif op=='delete': rep.append((None,' '.join(o['w'] for o in O[i1:i2]),'<asr missing>',O[i1]['t']))
        else: rep.append((A[j1]['s'],'<extra in asr>',' '.join(x['w'] for x in A[j1:j2])))
    k0=min(i for i,o in enumerate(O) if o.get('ok')); k1=max(i for i,o in enumerate(O) if o.get('ok')); O=O[k0:k1+1]
    for i,o in enumerate(O):
        if 's' not in o:
            p=O[i-1]['e'] if i else a; o['s']=p;o['e']=p
    OUT+=[o for o in O if not OUT or o['s']>=OUT[-1]['s']-0.01]
OUT.sort(key=lambda x:x['s'])
FIX={}
try: exec(open('fixes.py').read())
except FileNotFoundError: pass
OUT.sort(key=lambda x:x['s'])
for x in OUT: x['s']=round(x['s'],3);x['e']=round(max(x['e'],x['s']),3);x.pop('t',0);x.pop('ok',0)
for p,q in zip(OUT,OUT[1:]):
    if p['e']>q['s']: p['e']=max(p['s'],q['s'])
json.dump(OUT,open(P+'audio/words.json','w'),indent=1)
L=[]
for x in OUT:
    if 'aughter' in x['w'] and L: L[-1]['text']+=' (Laughter.)';continue
    if L and L[-1]['speaker']==x['speaker'] and x['s']-L[-1]['e']<4: L[-1]['e']=x['e'];L[-1]['text']+=' '+x['w']
    else: L.append(dict(speaker=x['speaker'],s=x['s'],e=x['e'],text=x['w']))
json.dump(L,open(P+'lines.json','w'),indent=1)
if len(sys.argv)>1:
    for r in rep: print(r)
