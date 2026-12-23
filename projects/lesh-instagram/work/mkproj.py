import json
P='/home/user/claude-code-transcriptions-/projects/lesh-instagram'
L=lambda f:json.load(open(f))
W=[]
def take(f,a,b): W.extend(dict(w) for w in L(f) if a<=w['s']<b)
take('w5.json',814,850); take('w4.json',352.9,428); take('w1.json',1296,1428); take('w7.json',1428,1464.1); take('w1.json',1464.1,1500); take('w2.json',1500,1694.9); take('w3.json',1694.9,1764.0); take('w6.json',1764.0,1785)
for w in W:
    if w['w']=='Lesch\'s': w['w']="Lesh's"
    if w['w']=='Leshen\'s': w['w']="Lesh's"
W.sort(key=lambda w:w['s'])
for w in W: w['w']=w['w'].replace('Lesch','Lesh')
# wording corrected by hand against the sound (three passes)
def sub(near,old,new):
    c=[w for w in W if w['w']==old and abs(w['s']-near)<1.2]; assert c,(near,old,[w['w'] for w in W if abs(w['s']-near)<1.5]); min(c,key=lambda w:abs(w['s']-near))['w']=new
sub(1777.8,'be','be-'); sub(1778,'where,','beware,'); W=[w for w in W if w['w']!='be-']
sub(1317,'prosecution,','prosecution.'); sub(1353,'Gear','gear'); sub(1355,'the','the,'); sub(1361,'no','no,'); sub(1366,'Well','Well,') if 0 else None
sub(1708.3,'crime.','crime?')
sub(1373.1,'motivation,','motivation...'); sub(1516,'Lawrence,','Lawrence...'); sub(1512.9,'Mike','my'); sub(1513.5,'Patagonia,','Patagonia')
for w in W:
    if w['w']=='that' and abs(w['s']-356)<.8: w['s'],w['e']=355.85,356.08
    if w['w']=='he' and abs(w['s']-357)<1.2: w['s'],w['e']=357.34,357.52
    if abs(w['s']-1360.10)<.02 and w['w']=='Well,': w['s'],w['e']=1359.88,1360.12
    if w['s']==1373.9: w['w']='The'
    if abs(w['s']-1517.22)<.01: w['w'],w['s'],w['e']='Does',1517.58,1517.72
    if w['w']=='the' and abs(w['s']-1517.70)<.02: w['s']=1517.72
sub(1712.9,'yes,','yes...'); sub(1720,'the','the,')
sub(1507.3,'profit,','profit...')
for w in W:
    if w['w']=='all' and abs(w['s']-1507.6)<.6: w['w']='All'; w['s']=1507.62
SP=[(0,'MR. SAMP'),(813,'MR. BRENTON'),(852,'MR. SAMP'),(343,'JUDGE'),(376.22,'MR. SAMP'),(417.1,'JUDGE'),(423.6,'MR. SAMP'),
(1296,'MR. BRENTON'),(1296,'JUDGE'),(1303.4,'MR. BRENTON'),(1306.3,'JUDGE'),(1359.8,'MR. BRENTON'),(1362.9,'JUDGE'),(1364.8,'MR. BRENTON'),(1399.9,'JUDGE'),(1418.9,'MR. BRENTON'),(1446.9,'JUDGE'),(1464.0,'MR. BRENTON'),(1471,'JUDGE'),(1482.7,'MR. BRENTON'),(1509.7,'JUDGE'),(1522.5,'MR. BRENTON'),(1544.5,'JUDGE ROSSMAN'),(1556.1,'MR. BRENTON'),(1556.3,'JUDGE ROSSMAN'),(1570.9,'MR. BRENTON'),(1600.1,'JUDGE ROSSMAN'),(1604.3,'MR. BRENTON'),(1607.7,'JUDGE ROSSMAN'),(1615.8,'MR. BRENTON'),(1660.4,'JUDGE ROSSMAN'),(1666.5,'MR. BRENTON'),(1688.6,'JUDGE'),(1696.05,'MR. BRENTON'),(1704.6,'JUDGE'),(1709.2,'MR. BRENTON'),(1723.85,'JUDGE ROSSMAN'),(1737.8,'MR. BRENTON'),(1766.5,'JUDGE'),(1769.4,'MR. BRENTON'),(1778.5,'JUDGE'),(1779.4,'MR. BRENTON')]
SP.sort(key=lambda x:x[0])
for w in W: w['speaker']=[s for t,s in SP if t<=w['s']+.001][-1]; w.pop('p',None)
json.dump(W,open(P+'/audio/words.json','w'),indent=1)
lines=[]
for w in W:
    if not lines or lines[-1]['speaker']!=w['speaker'] or (lines[-1]['text'][-1] in '.?!' and w['s']-lines[-1]['e']>.7): lines.append(dict(speaker=w['speaker'],s=w['s'],e=w['e'],text=w['w']))
    else: lines[-1]['text']+=' '+w['w']; lines[-1]['e']=w['e']
json.dump(lines,open(P+'/lines.json','w'),indent=1)
for l in lines: print(f"{l['s']:.1f} {l['speaker']}: {l['text'][:170]}")
