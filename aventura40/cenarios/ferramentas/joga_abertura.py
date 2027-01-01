import sys,json; sys.path.insert(0,'/home/claude/t')
from base import T
cl=sys.argv[1]; por=int(sys.argv[2]); vel=int(sys.argv[3]) if len(sys.argv)>3 else 3
t=T(cl,'ribeira',dict(lv=1,ou=0,teste=0),por)
print('inicio',t.J("JSON.stringify([id,AB&&AB.c,AB&&AB.t,S.lv,MISS.length,NP.length,AB&&AB.run.length])")); t.foto()
t.J(open('/home/claude/t/robo.js').read()); t.J("ROB.vel=%d;ROB.on=1;ROB.rol=.35"%vel)
ult=0;c0=None
for i in range(150):
    t.W(1000); e=t.J("JSON.stringify({c:AB?AB.c:9,t:+ROB.t.toFixed(0),hp:Math.round(P.hp),vm:vmax(),lv:S.lv,x:Math.round(P.x),y:Math.round(P.y),mb:MB.filter(m=>m.hp>0&&m.q==='ab').map(m=>m.k.slice(3,6)+Math.round(m.hp/m.mhp*100)+m.st[0]).join(),q:ROB.quedas,f:AB?Object.keys(AB.f).join(''):''})"); d=json.loads(e)
    if d['c']!=c0 or i%8==0:
        print(e)
    if d['c']!=c0 or i%(7 if d['c']==4 else 5)==0:
        t.foto(); c0=d['c']
    if d['c']==9: break
t.W(3000); t.foto(); print('\n'.join(t.J("ROB.log"))); print(t.J("JSON.stringify([id,S.lv,S.inv,S.eq,S.ab,S.ou,NP.map(n=>n.k).join()])"))
t.A=t.A[:24]; t.folha('/tmp/AB_%s.png'%cl,4,.5); t.fim()
