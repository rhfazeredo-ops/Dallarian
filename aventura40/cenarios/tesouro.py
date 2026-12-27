# baús do fim das dungeons (3 modelos, fechado e aberto) e objetos dos segredos -> tesouro.png, tes_i.json (python3 tesouro.py)
import os,sys; os.environ['TAM']='1500x900'; os.environ['LEVE']='1'; sys.argv=['tesouro.py']
from kit import *
import numpy as np
random.seed(9); chao(lambda x,y,r:((190,20,190),0)); COL.clear(); BR.clear()
def M3_(n,c): return [mat('%s%d'%(n,i),tuple(min(255,int(v*k)) for v in c)) for i,k in enumerate((.74,1,1.24))]
def gira(x0,y0,z0,ang):   # coordenada da tampa -> mundo, dobradiça atrás
    c,s=math.cos(ang),math.sin(ang); return lambda x,y,z:(x0+x,y0+y*c-z*s,z0+y*s+z*c)
def bloco(s,T,x0,x1,P,m):   # prisma: perfil P (y,z) de 4 pontos, de x0 a x1
    v=[T(x,y,z) for x in(x0,x1) for y,z in P]; s.add(v,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m)
VEL=M3_('vlt',(164,36,62))
def tampa(s,T,L,R,mw,mo,nerv,gema,chifre=0):
    n=9; K=.86; A=[math.pi*i/n for i in range(n+1)]; P=lambda a,r:(-R-r*math.cos(a)+0*R,r*K*math.sin(a))
    for i in range(n): bloco(s,T,-L/2,L/2,[P(A[i]+.012,R),P(A[i+1]-.012,R),P(A[i+1],R-.09),P(A[i],R-.09)],mw[1+(i%3==1)-(i%4==0)])
    for l in(-1,1): s.add([T(l*(L/2-.05),*P(a,R-.05)) for a in A],[tuple(range(n+1)) if l>0 else tuple(range(n,-1,-1))],mw[0])
    for x,w in nerv:   # cintas douradas com rebites
        for i in range(n): bloco(s,T,x-w/2,x+w/2,[P(A[i],R+.045),P(A[i+1],R+.045),P(A[i+1],R-.02),P(A[i],R-.02)],mo[1+(i in(2,3))-(i>6)])
        for i in(1,3,5,7): s.pedra(*T(x,*P((A[i]+A[i+1])/2,R+.05)),(.032,.032,.032),mo[2],0,1)
    for P_ in([(0,-.02),(-.09,-.02),(-.09,.075),(0,.075)],[(-2*R+.06,-.02),(-2*R-.03,-.02),(-2*R-.03,.075),(-2*R+.06,.075)]): bloco(s,T,-L/2-.03,L/2+.03,P_,mo[1])
    for l in(-1,1): bloco(s,T,min(l*(L/2+.03),l*(L/2-.07)),max(l*(L/2+.03),l*(L/2-.07)),[(-.08,-.02),(-2*R+.05,-.02),(-2*R+.05,.075),(-.08,.075)],mo[1])
    if not gema:   # forro de veludo com costura em losango
        bloco(s,T,-L/2+.06,L/2-.06,[(-.09,.1),(-2*R+.06,.1),(-2*R+.06,.13),(-.09,.13)],VEL[1]); [s.linha([T(-L/2+.08+i*.21,-.1,.09),T(-L/2+.08+i*.21+.21*k,-2*R+.07,.09)],.012,VEL[0],4) for i in range(0,7) for k in(-1,1) if -L/2+.05<-L/2+.08+i*.21+.21*k<L/2-.05]; [s.pedra(*T(-L/2+.185+i*.21,-R,.085),(.026,.026,.02),mo[2],0,1) for i in range(6)]
    if gema: bloco(s,T,-.13,.13,[(-2*R-.03,-.16),(-2*R-.09,-.16),(-2*R-.09,.2),(-2*R-.03,.2)],mo[2])
    if chifre:
        for l in(-1,1): s.linha([T(l*(L/2-.02),-R*1.2,R*.8),T(l*(L/2+.22),-R*1.35,R*1.05),T(l*(L/2+.32),-R*1.5,R*1.5)],.075,mo[2],7); s.linha([T(l*(L/2+.32),-R*1.5,R*1.5),T(l*(L/2+.27),-R*1.6,R*1.85)],.045,mo[2],6)
