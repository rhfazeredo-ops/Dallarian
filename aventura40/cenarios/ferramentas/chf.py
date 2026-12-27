import sys; sys.path.insert(0,'/home/claude/t')
from base import T
t=T('paladino','campos',{'lv':80})
for m,k in (('dg_covil','rdb_ignarok'),('dg_forja','dgb_forja'),('dg_inverno','dgb_inverno'),('dg_necropole','dgb_necropole')):
    t.J(f"vai('{m}')"); t.W(5000)
    t.J("(()=>{const b=MB.find(m=>m.k==='%s');MB=MB.filter(m=>m===b);window.BO_=b;[P.x,P.y]=perto(b.x+40,b.y+120);b.st='caca';b.hp=b.mhp*.45;tam()})()"%k)
    for i in range(3): t.J("for(let i=0;i<3;i++){P.hp=vmax();PASSA(.4)};BO_.hp=BO_.mhp*.45"); t.foto()
t.folha('/tmp/FT.png',3,.7); t.fim()
