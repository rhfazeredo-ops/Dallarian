import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=T('paladino','cidade'); 
print(t.J("""(()=>{const w=M.gw,h=M.mask.length/w,V=new Uint8Array(w*h),Q=[];const i0=Math.floor(M.inicio[1]/8)*w+Math.floor(M.inicio[0]/8);V[i0]=1;Q.push(i0);for(let a=0;a<Q.length;a++){const i=Q[a];for(const s of[1,-1,w,-w]){const j=i+s;if(j>=0&&j<w*h&&!V[j]&&M.mask[j]==='1'){V[j]=1;Q.push(j)}}}
const ok=(x,y,r)=>{for(let j=-r;j<=r;j+=8)for(let i=-r;i<=r;i+=8)if(Math.hypot(i,j)<=r&&V[Math.floor((y+j)/8)*w+Math.floor((x+i)/8)])return 1;return 0};
const R=[];for(const p of M.portas)if(!ok(p[0],p[1],26))R.push(['porta',...p]);for(const n of NP)if(!ok(n.x,n.y,40))R.push(['npc',n.k||n.bicho,n.x|0,n.y|0]);for(const n of NP)if(n.k&&escondido(n.x,n.y))R.push(['tapado',n.k,n.nome||'',n.x|0,n.y|0]);for(const k in M.entradas)if(!ok(...M.entradas[k].slice(0,2),10))R.push(['ent',k]);for(const s of M.saidas)if(!ok((s.r[0]+s.r[2])/2,(s.r[1]+s.r[3])/2,60))R.push(['saida',s.para]);
for(const q of MISS)if(q.o&&q.o.pt&&(q.o.m==='cidade'))for(const p of q.o.pt){const[x,y]=noMapa(p[0],p[1]);if(!ok(x,y,40))R.push(['pt',q.id])}
return JSON.stringify([NP.length,R,NP.filter(n=>n.k&&n.k[0]!=='_').map(n=>[n.k,n.x|0,n.y|0]),ANJO,M.portas.filter(p=>p[2]!=='casa')])})()"""))
print(t.J("(()=>{let a=performance.now();for(let i=0;i<60;i++)des();return (performance.now()-a)/60})()"))
t.fim()
