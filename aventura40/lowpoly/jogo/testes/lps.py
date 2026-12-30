# python3 lp.py paladino|paladina "0,2,3" [dir] : tira cada golpe/habilidade em 8 momentos
import sys; sys.path.insert(0,'/home/claude/t')
from base import *
import io
cl=sys.argv[1]; HB=[int(x) for x in sys.argv[2].split(',')]; dr=int(sys.argv[3]) if len(sys.argv)>3 else 1
t=T(cl,'bosque_dourado',{'roupa':int(sys.argv[4]),'lpv':1,'conq':{'raid':1,'estelar':1}},porta=8811+len(cl)%2)
print(t.J("JSON.stringify([SP(),!!lpI(),id,Math.round(P.x),Math.round(P.y)])"))
t.J("""(()=>{pausa=true;let bx=0,by=0;for(let i=0;i<9000;i++){const x=300+(i*137.5)%%(M.w-600),y=300+(i*i*7.3)%%(M.h-600);if([[0,0],[60,0],[-60,0],[0,60],[0,-60],[100,70],[-100,-70],[100,-70],[-100,70]].every(([a,b])=>livre(x+a,y+b))&&M.pecas.every(p=>p[2]>x+190||p[2]+p[4]<x-190||p[3]>y+150||p[3]+p[5]<y-170)&&NP.every(n=>Math.hypot(n.x-x,n.y-y)>150)){bx=x;by=y;break}}if(!bx)throw 'sem lugar';const m=MB.filter(m=>m.hp>0&&!m.B.ch&&!m.B.g)[0];for(const o of MB)if(o!==m)o.hp=0;m.x=bx+30;m.y=by+20;m.hx=m.x;m.hy=m.y;window.m0=m;m.mhp=m.hp=1e7;m.st='para';[P.x,P.y]=perto(m.x-62*DV[%d][0],m.y-46*DV[%d][1]);P.hp=vmax();P.lv=60;S.lv=60})()"""%(dr,dr)); t.J("diz=()=>{};window.X0=m0.x;window.Y0=m0.y;PASSA(.6);des()")
TM={0:[.08,.18,.26,.31,.35,.4,.48,.58],1:[.1,.2,.28,.33,.38,.5,.7,.9],2:[.08,.17,.24,.36,.5,.8,1.2,2],3:[.1,.2,.3,.4,.5,.62,.85,1.1],4:[.1,.18,.28,.4,.5,.6,.72,1.0],5:[.04,.09,.14,.2,.26,.32,.4,.55],6:[.1,.2,.3,.42,.6,.9,1.3,2.2]}
R=[]
for b in HB:
    gv=None; k=b
    if b in(10,11): gv=b-10; k=0
    t.J("(()=>{pausa=false;P.st='idle';P.t=0;LZ=null;P.av=0;P.esr=null;P.cd.fill(0);P.mp=mmax();P.esc=null;P.d=%d;EFX=[];FX=[];NUM=[];m0.hp=m0.mhp;m0.x=X0;m0.y=Y0;m0.vx=m0.vy=0;m0.at=0;[P.x,P.y]=perto(m0.x-62*DV[%d][0],m0.y-46*DV[%d][1]);golpe(%d);%s})()"%(dr,dr,dr,k,'' if gv is None else f'P.gv={gv}')); a=0; L=[]
    for x in TM[k]:
        t.J(f"P.hp=vmax();PASSA({x-a});pausa=true"); a=x; p=t.J("(()=>{const r=cvG.canvas.getBoundingClientRect();return[r.left+(P.x-cx)*r.width/VW,r.top+(P.y-cy)*r.height/VH]})()")
        im=Image.open(io.BytesIO(t.pg.screenshot())).convert('RGB'); X,Y=int(p[0]*2),int(p[1]*2)-60; q=im.crop((X-190,Y-190,X+190,Y+190)); L.append(q)
    R.append(L)
W=Image.new('RGB',(380*4,380*2*len(R)))
for j,L in enumerate(R):
    for i,q in enumerate(L): W.paste(q,(i%4*380,(j*2+i//4)*380))
W.save(f'/tmp/lps_{cl}_{sys.argv[4]}.png'); t.fim()
