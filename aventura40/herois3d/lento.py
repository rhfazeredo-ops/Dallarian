# custo de desenhar o combate com todas as magias; uso: lento.py classe roupa
import sys; sys.path.insert(0,'/home/claude/t')
from base import T
c,r=sys.argv[1],int(sys.argv[2])
t=T(c,'garganta',dict(lv=80,roupa=r,ou=999),8870); t.W(600)
x=t.J("""(()=>{pausa=true;const q=vaga(M.w*.5,M.h*.5,50,[],0,900);P.x=q[0];P.y=q[1];const m=MB.filter(m=>!m.B.ch).slice(0,4);m.forEach((m,i)=>{m.x=P.x+[78,104,58,-60][i];m.y=P.y+[0,36,-40,30][i];m.hp=m.mhp=9e6});MB=m;const L=[];let R='';
const roda=(n,g_)=>{for(let i=0;i<n;i++){upd(1/60);const a=performance.now();des();g.getImageData(0,0,1,1);L.push(performance.now()-a)}};
pausa=false;roda(40);L.length=0;roda(60);const base=L.reduce((a,b)=>a+b)/L.length;
for(let b=0;b<7;b++){L.length=0;P.mp=mmax();P.hp=vmax();P.cd.fill(0);P.st='idle';golpe(b);roda(70);const s=[...L].sort((a,b)=>a-b);R+=' '+(L.reduce((a,b)=>a+b)/L.length).toFixed(1)+'/'+s[66].toFixed(0)}
pausa=true;return 'parado '+base.toFixed(1)+' | media/pior'+R})()""")
print(c,r,x,t.er[:1]); t.b.close(); t.p.stop(); t.sv.kill()
