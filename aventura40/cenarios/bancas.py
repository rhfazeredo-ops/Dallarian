# Barraca do vendedor de artefatos simples (uma cor por povo). Gera bancas.png + bancas_i.json
import os,sys; MODO=[a for a in sys.argv[1:] if a in('t','r')]; os.environ['TAM']='1200x960'; sys.argv=['bancas.py']+MODO
from kit import *
random.seed(3); chao(lambda x,y,r:((90,120,80),0)); COL.clear(); BR.clear()
OU=mat('oub',(236,182,76)); OUC=mat('oubc',(255,216,118)); ESC=mat('escb',(40,30,48)); VEL=mat('velb',(96,48,130)); G=[mat('gm%d'%i,c) for i,c in enumerate(((236,70,90),(90,170,250),(110,226,140),(200,120,255),(255,200,90)))]; PRTA=mat('prtb',(200,208,228)); PRG=mat('prgb',(236,216,170))
COR=dict(hum=((62,106,176),(240,232,214)),mar=((54,162,168),(240,232,214)),lua=((84,82,188),(196,206,242)),sol=((206,60,50),(248,206,110)),orc=((150,42,38),(98,62,48)),gel=((70,96,140),(232,240,252)),des=((226,140,60),(246,226,180))); Z=[]
def barr(X,Y,t):
    a,b=[mat('tb%s%d'%(t,i),c) for i,c in enumerate(COR[t])]; s=Peca(); yf=Y-.6; pau=MAE
    for l in(-1,1): s.cx(X+l*1.25,Y+.55,1.25,.13,.13,2.5,pau).cx(X+l*1.25,yf,1.05,.13,.13,2.1,pau).pedra(X+l*1.25,yf,2.15,(.1,.1,.1),OU,.02,1)
    n=10; w=2.8/n
    for k in range(n):   # toldo com babado
        x=X-1.4+k*w; m=(a,b)[k%2]; s.add([(x,Y+.7,2.62),(x+w,Y+.7,2.62),(x+w,yf-.3,2.05),(x,yf-.3,2.05)],[(0,3,2,1)],m).add([(x,yf-.3,2.05),(x+w,yf-.3,2.05),(x+w,yf-.31,1.86),(x+w/2,yf-.31,1.74),(x,yf-.31,1.86)],[(0,4,3,2,1)],m)
    s.linha([(X-1.42,yf-.3,2.06),(X+1.42,yf-.3,2.06)],.045,OU,6)
    # estante de trás, com relíquias
    s.cx(X,Y+.5,.95,2.3,.08,1.9,MAD); [s.cx(X,Y+.4,z,2.3,.26,.07,pau) for z in(.95,1.4)]
    for k in range(6): x=X-.95+k*.38; z=1.43; s.cil(x,Y+.36,z,.07,.06,OU,.07,8).pedra(x,Y+.36,z+.17,(.1,.1,.13),G[k%5],.02,1)
    # balcão de veludo
    s.cx(X,yf+.1,.36,2.4,.6,.72,MAD).cx(X,yf+.1,.75,2.56,.74,.08,VEL).cx(X,yf-.25,.55,2.5,.06,.42,VEL).cx(X,yf-.28,.36,2.5,.05,.05,OU); [s.cx(X+l*1.02,yf-.22,.34,.12,.08,.66,pau) for l in(-1,1)]
    s.pedra(X,yf-.29,.56,(.13,.05,.13),G[3],.02,1).cil(X,yf-.26,.56,.18,.05,OU,.18,10,rx=math.pi/2)
    z=.79; y=yf+.08; s.cil(X-.95,y,z,.13,.05,OU,.1,8).cil(X-.95,y,z+.05,.04,.14,OU,.04,6).cil(X-.95,y,z+.18,.06,.17,OU,.15,10)   # cálice
    s.linha([(X-.55+math.cos(q)*.13,y-.02,z+.16+math.sin(q)*.13) for q in[k*math.tau/10 for k in range(11)]],.035,OUC,6).pedra(X-.55,y-.05,z+.31,(.07,.06,.07),G[0],.02,1)   # anel
    s.cil(X-.12,y,z,.13,.07,OU,.09,8).pedra(X-.12,y,z+.24,(.19,.19,.19),G[1],.02,2)   # orbe
    s.cx(X+.35,y,z+.05,.36,.3,.1,G[0],rz=.2).cx(X+.35,y,z+.12,.32,.27,.05,PRG,rz=.2).cx(X+.35,y,z+.16,.36,.3,.04,VEL,rz=.2).pedra(X+.35,y-.02,z+.2,(.06,.06,.03),OU,.02,1)   # tomo
    s.cil(X+.85,y,z,.06,.3,PRTA,.05,8).cil(X+.85,y,z+.28,.03,.12,OU,.12,6).pedra(X+.85,y,z+.46,(.08,.08,.11),G[2],.02,1)   # cetro
    s.pedra(X+1.02,y-.16,z+.05,(.05,.05,.05),G[4],.02,1)
    for l in(-1,1): s.cx(X+l*1.25,yf-.12,1.5,.2,.2,.28,VID).cx(X+l*1.25,yf-.12,1.67,.27,.27,.07,FER)
    caixote(s,X+1.62,yf+.25,.5,0,.15); s.pedra(X+1.6,yf+.2,.55,(.1,.1,.1),G[3],.02,1); s.fecha('B_'+t,yf-.2); Z.append((t,X,yf-.35))
for (x,y),t in zip([(-7,3.2),(0,3.2),(7,3.2),(-7,-3.4),(0,-3.4),(7,-3.4),(0,-10.6)],['hum','mar','lua','sol','orc','des','gel']): barr(x,y,t)
fecha('bancas',lambda x,y:1,[tuple(int(v) for v in c) for c in((236,70,90),(90,170,250),(110,226,140),(200,120,255),(255,214,110))],(3.5,-6),n=90)
if not TESTE:
    j=json.load(open('bancas.json')); F=Image.open('bancas_frente.png'); O={}; X=0; ims=[]
    for sx,sy,x,y,w,h,by,nm in j['pecas']:
        n,cx_,cy_=[q for q in Z if 'B_'+q[0]==nm][0]; ims.append(F.crop((sx,sy,sx+w,sy+h))); O[n]=[X,w,h,round(PX_(cx_)-x),round(PY_(cy_)-y)]; X+=w+2
    W=Image.new('RGBA',(X,max(i.height for i in ims))); X=0
    for i in ims: W.paste(i,(X,0)); X+=i.width+2
    W.save('bancas.png'); json.dump(O,open('bancas_i.json','w')); print(O,W.size)
