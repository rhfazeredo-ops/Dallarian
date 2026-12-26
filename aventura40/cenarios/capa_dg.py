"""Capa do menu para dungeon nova: chão e peças do mapa com o chefe em destaque. python3 capa_dg.py"""
from PIL import Image,ImageFilter,ImageDraw
import json
def capa(dg,ch,cxy,mobs,L=552):
    j=json.load(open(dg+'.json')); F=Image.open(dg+'_fundo.png').convert('RGB'); R=Image.open(dg+'_frente.png').convert('RGBA'); C=json.loads(open('cores.js').read().split(',CEL=')[1].split(',SOL=')[0]); V=[(p[6],R.crop((p[0],p[1],p[0]+p[4],p[1]+p[5])),p[2],p[3]) for p in j['pecas']]
    def sp(n,q,d,x,y,k): s,_,pe=C[n]; i=Image.open(n+'.png').convert('RGBA').crop((q*s,d*s,q*s+s,d*s+s)).resize((int(s*k),)*2,0); return(y,i,int(x-s*k/2),int(y-pe*k))
    x,y=cxy; V+=[sp(n,q,d,x+a,y+b,1) for n,q,d,a,b in mobs]+[sp(*ch,x,y,1)]
    for _,i,a,b in sorted(V,key=lambda v:v[0]): F.paste(i,(a,b),i)
    h=int(L*465/828); I=F.crop((x-L//2,y-int(h*.76),x-L//2+L,y-int(h*.76)+h)).resize((828,465),0); m=Image.new('L',I.size,0); ImageDraw.Draw(m).ellipse((-90,-70,918,535),fill=255); I=Image.composite(I,I.point(lambda v:int(v*.35)),m.filter(ImageFilter.GaussianBlur(70))); I.save(f'/home/claude/dallarian/aventura/jogo/img/dg/{dg}.jpg',quality=88); return I
import sys
if 'frota' in sys.argv: capa('dg_frota',('ch_morwenna_h',2,0),(1350,470),[('afogado',7,1,-170,20),('arpoeiro',7,7,190,10),('lamento',0,1,-250,-70),('afogado',2,7,270,-60)]).save('/tmp/v.png')
if 'urso' in sys.argv: capa('dg_urso',('ch_ulfgrim_h',3,0),(1350,500),[('skarnf',7,1,-175,30),('ursop',7,7,180,30),('skarnx',7,1,-120,-70),('skarnf',2,7,130,-80)]).save('/tmp/v.png')

if 'oficina' in sys.argv: capa('dg_oficina',('ch_remendo_h',3,0),(1350,420),[('pernalta',7,1,-180,30),('caoret',7,7,185,40),('aprendiz',7,1,-130,-80),('aprendiz',2,7,140,-70)]).save('/tmp/v.png')

if 'ninho' in sys.argv: capa('dg_ninho',('ch_vyrmira_h',3,0),(1350,470),[('verme',7,1,-190,50),('ovado',7,7,190,60),('ovado',7,7,150,90),('couraca',7,1,-200,-60)],620).save('/tmp/v.png')
if 'cripta' in sys.argv: capa('dg_cripta',('ch_isaldra_h',2,0),(1350,470),[('valete',7,1,-170,40),('bobo',7,7,170,45),('estatuav',0,1,-120,-70),('estatuav',0,7,125,-70)]).save('/tmp/v.png')
if 'portao' in sys.argv: capa('dg_portao',('ch_aldric',7,1),(1350,470),[('muralha',7,1,-165,40),('muralha',7,7,165,40),('mastim',7,1,-215,-55),('besteira',0,7,205,-70)]).save('/tmp/v.png')
if 'semaurora' in sys.argv: capa('dg_topo',('ch_vharen3_h',4,0),(1188,560),[('guardareal',7,1,-215,60),('guardareal',7,7,215,60)],700).save('/tmp/v.png')
if 'covil' in sys.argv: capa('dg_covil',('ch_nyxaros',7,0),(1728,760),[('rd_x',0,0,0,0)][:0],700).save('/tmp/v.png')
