# python3 n3.py mapa[:fx,fy ...] ... : fotos do jogo em pontos do mapa (fração), tela de celular 1080p
import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=None; A=[]
for q in sys.argv[1:]:
    m,_,r=q.partition(':'); pts=[tuple(float(v) for v in p.split(',')) for p in r.split('/')] if r else [None]
    if t is None: t=T('paladino',m,porta=8820)
    else: t.J(f"vai('{m}',{{}})"); t.W(6000)
    for p in pts:
        if p: t.J("(()=>{let X=M.w*%f,Y=M.h*%f,b=null,bd=1e9;for(let i=0;i<4000;i++){const a=i*2.4,r=3*Math.sqrt(i)*3,x=X+Math.cos(a)*r,y=Y+Math.sin(a)*r;if(x>60&&y>60&&x<M.w-60&&y<M.h-60&&livre(x,y)){b=[x,y];break}}if(b){P.x=b[0];P.y=b[1]}})()"%p)
        t.J("PASSA(.4)"); t.W(700); t.foto()
    print(m,t.J("JSON.stringify([id,Z,VW|0,VH|0,!!(N3&&!N3.ruim),M.pecas.length])"))
n=len(t.A); W=Image.new('RGB',(1688,780*((n+1)//2)))
for i,x in enumerate(t.A): W.paste(Image.open(x).convert('RGB').resize((844*1,390*1),1) if n>4 else Image.open(x).convert('RGB').resize((844,390),1),(i%2*844,i//2*390))
W=W.crop((0,0,1688,390*((n+1)//2))); W.save('/tmp/N3.png'); t.fim()
