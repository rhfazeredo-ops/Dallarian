import sys,io; sys.path.insert(0,'/home/claude/t')
from base import T
from PIL import Image
R=[]
for c,r in(('bruxo',1),('maga',1),('maga',2),('sacerdotisa',1)):
    t=T(c,'garganta',dict(lv=80,roupa=r,lpv=1,ou=999),8895); t.W(700); t.J("pausa=true;document.querySelectorAll('#ac,#joy,#hud,#C').forEach(e=>e.style.opacity=0);MB=[];const q=vaga(M.w*.5,M.h*.5,50,[],0,900);P.x=q[0];P.y=q[1];P.av=P.avm=99;P.avm=100;P.av=90")
    row=[]
    for d in range(8):
        t.J(f"P.d={d};pausa=false;for(let i=0;i<20;i++){{upd(1/60);MB=[];P.d={d};des()}}pausa=true"); im=Image.open(io.BytesIO(t.pg.screenshot(clip=dict(x=422-110,y=195-130,width=220,height=220)))).convert('RGB'); row.append(im.resize((220,220)))
    print(c,t.er[:2]); R.append(row); t.fim()
S=Image.new('RGB',(8*220,len(R)*220))
for y,r in enumerate(R):
    for x,i in enumerate(r): S.paste(i,(x*220,y*220))
S.save('/tmp/asas.png')
