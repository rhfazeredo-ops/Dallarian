# foto de perto dos moradores: abre cada mapa e põe o herói ao lado de grupos de gente
import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=T('paladino','cidade'); I=[]
for m in sys.argv[1].split(','):
    t.J(f"vai('{m}',{{}})"); t.W(6500)
    if len(sys.argv)>2: t.J("window.poeAmb&&poeAmb()"); t.W(500)
    L=json.loads(t.J("JSON.stringify(NP.filter(n=>!n.bicho).map(n=>[n.x|0,n.y|0,n.sp,!!(I[n.sp]&&I[n.sp].pv),n.amb||0]))")); print(m,len(L),'sem modelo novo:',sorted({q[2] for q in L if not q[3]}))
    c=max(L,key=lambda q:(q[4]*99+sum(abs(q[0]-p[0])<230 and abs(q[1]-p[1])<120 for p in L))); t.J(f"P.x={c[0]+36};P.y={c[1]+30};cx=P.x-VW/2;cy=P.y-VH/2"); t.W(900); t.foto(); I.append(Image.open(t.A[-1]).convert('RGB').resize((844,390)))
W=Image.new('RGB',(1688,390*((len(I)+1)//2))); [W.paste(a,(i%2*844,i//2*390)) for i,a in enumerate(I)]; W.save('/tmp/GENTE.png')
print(t.J("JSON.stringify([PVQ.size,[...PVQ.values()].reduce((a,c)=>a+c.width*c.height*4,0)/1e6,Object.keys(PVD).length])"))
t.J("vai('cidade',{})"); t.W(7000); print('quadro ms',t.J("(()=>{let a=performance.now();for(let i=0;i<60;i++)des();return (performance.now()-a)/60})()")); t.fim()
