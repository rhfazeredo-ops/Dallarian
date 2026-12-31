# python3 mob5.py mapa k1,k2,... : põe os monstros em fila (parado, andando, golpe, apanhando, caído) e fotografa
import sys; sys.path.insert(0,'/home/claude/t')
from base import *
m=sys.argv[1]; D_=json.load(open('/home/claude/mobs5/porf.json')); ks=[(D_.get(x) or D_[x+'_g'])[0] for x in sys.argv[2].split(',')]; t=T('paladino',m,porta=8831); t.W(2500)
fx=sys.argv[3] if len(sys.argv)>3 else None
if fx: t.J("(()=>{P.x=M.w*%s;P.y=M.h*%s})()"%tuple(fx.split(',')))
r=t.J("""(async()=>{window.ERR=[];const ks=%s;MB.length=0;P.x=Math.round(P.x);let j=0;for(const k of ks){const[b,c]=spMob(k),sp=await folha(b,c);if(/^ch_/.test(b))await img(sp+'_h').catch(e=>ERR.push(''+e));const E=[{},{an:1,t:.1,d:1},{st:'bate',q:7,d:2},{st:'bate',q:8,d:2},{fl:1,st:'bate',q:8,d:3},{hp:0,t:.2,d:3},{an:1,t:.3,d:6},{st:'zona',t:.5,d:1,H:{d:1,s:{}}}];E.forEach((e,i)=>{const o=nasce({k,ox:P.x-330+i*110,oy:P.y-110+j*95,nv:10});o.sp=sp;Object.assign(o,{d:0,t:0,st:'para',an:0},e);MB.push(o)});j++}
pausa=true;window.MBT=MB.slice();return JSON.stringify([ks.map(k=>I[MBT.find(o=>o.k===k).sp]&&!!I[MBT.find(o=>o.k===k).sp].pm),ERR])})()"""%json.dumps(ks))
print(r); t.J("(()=>{pausa=true;try{des()}catch(e){ERR.push(e.stack)}})()"); t.foto(); print(t.J("JSON.stringify(ERR)")); 
import shutil; shutil.copy(t.A[-1],'/tmp/MOB.png'); t.fim()
