# Plaquinhas dos serviços (a mesma em toda vila): poste com braço e tábua pendurada. Gera placas.png + placas_i.json {nome:[x,w,h,ax,ay]}; e placas_ic.png (emblema quadrado de 40 px para o mapa)
import os,sys; MODO=[a for a in sys.argv[1:] if a in('t','r')]; os.environ['TAM']='1200x600'; os.environ['LEVE']='1'; sys.argv=['placas.py']+MODO
from kit import *
import modelos4 as M4,modelos2 as M2
from modelos4 import tom,cor_unica,elip
random.seed(3); chao(lambda x,y,r:((90,120,80),0)); COL.clear(); BR.clear(); Z=[]
OU=mat('oup',(240,186,76)); OUC=mat('oupc',(255,220,130)); VD=mat('vdp',(222,240,248)); VMP=mat('vmp',(232,58,82)); VML=mat('vmpl',(255,150,160)); FEP=mat('fep',(150,158,182)); FEC=mat('fepc',(206,214,232)); FEE=mat('fepe',(92,96,122)); ROX=mat('roxp',(176,96,236)); ROC=mat('roxpc',(226,180,255)); BRP=mat('brpl',(250,250,252)); ESP=mat('espl',(255,250,236)); CEV=mat('cevp',(240,170,60)); PAO=mat('paop',(226,160,86)); PAC=mat('paopc',(250,204,136)); VEP=mat('vepl',(96,176,84)); MAC=mat('macp',(224,64,56)); CRM=mat('crml',(246,234,206)); AZP=mat('azpl',(70,120,210)); AZC=mat('azplc',(150,196,250)); PRP=mat('prpl',(34,26,40))
FUNDO=dict(pocao=(88,60,96),ferreiro=(66,70,92),artefato=(62,44,104),taverna=(120,66,44),mercado=(58,96,66),estabulo=(134,88,48),grifo=(48,86,140))
def flor_(s,P,y,m): s.add([(a,y,b) for a,b in P],[tuple(range(len(P)))],m)
def emblema(s,k,x,y,z,e=1):   # desenho em relevo na frente da tábua (virado para -y)
    ex=(x-.03*e,z-.02*e,e*.84) if k=='grifo' else (x,z,e); x,z,e=ex; q=lambda a,b,c=0:(x+a*e,y-c*e,z+b*e); C=lambda a,b,r,m,h=.05,n=20,c=0:s.cil(x+a*e,y-c*e,z+b*e,r*e,h*e,m,r*e,n,rx=math.pi/2)
    B=lambda a,b,w,h,m,c=0,d=.06,ry=0:s.cx(x+a*e,y-c*e-d*e/2,z+b*e,w*e,d*e,h*e,m,ry=ry)
    if k=='pocao': C(0,-.07,.215,VD); C(0,-.07,.18,VMP,.05,20,.03); flor_(s,[(x+a*e,z+b*e) for a,b in((-.17,-.02),(.17,-.02),(.15,.05),(-.15,.05))],y-.085*e,VD); C(-.08,-.10,.045,VML,.02,10,.075); C(.06,-.16,.025,VML,.02,8,.075); B(0,.17,.13,.16,VD,.02); B(0,.27,.19,.05,VD,.03); B(0,.32,.11,.08,PAO,.02)
    if k=='ferreiro':
        flor_(s,[(x+a*e,z+b*e) for a,b in((-.31,.03),(.27,.03),(.27,-.07),(.1,-.1),(.1,-.18),(.2,-.24),(.2,-.29),(-.16,-.29),(-.16,-.24),(-.06,-.18),(-.06,-.1),(-.2,-.06))][::-1],y-.05*e,FEP); B(.0,.015,.54,.045,FEC,.04); B(.1,.2,.055,.4,MAD,.06,ry=.75); B(-.05,.27,.23,.13,FEE,.09,.08,ry=.75); B(-.085,.31,.2,.035,FEC,.17,.02,ry=.75)
    if k=='artefato':
        n=14; [B(math.cos(a)*.25,math.sin(a)*.25+.02,.075,.07,OU,.02,ry=-a) for a in[i*math.tau/n for i in range(n)]]; P=[(0,.21),(.15,.06),(.09,-.17),(-.09,-.17),(-.15,.06)]; flor_(s,[(x+a*e,z+b*e+.02) for a,b in P[::-1]],y-.07*e,ROX); flor_(s,[(x+a*e,z+b*e+.02) for a,b in((0,.21),(-.15,.06),(0,.03))],y-.08*e,ROC); flor_(s,[(x+a*e,z+b*e+.02) for a,b in((-.15,.06),(-.09,-.17),(0,.03))],y-.08*e,tom(ROX,1)); flor_(s,[(x+a*e,z+b*e+.02) for a,b in((0,.03),(.09,-.17),(.15,.06))],y-.08*e,tom(ROX,-1)); [flor_(s,[(x+(a+u)*e,z+(b+v)*e) for u,v in((0,.06),(-.018,.0),(0,-.06),(.018,.0))],y-.1*e,ESP) for a,b in((.24,.24),(-.27,-.18))]
    if k=='taverna':
        B(-.04,-.07,.33,.38,CEV,.02,.08); [B(-.15+i*.11,-.07,.035,.34,tom(CEV,-1),.1,.02) for i in range(3)]; B(-.04,-.24,.36,.05,OU,.1,.03); B(-.04,.08,.36,.04,OU,.1,.03); [C(a,b,r,ESP,.08,12,.05) for a,b,r in((-.16,.16,.09),(-.04,.19,.11),(.09,.16,.09))]; s.linha([q(.12,.04,.04),q(.25,.02,.04),q(.26,-.13,.04),q(.12,-.17,.04)],.032*e,OU,6)
    if k=='mercado':
        flor_(s,[(x+a*e,z+b*e) for a,b in((-.27,-.02),(.27,-.02),(.2,-.27),(-.2,-.27))][::-1],y-.05*e,PAO); [B(0,b,.5-.04*i,.025,tom(PAO,-1),.055,.02) for i,b in enumerate((-.09,-.17))]; B(0,-.01,.58,.05,PAC,.06,.03); C(-.13,.09,.1,MAC,.05,14,.03); C(-.16,.12,.03,VML,.02,8,.085); C(.03,.13,.09,VEP,.05,14,.02); C(.17,.08,.095,CEV,.05,14,.03); s.linha([q(-.13,.18,.05),q(-.09,.25,.05)],.014*e,MAE,4)
        with cor_unica(s): [s.add([q(-.02+u,.24+v,.03) for u,v in((0,0),(.05,.03),(.1,.1),(.02,.07))],[(0,1,2,3)],VEP)]
    if k=='estabulo':
        P=[(math.sin(a)*.21,math.cos(a)*.24+.02) for a in[-2.55+i*.51 for i in range(11)]]; s.linha([q(a,b,.05) for a,b in P],.05*e,FEC,8); [C(a,b,.017,PRP,.02,6,.1) for a,b in P[1::2]]; [B(l*.16,-.2,.1,.05,FEC,.03) for l in(-1,1)]
    if k=='grifo':   # asa aberta
        with cor_unica(s): [flor_(s,[(x+(a0)*e,z+b0*e),(x+(a0+L*math.cos(t)-w*math.sin(t))*e,z+(b0+L*math.sin(t)+w*math.cos(t))*e),(x+(a0+(L+.07)*math.cos(t))*e,z+(b0+(L+.07)*math.sin(t))*e),(x+(a0+L*math.cos(t)+w*math.sin(t))*e,z+(b0+L*math.sin(t)-w*math.cos(t))*e)],y-(.05+.004*i)*e,m) for i,(a0,b0,t,L,w,m) in enumerate(((-.2,.14,-.95,.36,.035,AZC),(-.16,.15,-.75,.4,.036,BRP),(-.12,.16,-.55,.42,.036,AZC),(-.08,.17,-.34,.42,.036,BRP),(-.04,.18,-.13,.40,.036,AZC),(-.02,.18,.08,.36,.034,BRP)))]
        s.linha([q(-.26,-.02,.07),q(-.22,.12,.07),q(-.1,.2,.07),q(.08,.24,.07)],.042*e,BRP,7); C(-.25,.0,.06,OU,.05,12,.04)
