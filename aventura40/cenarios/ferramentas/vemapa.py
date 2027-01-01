# vemapa.py mapa [lv]: fotografa o mapa inteiro em pedaços e monta reduzido, com grade em px do mapa
import sys,io; sys.path.insert(0,'/home/claude/t')
from base import T
from PIL import Image,ImageDraw
m=sys.argv[1]; t=T('paladino',m,dict(lv=5,ou=99),8893); t.W(900)
w,h,vw,vh=t.J("[M.w,M.h,VW,VH]"); print(w,h,vw,vh)
t.J("pausa=true;document.querySelectorAll('#ac,#joy,#hud,#C,#mi,#ms,#log,#cr,#nome').forEach(e=>e.style.opacity=0);FAU.a=[]")
K=.42; W=Image.new('RGB',(int(w*K),int(h*K)))
y=vh*.55
while True:
    x=vw/2
    while True:
        t.J(f"P.x={min(x,w-vw/2)};P.y={min(y,h-vh*.45)};des()"); im=Image.open(io.BytesIO(t.pg.screenshot())).convert('RGB'); cx,cy=t.J("[cx,cy]"); im=im.resize((int(vw*K)+1,int(vh*K)+1),1); W.paste(im,(int(cx*K),int(cy*K)))
        if x>=w-vw/2: break
        x+=vw*.92
    if y>=h-vh*.45: break
    y+=vh*.9
d=ImageDraw.Draw(W)
for i in range(0,w,300): d.line([(i*K,0),(i*K,h*K)],fill=(255,255,255) if i%600==0 else (150,150,150)); d.text((i*K+2,2),str(i),fill='yellow')
for i in range(0,h,300): d.line([(0,i*K),(w*K,i*K)],fill=(255,255,255) if i%600==0 else (150,150,150)); d.text((2,i*K+2),str(i),fill='yellow')
for n in t.J("NP.filter(n=>!n.nome&&!n.bicho).map(n=>[n.x,n.y,n.k])"): d.ellipse([n[0]*K-4,n[1]*K-4,n[0]*K+4,n[1]*K+4],fill='red'); d.text((n[0]*K+5,n[1]*K-5),n[2],fill='white',stroke_width=2,stroke_fill='black')
W.save(f'/tmp/mapa_{m}.png'); print(W.size); t.fim()