def bau(nome,x,wood,ouro,gema,ab,extra=0):
    L,D_,H=1.42,.86,.56; R=D_/2; w=M3_('w'+nome[:5],wood); o=M3_('o'+nome[:5],ouro); g=M3_('g'+nome[:5],gema); ESC=mat('tsE',(38,26,38)); s=Peca(); y0=0
    s.cx(x,0,.06,L+.1,D_+.1,.12,o[0]); s.cx(x,0,.13,L+.04,D_+.04,.04,o[2])
    [s.cx(x-L/2+(i+.5)*L/6,-D_/2+.03,.15+H/2-.06,L/6-.018,.08,H-.1,w[1+(i%3==1)-(i%4==0)]) for i in range(6)]; s.cx(x,.05,.1+H/2,L-.04,D_-.1,H-.02,ESC if ab else w[0])
    for l in(-1,1): s.cx(x+l*(L/2-.02),0,.1+H/2,.08,D_,H,w[0]).cx(x+l*(L/2-.05),-D_/2,.1+H/2,.17,.1,H+.02,o[1]).cx(x+l*(L/2-.05),-D_/2-.03,.1+H/2,.09,.06,H-.12,o[2]); [s.pedra(x+l*(L/2-.05),-D_/2-.07,z,(.035,.03,.035),o[0],0,1) for z in(.18,.36,.54)]
    for l in(-1,1): s.pedra(x+l*(L/2-.06),-D_/2-.02,.05,(.15,.14,.1),o[1],.05,2); [s.pedra(x+l*(L/2-.06)+q,-D_/2-.13,.035,(.04,.05,.035),o[2],0,1) for q in(-.07,0,.07)]   # patas
    [s.cx(x,l*(D_/2-.02),.1+H,L+.05,.09,.06,o[1]) for l in(-1,1)]; [s.cx(x+l*(L/2-.02),0,.1+H,.09,D_,.06,o[1]) for l in(-1,1)]; s.cx(x,-D_/2-.06,.12+H,L+.05,.02,.02,o[2])
    # faixa bordada na frente
    for i in range(5): q=x+(i-2)*.2; s.add([(q,-D_/2-.025,.2),(q+.05,-D_/2-.03,.26),(q,-D_/2-.025,.32),(q-.05,-D_/2-.03,.26)],[(0,1,2,3)],o[2]) if abs(i-2)>.5 else None
    ze=.1+H+.03
    if ab:
        # monte de ouro com coisas dentro
        for i in range(120):
            a,b=rs(-L/2+.14,L/2-.14),rs(-D_/2+.12,D_/2-.12); h=.1+H-.03+.2*max(0,1-(a/(L*.55))**2-(b/(D_*.62))**2)+rs(-.02,.02); s.cil(x+a,b,h,.062,.018,(OU3[1],OU3[2],OU3[2],OU3[0])[i%4],None,9,rx=rs(-.5,.5),ry=rs(-.5,.5))
        s.cil(x+.34,-.08,.8,.05,.05,OU3[0],.03,10).cil(x+.34,-.08,.85,.02,.1,OU3[2],.02,8).cil(x+.34,-.08,.94,.05,.14,OU3[1],.1,12); [s.pedra(x+q,v,.84+t,(e,e,e*1.2),m,.05,1) for q,v,t,e,m in((-.3,-.12,0,.075,g[1]),(-.12,-.2,-.03,.06,GEM[0]),(.12,-.16,0,.065,GEM[1]),(-.42,.06,-.02,.055,GEM[2]),(.5,-.1,-.06,.05,g[2]))]
        s.linha([(x-.2+math.cos(t*.42)*.17,-.27+math.sin(t*.42)*.05-t*.004,.8-abs(t-7)*.006) for t in range(15)],.022,PER,5)
        tampa(s,gira(x,D_/2,ze,math.radians(-88)),L,R,w,o,((-L/2+.09,.15),(L/2-.09,.15),(0,.13)),0,extra)
    else:
        tampa(s,gira(x,D_/2,ze,0),L,R,w,o,((-L/2+.09,.15),(L/2-.09,.15)),1,extra)
        yy=-D_/2-.09; s.cx(x,yy,.52,.3,.08,.34,o[1]).cx(x,yy-.04,.52,.22,.04,.26,o[0]); s.pedra(x,yy-.08,.62,(.1,.06,.1),g[1],.0,2).pedra(x-.025,yy-.125,.63,(.028,.015,.03),mat('tsB',(255,250,240)),0,1); s.cil(x,yy-.05,.46,.03,.03,ESC,.03,8,rx=math.pi/2).cx(x,yy-.07,.42,.025,.02,.07,ESC)
        s.pedra(x,-D_*.52,1.02,(.1,.06,.1),g[1],0,2).pedra(x-.03,-D_*.52-.055,1.05,(.03,.015,.03),mat('tsB',(255,250,240)),0,1)
    for l in(-1,1): s.linha([(x+l*(L/2+.04),-.16,.46),(x+l*(L/2+.1),-.14,.34),(x+l*(L/2+.1),.14,.34),(x+l*(L/2+.04),.16,.46)],.03,o[1],6)
    s.fecha(nome,-.46)
