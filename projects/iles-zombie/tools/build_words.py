import json,re
P='/home/user/claude-code-transcriptions-/projects/iles-zombie/'
F,C,G,D,H='MR. FIELD','MR. CALVERT','JUDGE GRAVES','JUDGE DOUGLAS','JUDGE HIGGINBOTHAM'
# window file, start, end, speaker, corrected text (word for word from two models; None = the medium model's words as they are)
R=[('47_67',49,66,F,"Waylon was arrested for making a zombie joke to a small group of friends on Facebook. The Rapides Parish Sheriff's Office responded by deploying a SWAT team to arrest him without a warrant and without any further investigation beyond reading the post."),
('217_276',260.5,268,F,None),
('268_284',268,284,F,None),
('754_812',756,811.5,F,None),
('1400_1512',1400,1412.2,D,None),('1400_1512',1412.6,1456.4,C,None),('1400_1512',1456.5,1458.8,G,None),('1400_1512',1459,1475.7,C,None),('1400_1512',1475.8,1477.6,G,None),('1400_1512',1477.6,1482.5,C,None),('1400_1512',1482.5,1483.87,G,None),('1400_1512',1483.88,1493.9,C,None),
('1718_1802',1718,1772,H,None),('1718_1802',1772.02,1782.4,C,None),('1718_1802',1787,1794,H,None),
('1800_1888',1800,1853,C,None),('1800_1888',1855.7,1859.13,D,None),('1800_1888',1859.6,1864.7,C,None),('1800_1888',1869.6,1871.9,G,None),('1800_1888',1872,1888,C,None),
('1968_2004',1973,2000.8,F,None)]
fix={'Whelan':'Waylon','Rapids':'Rapides','fuck':'[bleep]','Eyles':'Iles','Ailes':'Iles','Vile':'Iles','language,':'language.','no.':'no,','There':'There'}
W=[]
for f,a,z,sp,_ in R:
  for x in json.load(open(f'w_{f}.medium.en.json')):
    if a<=x['s']<z:
      w=x['w']
      if w.startswith('-') and len(w)>2 and W: W[-1]['w']+=w; W[-1]['e']=x['e']; continue
      if w=='-': continue
      W.append(dict(w=fix.get(w,w),s=x['s'],e=x['e'],speaker=sp))
# hand-checked overlap: Judge Graves runs through Mr. Calvert's answer (three passes, two models)
W+=[dict(w=w,s=s,e=e,speaker=sp) for w,s,e,sp in [('All',1493.70,1493.8,G),('right,',1493.8,1494.0,G),('my',1494.02,1494.22,G),('only',1494.22,1494.36,G),('question',1494.36,1494.6,G),('was,',1494.6,1494.82,G),('was',1494.88,1495.02,G),('there',1495.02,1495.24,G),('a',1495.24,1495.42,G),("citizen's",1495.42,1495.8,G),('complaint?',1495.8,1496.2,G),("That's",1496.7,1497.12,C),('what',1497.12,1497.23,C),('was',1497.23,1497.42,C),('reported.',1497.42,1497.67,C),('Your',1497.68,1497.76,G),('answer',1497.76,1498.0,G),('is',1498.0,1498.22,G),('you',1498.4,1498.84,G),("don't",1498.84,1499.06,G),('know.',1499.06,1499.32,G),('Sure.',1499.52,1499.7,C),('So.',1865.66,1865.95,C)]]
W=[x for x in W if not (1855.0<x['s']<1855.7) and not (1493.6<x['s']<1494.05 and x['w']=='So...')]
W.sort(key=lambda x:x['s'])
T={w:i for i,w in enumerate([])}
def at(t,w,new=None,s=None,e=None):
  x=min((y for y in W if y['w']==w),key=lambda y:abs(y['s']-t)); assert abs(x['s']-t)<1.5,(w,t,x)
  if new:x['w']=new
  if s:x['s']=s
  if e:x['e']=e
at(1869.7,'He',s=1870.05); at(1864.6,'deputy.',s=1864.38,e=1864.62); at(1864.0,"sheriff's",e=1864.38)
at(56.8,'Office',s=56.5); at(56.4,"Sheriff's",e=56.5); at(1977.9,'no,'); at(1978.7,'There','there'); at(1838.3,'Iles',s=1838.2); at(1839.0,'comment,','comment.'); at(1839.5,"he's","He's"); at(1493.75,'All',s=1493.72)
at(1787.4,'to','To',s=1788.55,e=1788.72); at(1855.8,'Was',s=1855.24,e=1855.66); at(1856.0,'the',s=1855.7,e=1856.1); at(1873.4,'what','what,'); at(1874.1,'He','he'); at(1788.4,'me,',s=1788.72,e=1788.92); at(1793.7,'frankly,','frankly.')
for x in W:
  if x['e']-x['s']<.03:x['e']=round(x['s']+.05,3)
at(767.0,'emoji,','emoji.'); at(61.3,'warrant','warrant.'); at(1843.4,'comments','comments.')
i=0
while i<len(W)-1:   # one word on screen: "Mr. Bailey's"
  if W[i]['w']=='Mr.' and W[i+1]['speaker']==W[i]['speaker']: W[i]['w']='Mr. '+W[i+1]['w']; W[i]['e']=W[i+1]['e']; del W[i+1]
  i+=1
json.dump(W,open(P+'audio/words.json','w'))
L=[]
for x in W:
  if not L or L[-1]['speaker']!=x['speaker'] or (re.search(r'[.?!]$',L[-1]['text']) and not L[-1]['text'].endswith('Mr.')) or x['s']-L[-1]['e']>8: L.append(dict(speaker=x['speaker'],s=x['s'],e=x['e'],text=x['w']))
  else: L[-1]['text']+=' '+x['w']; L[-1]['e']=x['e']
json.dump(L,open(P+'lines.json','w'),indent=0)
for l in L: print(f"{l['s']:.2f}-{l['e']:.2f} {l['speaker'][-8:]}: {l['text']}")
