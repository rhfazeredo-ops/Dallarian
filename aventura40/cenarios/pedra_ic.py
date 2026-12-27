# ícone da Pedra de Retorno: seixo de rio com runa de casa e estrela acesa. Gera ../img/pedras.png (uma célula por pedra)
import os,sys; os.environ['TAM']='600x600'; os.environ['LEVE']='1'; sys.argv=['pedra_ic.py']
from kit import *
import modelos4 as M4
from modelos4 import tom,cor_unica,elip
random.seed(1); chao(lambda x,y,r:((90,120,80),0)); COL.clear()
E_=mat('pdE',(134,142,162)); L=cen._mat0('pdL',(110,226,255)); L2=cen._mat0('pdL2',(232,254,255)); s=Peca(); T=matr('mr_seixo',[(118,126,148),(146,154,174),(176,184,200)],1.6,tipo='liso')
P=[(math.sin(math.pi*i/14),-math.cos(math.pi*i/14)) for i in range(15)]; n=32; v=[(1.28*r*math.cos(k*TAU/n)*(1+.05*math.sin(k*TAU/n*3+1)),-.0+.42*h,1.6+1.06*r*math.sin(k*TAU/n)*(1+.04*math.cos(k*TAU/n*2))) for r,h in P for k in range(n)]; s.add(v,[(i*n+k,(i+1)*n+k,(i+1)*n+(k+1)%n,i*n+(k+1)%n) for i in range(14) for k in range(n)],T)
def y_(a,b): return -.42*math.sqrt(max(0,1-(a/1.28)**2-(b/1.06)**2))-.02
def tr(P,r,m): s.linha([(a,y_(a,b)-r*.3,1.6+b) for a,b in P],r,m,8)
arc=[(math.cos(a)*.72,math.sin(a)*.6) for a in[math.radians(d) for d in range(-35,216,14)]]
for m,r in((L,.105),(L2,.05)):
    tr(arc,r,m); tr([(-.36,-.42),(-.36,.02),(0,.34),(.36,.02),(.36,-.42)],r,m); tr([(-.0,-.42),(0,-.12)],r,m)
for a in(-35,215): c=(math.cos(math.radians(a))*.72,math.sin(math.radians(a))*.6); s.pedra(c[0],y_(*c)-.03,1.6+c[1],(.13,.06,.13),L2,0,2)
s.fecha('seixo',-.5); fecha('pedra_ic',lambda x,y:1,[(110,226,255),(232,254,255)],(0,-3),n=120)
j=json.load(open('pedra_ic.json')); F=Image.open('pedra_ic_frente.png'); p=[p for p in j['pecas'] if p[7]=='seixo'][0]; a=F.crop((p[0],p[1],p[0]+p[4],p[1]+p[5])); a=a.crop(a.getbbox()); q=max(a.size)+8; W=Image.new('RGBA',(q,q)); W.paste(a,((q-a.width)//2,(q-a.height)//2)); W=W.resize((144,144),Image.LANCZOS); W.save('/home/claude/dallarian/aventura/jogo/img/pedras.png'); W.save('/tmp/z.png'); print(q)