OU3=M3_('moe',(240,188,70)); GEM=[mat('ge%d'%i,c) for i,c in enumerate(((70,190,240),(120,226,120),(190,120,250)))]; PER=mat('per',(246,240,250))
X=-11.5; CX={}
for n,wd,ou,ge,ex in(('bau_n',(136,82,48),(238,184,74),(232,58,72),0),('bau_d',(58,84,140),(196,212,244),(96,214,255),0),('bau_r',(78,40,62),(236,170,62),(196,92,255),1)):
    for ab in(0,1): CX[n+str(ab)]=X; bau(n+str(ab),X,wd,ou,ge,ab,ex); X+=2.6
# ---- segredos
random.seed(4); Y=-4.6
LIMO=[mat('lim%d'%i,c) for i,c in enumerate(((70,118,58),(98,150,70),(130,182,84)))]; TER=M3_('ter',(126,90,62)); PAP=M3_('pap',(238,222,184)); RUNA=mat('runa',(110,226,255)); FITA=mat('fita',(214,52,62)); LAJ=M3_('laj',(150,152,172)); VER=M3_('vdg',(74,168,146)); ROL=mat('rol2',(182,130,84))
def tufo(s,x,y,n=4,e=1): [s.linha([(x+q,y,0),(x+q*1.5,y-.02,.1*e),(x+q*2.4,y-.03,.17*e)],.018,LIMO[i%3],4) for i,q in enumerate([(k-(n-1)/2)*.05 for k in range(n)])]
def fch(s,n,x,by): CX[n]=x; s.fecha(n,by)
x=-9; s=Peca()   # garrafa deitada na areia, com carta, fita e estrela-do-mar
for i,(a,b,rx,ry,h) in enumerate(((0,.02,.62,.26,.1),(-.3,-.06,.3,.16,.09),(.34,-.03,.3,.15,.08))): s.pedra(x+a,Y+b,.02,(rx,ry,h),mat('are%d'%i,((224,196,140),(208,176,120),(236,212,160))[i]),.12,3)
s.linha([(x-.36,Y-.02,.2),(x+.12,Y-.05,.27)],.19,VER[1],14); s.linha([(x-.46,Y-.015,.185),(x-.36,Y-.02,.2)],.16,VER[0],14); s.linha([(x+.12,Y-.05,.27),(x+.24,Y-.055,.29)],.13,VER[1],12); s.linha([(x+.24,Y-.055,.29),(x+.44,Y-.065,.32)],.07,VER[1],10); s.linha([(x+.41,Y-.065,.315),(x+.47,Y-.067,.325)],.092,VER[2],10); s.linha([(x+.46,Y-.067,.325),(x+.56,Y-.07,.34)],.062,ROL,8)
s.linha([(x-.3,Y-.19,.27),(x+.06,Y-.215,.32)],.075,PAP[2],10); s.linha([(x-.14,Y-.2,.294),(x-.09,Y-.204,.301)],.092,FITA,10); s.linha([(x-.34,Y-.12,.37),(x+.08,Y-.16,.43)],.022,mat('brv',(226,255,246)),5)
[s.linha([(x-.44,Y-.27,.07),(x-.44+math.cos(a)*.13,Y-.27+math.sin(a)*.11,.05)],.04,mat('estm',(244,128,92)),6) for a in[k*TAU/5+.3 for k in range(5)]]; s.pedra(x+.36,Y-.24,.08,(.09,.07,.06),mat('conc',(250,220,214)),.05,2); fch(s,'garrafa',x,Y-.3)
x=-5.5; s=Peca()   # caixinha de joias entreaberta, com limo e brilho saindo
w=M3_('vel',(74,72,168)); o=OU3; s.cx(x,Y,.05,.92,.62,.1,o[0]).cx(x,Y,.24,.84,.54,.34,w[1]); [s.cx(x+l*.4,Y-.25,.24,.1,.1,.38,o[1]) for l in(-1,1)]; [s.cx(x+l*.4,Y+.25,.24,.1,.1,.38,o[0]) for l in(-1,1)]; s.cx(x,Y,.42,.9,.6,.05,o[1]).cx(x,Y-.05,.44,.76,.44,.03,mat('luzc',(255,240,160)))
for k in range(5): q=x+(k-2)*.13; k!=2 and s.add([(q,Y-.275,.14),(q+.045,Y-.28,.22),(q,Y-.275,.3),(q-.045,Y-.28,.22)],[(0,1,2,3)],o[2])
s.cil(x,Y-.29,.23,.09,.03,o[2],.09,12,rx=math.pi/2).pedra(x,Y-.33,.23,(.055,.03,.055),FITA,0,2)
T=gira(x,Y+.29,.46,math.radians(-34)); [bloco(s,T,-.45,.45,q,o[1]) for q in([(0,0),(-.08,0),(-.08,.07),(0,.07)],[(-.52,0),(-.6,0),(-.6,.07),(-.52,.07)])]; [bloco(s,T,min(l*.45,l*.37),max(l*.45,l*.37),[(-.07,0),(-.53,0),(-.53,.07),(-.07,.07)],o[1]) for l in(-1,1)]; bloco(s,T,-.38,.38,[(-.07,.04),(-.53,.04),(-.53,.07),(-.07,.07)],VEL[1]); bloco(s,T,-.41,.41,[(-.03,.07),(-.57,.07),(-.47,.2),(-.13,.2)],w[1]); bloco(s,T,-.06,.06,[(-.01,.075),(-.59,.075),(-.48,.23),(-.12,.23)],o[2]); s.pedra(*T(0,-.3,.25),(.08,.08,.05),GEM[0],0,2)
[s.pedra(x+a,Y+b,c,(.09,.06,.04),LIMO[i%3],.2,1) for i,(a,b,c) in enumerate(((-.42,-.24,.44),(.38,-.27,.1),(-.3,-.3,.04)))]; tufo(s,x+.55,Y-.18,5); tufo(s,x-.55,Y-.2,4,1.2); s.linha([(x-.2+t*.035,Y-.3-.02*math.sin(t),.44-.012*t*t*.4) for t in range(7)],.02,PER,5); fch(s,'caixa',x,Y-.32)
x=-2; s=Peca()   # laje em pé com runas acesas, hera e flor
s.pedra(x,Y,.03,(.62,.32,.09),TER[1],.15,2); P=[(-.36,.0),(.36,0),(.39,.5),(.3,.86),(.06,1.0),(-.22,.95),(-.38,.62)]; n=len(P)
def lam(P,y0,y1,m): v=[(x+a,Y+y0+z*.1,z) for a,z in P]+[(x+a,Y+y1+z*.1,z) for a,z in P]; k=len(P); s.add(v,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)],m)
lam(P,-.12,.12,LAJ[1]); lam([(a*.82,.09+z*.84) for a,z in P],-.145,-.11,LAJ[0]); f=lambda a,z:(x+a,Y-.165+z*.1,z)
for L_ in([(-.02,.82),(.1,.68),(-.02,.54),(-.14,.68),(-.02,.82)],[(-.02,.62),(-.02,.74)],[(-.2,.44),(-.1,.3),(-.2,.16)],[(-.1,.3),(-.26,.3)],[(.06,.44),(.06,.16)],[(.06,.36),(.18,.44)],[(.06,.26),(.18,.16)]): s.linha([f(*p) for p in L_],.026,RUNA,5)
s.linha([(x+.4,Y-.1,0),(x+.36,Y-.1,.3),(x+.4,Y-.04,.55),(x+.26,Y-.06,.8)],.025,LIMO[0],5); [s.pedra(x+a,Y-.13,z,(.08,.04,.06),LIMO[i%3],.1,1) for i,(a,z) in enumerate(((.4,.2),(.33,.36),(.43,.5),(.36,.66),(.24,.82),(.3,.1)))]; [s.pedra(x+a,Y-.2,.05,(.1,.08,.07),LAJ[i%3],.2,1) for i,a in enumerate((-.48,-.3,.5))]; tufo(s,x-.5,Y-.16,5,1.2); fch(s,'laje',x,Y-.24)
x=1.5; s=Peca()   # flor de luz
s.linha([(x,Y,0),(x+.05,Y,.25),(x,Y-.02,.52)],.045,LIMO[1],7); C0,C1=M3_('pt',(112,140,250)),M3_('pi',(196,170,255))
for n_,r,zz,ms,ph in((7,.36,.56,C0,0),(6,.25,.62,C1,.4)):
    for k in range(n_):
        a=k*TAU/n_+ph; c,q=math.cos(a),math.sin(a); u,v=-q,c; s.add([(x+c*.05,Y-.03+q*.05,zz),(x+c*r*.6+u*r*.3,Y-.03+(q*r*.6+v*r*.3)*.9,zz+.1),(x+c*r,Y-.03+q*r*.9,zz+.04),(x+c*r*.6-u*r*.3,Y-.03+(q*r*.6-v*r*.3)*.9,zz+.1),(x+c*r*.55,Y-.03+q*r*.5,zz+.03)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],ms[1+(k%2)])
