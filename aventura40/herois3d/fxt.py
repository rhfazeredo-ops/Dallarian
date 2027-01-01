# python3 fxt.py classe roupa [mapa] : todas as magias no meio de monstros, 4 instantes cada -> /tmp/fx_<classe>.png
import sys; sys.path.insert(0,'/home/claude/t')
from base import T
from PIL import Image,ImageDraw
import io
c=sys.argv[1]; rp=int(sys.argv[2]) if len(sys.argv)>2 else 1; mp=sys.argv[3] if len(sys.argv)>3 else 'campos'
W,H=380,300; t=T(c,mp,dict(lv=80,roupa=rp,lpv=1,ou=999),8880+rp); t.W(900)
t.J("pausa=true;document.querySelectorAll('#ac,#joy,#hud,#C').forEach(e=>e.style.opacity=0);diz=()=>{}")
t.J("window.PASSA=s=>{const e=[];pausa=false;for(let i=0;i<s*60;i++){try{upd(1/60);des()}catch(x){console.error(x.stack);break}}pausa=true};window.PREP=()=>{const m=MB.filter(m=>!m.B.ch).slice(0,4);if(!window.CT){CT=vaga(M.w*.5,M.h*.5,50,[],0,900)}P.x=CT[0];P.y=CT[1];m.forEach((m,i)=>{m.x=P.x+[78,104,58,-60][i];m.y=P.y+[0,36,-40,30][i];m.hp=m.mhp=9e6;m.at=0;m.st='caca';m.ox=m.x;m.oy=m.y});MB=m;P.hp=vmax();P.mp=mmax();P.st='idle';if(P.forma!==3)P.av=0;P.d=dirDe(1,0);for(let i=0;i<9;i++)P.cd[i]=0;P.fora=0;if(typeof poeForma_!=='undefined')0;limpaHab()}")
FM=int(sys.argv[4]) if len(sys.argv)>4 else 0
R=[]; F=[None]+( [0] if c!='feral' else [0])
for b in range(0,7):
    t.J("PREP();PASSA(.2)"); FM and FM<3 and t.J(f"if(P.forma!=={FM})viraForma({FM});PASSA(.5)"); FM==3 and t.J("if(P.forma!==3){pausa=false;golpe(6);pausa=true;PASSA(1.3)}P.av=P.avm=99"); t.J(f"PREP();pausa=false;try{{golpe({b})}}catch(e){{console.error(e.stack)}};pausa=true"); row=[]
    for s in ((.36,.12,.12,.2) if b<2 else (.34,.16,.3,.6)):
        t.J(f"P.hp=vmax();PASSA({s})"); im=Image.open(io.BytesIO(t.pg.screenshot(clip=dict(x=422-W/2+34,y=195-H/2-24,width=W,height=H)))).convert('RGB'); row.append(im.resize((W,H),1))
    R.append(row); t.J("PASSA(1)")
print(c,rp,'ERROS',sorted(set(str(x)[:260] for x in t.er))[:4])
S=Image.new('RGB',(4*W,7*H))
for i,row in enumerate(R):
    for j,im in enumerate(row): S.paste(im,(j*W,i*H))
    ImageDraw.Draw(S).text((4,i*H+4),f'{c} {i}',fill='white')
S.save(f'/tmp/fx_{c}{FM or ""}.png'); t.fim()