def placa_(k,x,y):
    s=Peca(); fb=mat('fdp_'+k,FUNDO[k]); s.cil(x-.44,y,0,.13,.14,PED,.1,9).cx(x-.44,y,.98,.12,.12,1.96,MAE).cil(x-.44,y,1.95,.1,.12,OU,.0,6); s.cx(x+.02,y,1.8,1.0,.09,.09,MAE).linha([(x-.42,y-.02,1.45),(x-.12,y-.02,1.76)],.035,MAE,5).cil(x+.54,y,1.8,.05,.06,OU,.05,8,ry=math.pi/2); [s.cil(x+.08+l*.26,y-.02,1.62,.016,.16,FER,.016,5) for l in(-1,1)]
    X=x+.08; z=1.23; y0=y-.04; s.cx(X,y0,z,.84,.07,.84,OU); s.cx(X,y0-.03,z,.76,.05,.76,MAD).cx(X,y0-.05,z,.68,.04,.68,fb); [s.cx(X+a*.38,y0-.05,z+b*.38,.12,.05,.12,OUC) for a in(-1,1) for b in(-1,1)]; emblema(s,k,X,y0-.075,z,1.0); M2.pe(s,x-.44,y,.14,0); s.pedra(x-.3,y-.1,.03,(.08,.06,.05),PED,.3,1); s.fecha('P_'+k,y-.1); Z.append((k,x-.44,y))
def icone_(k,x,y):   # só a tábua, maior, para o mapa
    s=Peca(); fb=mat('fdp_'+k,FUNDO[k]); z=1.3; s.cx(x,y,z,1.0,.08,1.0,OU).cx(x,y-.04,z,.88,.05,.88,fb); emblema(s,k,x,y-.07,z,1.36); s.fecha('I_'+k,y-.1)
K_=list(FUNDO)
for i,k in enumerate(K_): placa_(k,-9+i*3,2.4); icone_(k,-9+i*3,-5.4)
fecha('placas',lambda x,y:1,[(232,58,82),(176,96,236),(240,186,76),(150,196,250),(255,250,236),(96,176,84)],(0,-2),n=150)
if not TESTE:
    j=json.load(open('placas.json')); F=Image.open('placas_frente.png'); O={}; X=0; ims=[]; ic={}
    for sx,sy,x,y,w,h,by,nm in j['pecas']:
        im=F.crop((sx,sy,sx+w,sy+h)); t,n=nm.split('_',1)
        if t=='I': ic[n]=im; continue
        k,cx_,cy_=[q for q in Z if q[0]==n][0]; ims.append(im); O[n]=[X,w,h,round(PX_(cx_)-x),round(PY_(cy_)-y)]; X+=w+2
    H=max(i.height for i in ims); W=Image.new('RGBA',(X,H+62)); X=0
    for i in ims: W.paste(i,(X,0)); X+=i.width+2
    for i,k in enumerate(K_): a=ic[k]; a=a.crop(a.getbbox()); W.paste(a,(i*62,H+2)); O['i_'+k]=[i*62,H+2,a.width,a.height]
    W.save('placas.png'); json.dump(O,open('placas_i.json','w')); print(O,W.size)