s.pedra(x,Y-.04,.68,(.085,.085,.07),mat('mio',(255,226,110)),0,2); [s.linha([(x,Y-.04,.7),(x+math.cos(a)*.12,Y-.04+math.sin(a)*.1,.84)],.012,OU3[2],4).pedra(x+math.cos(a)*.12,Y-.04+math.sin(a)*.1,.85,(.025,.025,.025),mat('pol',(255,250,214)),0,1) for a in[k*TAU/6 for k in range(6)]]
for l,h in((-1,.2),(1,.16)): s.add([(x,Y,.05),(x+l*.2,Y-.12,h+.06),(x+l*.48,Y-.14,h),(x+l*.24,Y+.02,h+.1)],[(0,1,2,3)],LIMO[2]).add([(x,Y,.02),(x+l*.16,Y+.12,h),(x+l*.38,Y+.2,h-.03),(x+l*.2,Y+.2,h+.05)],[(0,1,2,3)],LIMO[0])
s.linha([(x+.02,Y,.1),(x+.26,Y-.05,.34)],.025,LIMO[1],5); s.pedra(x+.28,Y-.05,.4,(.06,.06,.09),C0[2],0,2); tufo(s,x-.24,Y-.18,4); fch(s,'flor',x,Y-.2)
def monte(s,cx,cy,R,H,ms):
    s.pedra(cx,cy,0,(R,R*.72,H),ms[1],.16,3); [s.pedra(cx+math.cos(a)*R*rs(.5,1.05),cy+math.sin(a)*R*.7*rs(.5,1.05),rs(0,.06)+H*.2,(rs(.05,.11),rs(.05,.09),rs(.04,.08)),ms[i%3],.25,1) for i,a in enumerate([k*.7 for k in range(16)])]
