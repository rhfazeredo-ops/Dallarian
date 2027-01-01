# python3 monta5.py heroi chave1,chave2,... : foto do herói montado em 4 direções (chave sem 'redea_'; grifo/hipogrifo/manticora = voo)
import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=T(sys.argv[1],'garganta',porta=8835); t.W(1500); L=[]
for k in sys.argv[2].split(','):
    v=k in('grifo','hipogrifo','manticora')
    print(k,t.J("""(async()=>{MB.length=0;const b='%s';const k=await folha(b),f=await folha(b+'_f');return JSON.stringify([!!I[k].pm,!!I[f]&&!!I[f].pm])})()"""%((k+'_v') if v else 'mt_'+k)))
    t.J("""(()=>{pausa=true;const b='%s',c=CEL[b];des();g.fillStyle='#7a966b';g.fillRect(0,0,VW,VH);[0,1,2,3,4,6].forEach((d,i)=>{const x=60+i*%d,y=VH*.62;somb(x+cx,y+cy,24);cavaleiro(b,c,c[2],%s,d,x,y,0,b)})})()"""%((k+'_v') if v else 'mt_'+k,105,'1' if v else '(i%2?8:2)')); t.foto(); L.append(t.A[-1])
W=Image.new('RGB',(1688,520*len(L)))
for i,x in enumerate(L): W.paste(Image.open(x).convert('RGB').crop((0,190,1688,710)),(0,i*520))
W.resize((W.width*2//3,W.height*2//3),1).save('/tmp/MT.png'); t.fim()
