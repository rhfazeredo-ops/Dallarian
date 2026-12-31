import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=T('paladino','ribeira',porta=8833); ms=json.loads(t.J("JSON.stringify(Object.keys(B.mapa))")); a,b=map(int,sys.argv[1].split('/')); V=set(); L=[]
for m in ms[a::b]:
    try:
        r=json.loads(t.J("""(async()=>{const a=performance.now();vai('%s',{});let n=0;while((id!=='%s'||(typeof indo!=='undefined'&&indo))&&n++<250)await new Promise(r=>setTimeout(r,100));const c=Math.round(performance.now()-a);des();let ix=0;for(const k in PVD){const f=await PVD[k];ix+=f.ix.length}
        return JSON.stringify([id,c,MB.length,Math.round(ix/1e6),[...new Set([...MB,...FAU.a].filter(o=>!I[o.sp]||!I[o.sp].pm).map(o=>o.sp))]])})()"""%(m,m)))
        L.append(r); V|=set(r[4])
        if r[0]!=m: print('NAO ENTROU',m,r)
    except Exception as e: print('ERRO',m,str(e)[:300])
L.sort(key=lambda r:-r[3]); print(len(L),'mapas; mais pesados',L[:6]); print('mais lentos',sorted(L,key=lambda r:-r[1])[:4]); print('velhos',V); t.fim()