x=5; s=Peca(); monte(s,x,Y,.62,.34,TER)   # monte de terra com pá e a quina de um baú aparecendo
s.cx(x-.16,Y-.27,.32,.5,.32,.3,M3_('cxv',(150,58,50))[1],rx=.2,rz=.25); [s.cx(x-.16+q*.19,Y-.275+q*.05,.325,.08,.36,.34,OU3[1],rx=.2,rz=.25) for q in(-1,1)]; s.cx(x-.12,Y-.45,.33,.13,.06,.15,OU3[2],rx=.2,rz=.25)
[s.cil(x+a,Y+b,c,.055,.02,OU3[i%3],None,9,rx=.4) for i,(a,b,c) in enumerate(((.16,-.36,.14),(.26,-.3,.17),(.06,-.44,.06),(.34,-.4,.05),(-.44,-.36,.07)))]
s.linha([(x+.34,Y+.02,.22),(x+.5,Y+.08,1.02)],.038,MAD,7).linha([(x+.4,Y+.05,1.06),(x+.62,Y+.1,1.0)],.04,MAE,7); s.add([(x+.22,Y-.03,.34),(x+.42,Y-.02,.38),(x+.4,Y-.04,.12),(x+.3,Y-.05,.04),(x+.2,Y-.04,.1)],[(0,1,2,3,4)],mat('pa',(176,186,210))); tufo(s,x-.66,Y-.12,4,1.2); fch(s,'monte',x,Y-.42)
fecha('tesouro',lambda x,y:1,[(110,226,255),(255,226,110),(232,58,72),(196,92,255),(96,214,255),(214,52,62),(240,188,70)],(0,-3),n=220)
j=json.load(open('tesouro.json')); F=Image.open('tesouro_frente.png'); O={}; X=0; ims=[]
for p in j['pecas']:
    sx,sy,x,y,w,h,by,nm=p; cy=0 if nm.startswith('bau') else Y; im=np.array(F.crop((sx,sy,sx+w,sy+h)).convert('RGBA')).astype(int); im[(im[...,0]>im[...,1]*2.2+6)&(im[...,2]>im[...,1]*2.2+6)&(abs(im[...,0]-im[...,2])<38),3]=0; ims.append(Image.fromarray(im.astype('uint8'))); O[nm]=[X,w,h,round(PX_(CX[nm])-x),round(PY_(cy)-y)]; X+=w+2
W=Image.new('RGBA',(X,max(i.height for i in ims))); X=0
for i in ims: W.paste(i,(X,0)); X+=i.width+2
W.save('tesouro.png'); json.dump(O,open('tes_i.json','w')); print('OK',O)
