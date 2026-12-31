import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=T('paladino','ribeira',porta=8832)
for m in sys.argv[1:]:
    print(m,t.J("""(async()=>{const a=performance.now();await vai('%s',{});let n=0;while((typeof id==='undefined'||id!=='%s')&&n++<300)await new Promise(r=>setTimeout(r,100));const c=Math.round(performance.now()-a);await new Promise(r=>setTimeout(r,2500));
    const F=[];for(let k=0;k<Math.min(8,MB.length);k++){const o=MB[Math.floor(k*MB.length/8)];P.x=o.x+40;P.y=o.y+40;const p=pausa;pausa=false;for(let i=0;i<40;i++){upd(1/60);const q=performance.now();des();F.push(performance.now()-q)}pausa=p;P.hp=P.mhp||P.hp}F.sort((x,y)=>x-y);let ix=0;for(const k in PVD){const f=await PVD[k];ix+=f.ix.length}
    const V=new Set(MB.filter(o=>!I[o.sp]||!I[o.sp].pm).map(o=>o.sp));return JSON.stringify({carga_ms:c,mobs:MB.length,med:+F[F.length>>1].toFixed(1),p95:+F[Math.floor(F.length*.95)].toFixed(1),max:+F[F.length-1].toFixed(1),folhasMB:Math.round(ix/1e6),quadrosMB:Math.round(pmN*4/1e6),velhos:[...V]})})()"""%(m,m)),flush=True)
t.fim()
