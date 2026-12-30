# parado, corrida, disparada, montaria, sentado, morte, espirito, 8 direcoes
import sys; sys.path.insert(0,'/home/claude/t')
from base import *; import io
cl=sys.argv[1]; t=T(cl,'bosque_dourado',porta=8815+len(cl)%2)
t.J("""(()=>{diz=()=>{};pausa=true;let bx=0,by=0;for(let i=0;i<9000;i++){const x=300+(i*137.5)%(M.w-600),y=300+(i*i*7.3)%(M.h-600);if([[0,0],[60,0],[-60,0],[0,60],[0,-60],[100,70],[-100,-70],[100,-70],[-100,70]].every(([a,b])=>livre(x+a,y+b))&&M.pecas.every(p=>p[2]>x+190||p[2]+p[4]<x-190||p[3]>y+150||p[3]+p[5]<y-170)&&NP.every(n=>Math.hypot(n.x-x,n.y-y)>150)){bx=x;by=y;break}}MB=[];window.QX=2104;window.QY=1540;P.x=QX;P.y=QY})()""")
R=[]
def tira(js,dt=.0):
    t.J("pausa=false;"+js+f";if({dt})PASSA({dt});else des();pausa=true;des()"); p=t.J("(()=>{const r=cvG.canvas.getBoundingClientRect();return[r.left+(P.x-cx)*r.width/VW,r.top+(P.y-cy)*r.height/VH]})()")
    im=Image.open(io.BytesIO(t.pg.screenshot())).convert('RGB'); X,Y=int(p[0]*2),int(p[1]*2)-70; R.append(im.crop((X-130,Y-150,X+130,Y+150)))
Z="P.x=QX;P.y=QY;P.mx=P.my=0;P.esc=null;P.av=0;P.st='idle';P.t=0;P.fan=0;P.sen=0;montado=null;EFX=[];FX=[];"
for d in range(8): tira(Z+f"P.d={d};PASSA(.1)")
for d in range(8): tira(Z+f"P.d={d};P.st='run';P.t={.05*d}")
for d in range(8): tira(Z+f"P.d=2;P.st='run';P.t={(d*1.5+.2)/21}")
t.J("(async()=>{const k=Object.keys(MTS)[0];window.KM=await folha('mt_'+k);await folha('mt_'+k+'_f');return KM})()")
for d in range(8): tira(Z+f"montado={{k:KM}};P.d={d}")
for d in range(2): tira(Z+f"P.d={d*2+1};P.st='cai';P.t={.1+.3*d}")
for d in range(3): tira(Z+f"P.fan=1;P.d={d}")
for d in range(3): tira(Z+f"P.sen={{}};P.d={d}")
W=Image.new('RGB',(260*8,300*-(-len(R)//8)))
for i,q in enumerate(R): W.paste(q,(i%8*260,i//8*300))
W.save(f'/tmp/lp2_{cl}.png'); t.fim()
