import sys; sys.path.insert(0,'/home/claude/t')
from base import T
from PIL import Image,ImageDraw
import io
out=sys.argv[1]; cls=sys.argv[2].split(','); mapa=sys.argv[3] if len(sys.argv)>3 else 'campos'; porta=int(sys.argv[4]) if len(sys.argv)>4 else 8811
W,H=300,230; R=[]
for c in cls:
    t=T(c,mapa,{'lv':60},porta); t.J("pausa=true;document.querySelectorAll('#ac,#joy,#hud,#C').forEach(e=>e.style.opacity=0)")
    t.J("window.PREP=()=>{const m=MB.filter(m=>m.hp>0&&!m.B.ch).slice(0,3);if(!window.CT){CT=vaga(M.w*.5,M.h*.5,50,[],0,900)}P.x=CT[0];P.y=CT[1];m.forEach((m,i)=>{m.x=P.x+[70,95,55][i];m.y=P.y+[0,34,-36][i];m.hp=m.mhp=9e6;m.st='caca';m.ox=m.x;m.oy=m.y});P.hp=vmax();P.mp=mmax();P.st='idle';P.d=dirDe(1,0);for(let i=0;i<9;i++)P.cd[i]=0;P.fora=0}")
    row=[]
    for b in range(0,7):
        t.J("PREP();PASSA(.05)"); t.J(f"PREP();pausa=false;golpe({b});pausa=true")
        for s in (.3,.35):
            t.J(f"P.hp=vmax();PASSA({s})"); im=Image.open(io.BytesIO(t.pg.screenshot(clip=dict(x=422-W/2+30,y=195-H/2-10,width=W,height=H)))).convert('RGB'); row.append(im.resize((W,H),1))
        t.J("PASSA(1.2)")
    R.append((c,row)); 
    if t.er: print(c,t.er[:3])
    t.er=[]; t.fim()
w=len(R[0][1]); S=Image.new('RGB',(w//2*W,len(R)*H*2))
for i,(c,row) in enumerate(R):
    for j,im in enumerate(row): S.paste(im,(j//2*W,(i*2+j%2)*H))
    ImageDraw.Draw(S).text((4,i*2*H+4),c,fill='white')
S.save(out)
