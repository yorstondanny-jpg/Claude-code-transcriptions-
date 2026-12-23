def near(w,t,tol=0.6):
    c=[x for x in OUT if x['w']==w and abs(x['s']-t)<tol]; assert c,(w,t); return min(c,key=lambda x:abs(x['s']-t))
def drop(w,t): OUT.remove(near(w,t))
drop('All',984.16); drop('right.',984.16); near('why...',984.76)      # not on the tape by two listening passes
drop('but',1017.28); near('cloth,',1016.96).update(w='cloth.'); near('not',1017.62).update(w='Not')
drop('a',1020.44); drop('the',1022.32); drop('city',1022.32); near('Well,',1022.32).update(w='Well--',s=1022.68,e=1022.96)
near("It's",982.44).update(w="It's",s=982.4,e=982.52)
x=near("It's",983.4); x.update(w='It',e=983.46); OUT.insert(OUT.index(x)+1,{'w':'is','s':983.46,'e':983.54,'speaker':'MR. CHERRICK'})
near('judgment--',973.38).update(w='judgment--')
q=near('No,',981.0); near('Justice',981.96).update(w='Justice--')
for t,e in [(988.28,989.2),(973.82,974.3),(1351.88,1352.5)]:
    m=near('(Laughter.)',t); m.update(s=t+0.02,e=e)
near('Would',1411.82).update(s=1411.62,e=1411.84); near('What',1428.3,1.5).update(s=1429.2,e=1429.54)
near('If',1449.16).update(s=1449.2,e=1449.36); near('she',1449.0).update(s=1449.36,e=1449.52); near('values.',1448.66).update(e=1449.0)
near('A',975.52).update(s=975.54); near('--a',974.38).update(w='a')
near('That',971.96).update(s=972.3,e=972.45); near('was',972.0).update(s=972.45)
near('It',688.6).update(s=688.5,e=688.6)
near('I',1023.32).update(s=1023.2,e=1023.42)
near('case,',1437.8).update(w='case.')   # a 0.5 s stop: the clause after it stands alone in the cut
# the lawyer's start of an answer, heard by two models on separate passes (the official transcript leaves it out)
q=near('why',985.5); i=OUT.index(q)
for w,s,e in [('judgment--',985.6,985.88),('the',985.48,985.58),('Well,',985.14,985.44)]: OUT.insert(i,{'w':w,'s':s,'e':e,'speaker':'MR. CHERRICK'})
q.update(s=985.92,e=986.08); near('triangles',985.98).update(s=986.1)
