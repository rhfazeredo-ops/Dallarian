"""Cidade Real de Aldren, a capital (31/dez/2026): cidade murada de verdade, 104 x 168 unidades (177 x 285 m).
Sul: ponte sobre o rio e portão grande | Bairro do Comércio | praça do Rei no centro | canal | Bairro da Catedral (oeste), palácio (fundo), Bairro Militar (leste).
EXTRAI=J python3 cidade.py -> n3/orig/cidade.json (lugares) ; depois tirados.cjs, EXTRAI=3, monta.py. Não usa anel.py."""
import os; os.environ['TAM']='5616x5832'; os.environ['CENTRO']='0'; os.environ['RAIO']='.2'; [os.environ.pop(k,0) for k in('ANEL','ANEL_N')]
from kit import *
import kit,cen,modelos4 as M4,modelos2 as M2
from modelos5 import banner,janela_arco,porta_arco,arc,raios
from modelos3 import cone_telhas
random.seed(21); V3=Vector; R0=random.Random(5)
OURO=mat('ouro',(240,186,76)); BAN=mat('ban',(40,78,176)); BANV=mat('banv',(168,44,48)); BANB=mat('banb',(236,232,220)); BRA=matr('bra',[(164,166,184),(182,184,200),(198,200,212)],.8); BR2=matr('br2',[(138,142,162),(156,160,178),(174,178,194)],1.4); AGM=mat('agm',(108,200,226)); VIT=mat('vit',(96,190,240)); VIR=mat('vir',(236,110,120)); VIA=mat('via',(250,208,96)); VERDE=matr('ver',[(66,120,58),(90,152,66),(130,188,80)],3)
CR=mat('crm',(246,240,226)); VRM=mat('vrm',(206,70,70)); AZC=mat('azc',(74,122,192)); VRD=mat('vrd',(86,152,92)); LJA=mat('lja',(232,146,68))
XM,YM=52,84; MX,MS,MN=44,-58,62; CH=10; YP=-20; RP=12.5; YC=4   # borda do mapa; muralha; chanfro; praça; canal
AV=[[(0,-90),(0,28)],[(-60,YP),(60,YP)]]; RU=[[(28,YP),(28,90)],[(-28,YP),(-28,16)]]; BE=[[(-37,-50),(37,-50)],[(-39.5,-38),(39.5,-38)],[(-20,-50),(-20,YP)],[(20,-50),(20,YP)],[(-39.5,-38),(-39.5,YP)],[(39.5,-38),(39.5,YP)],[(-40,-.6),(40,-.6)],[(-40,9),(40,9)],[(28,43),(40,43)],[(-28,43),(-40,43)],[(-28,43),(-28,53),(-8,57),(8,57),(28,53)]]
QUA=[(-39,14,-17,28),(-12,16,12,34)]; TRE=(31,20,38.5,32.5)   # largo da catedral, esplanada do palácio, pátio de treino
def cid(x,y):
    d=min(min(dist(P,x,y) for P in AV)-3.5,min(dist(P,x,y) for P in RU)-2.3,min(dist(P,x,y) for P in BE)-1.7,math.hypot(x,y-YP)-RP)
    for a,b,c,e in QUA: d=min(d,max(a-x,x-c,b-y,y-e))
    return d
def dentro(x,y,m=0):
    x=abs(x); return x<MX-m and MS+m<y<MN-m and x+abs(y-(MS+MN)/2)<MX+(MN-MS)/2-CH-m*1.4
rio=lambda x:-68.5+1.2*math.sin(x*.09+.5)+.5*math.sin(x*.23)
def agua(x,y,m=0): return abs(y-rio(x))<3.1-m or abs(y-YC)<2.0-m and abs(x)<MX+1 or abs(x)>MX and abs(y-YC-1.0*math.sin((abs(x)-MX)*.35))<2.2-m
G=[(62,116,60),(82,142,64),(108,166,70),(134,186,80)]; T=[(142,106,70),(172,132,86),(198,160,106)]; CA=[(150,146,146),(166,160,156),(182,176,168),(138,136,142)]; CP=[(170,162,154),(184,176,164),(198,190,176),(160,152,148)]
def f(x,y,r):
    if agua(x,y): w=fbm(x*.6,y*1.6,1.2,8); return ((58,134,176) if w<.2 else (92,170,200)),-.5
    n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; de=dentro(x,y)
    if de:
        d=cid(x,y); a,b,c,e=TRE; t=max(a-x,x-c,b-y,y-e)+n*.6
        if t<0: return T[0 if n<-.2 else 1 if n<.22 else 2],0
        if d<0 or abs(abs(y-YC)-2.6)<.8:
            q=CP if math.hypot(x,y-YP)<RP or any(a<x<c and b<y<e for a,b,c,e in QUA) else CA; h=int(r*97); return q[0 if h<30 else 1 if h<62 else 2 if h<86 else 3],0
    else:
        d=min(abs(x)-2.6 if y<MS+1 else 9,abs(y-YP+.8*math.sin(abs(x)*.4)*(abs(x)>47))-2.4 if abs(x)>MX-1 else 9,abs(x-28-.9*math.sin((y-MN)*.25))-2.2 if y>MN-1 else 9)+n*.7
        if d<0: return T[0 if d>-.3 or n<-.2 else 1 if n<.22 else 2],-.03
        if abs(y-rio(x))<3.6: return (150,140,120),-.2
    return G[max(0,min(3,int((n+.55)*3.3+(r-.5)*.25)))],.03
chao(f)
# ---- repetir peça pronta em outro lugar (mesma arte: pesa uma vez só)
CLO={}
def rep(ch,fn,x,y):
    if ch not in CLO:
        n0=set(o.name for o in cen.sc.objects); a=len(cen.OC),len(cen.COL),len(cen.PORTAS),len(cen.BR); fn(x,y); oc={o.name:v for o,v in cen.OC[a[0]:]}
        CLO[ch]=(x,y,[(o,oc.get(o.name)) for o in cen.sc.objects if o.name not in n0],cen.COL[a[1]:],cen.PORTAS[a[2]:],cen.BR[a[3]:]); return
    x0,y0,O,C,P,B=CLO[ch]; dx,dy=x-x0,y-y0
    for o,v in O:
        q=o.copy(); q.matrix_world=Matrix.Translation((dx,dy,0))@o.matrix_world; cen.sc.collection.objects.link(q); v is not None and cen.OC.append((q,v+dy))
    cen.COL.extend(['c',k[1]+dx,k[2]+dy,k[3]] if k[0]=='c' else ['r',k[1]+dx,k[2]+dy,k[3]+dx,k[4]+dy] for k in C); cen.PORTAS.extend((p[0]+dx,p[1]+dy,*p[2:]) for p in P); cen.BR.extend((b[0]+dx,b[1]+dy,*b[2:]) for b in B)
# ---- muralha
HM=3.8
def ameias(s,x,y,z,L,v=0,esp=.55):
    for k in range(int(L/.9)):
        for q in(-esp,esp): t=-L/2+.45+k*.9; s.cx(x+(q if v else t),y+(t if v else q),z+.28,.24 if v else .5,.5 if v else .24,.58,BR2)
def muro_(x,y,L=5.0,h=HM,nome='muralha'):
    s=Peca().cx(x,y,h/2,L,1.4,h,BR2).cx(x,y,.22,L,1.7,.44,PED).cx(x,y-.74,h-.12,L,.14,.22,PED).cx(x,y-.74,h*.62,L,.1,.12,PED)
    for z in range(5):
        for k in range(int(L/1.25)): R0.random()<.42 and s.cx(x-L/2+.6+k*1.25+(z%2)*.5-.1,y-.73,.7+z*.52,.96,.06,.40,BRA)
    for l in(-1,1): s.cx(x+l*L*.25,y-.82,h*.42,.5,.3,h*.84,BR2).cx(x+l*L*.25,y-.86,h*.86,.62,.4,.16,PED)
    ameias(s,x,y,h,L); s.fecha(nome,y-.7,['r',x-L/2,y-.8,x+L/2,y+.7])
def murov_(x,y,L=5.0,h=HM):
    s=Peca().cx(x,y,h/2,1.4,L,h,BR2).cx(x,y,h+.02,1.0,L,.06,PED2); ameias(s,x,y,h,L,1); s.fecha('muralhav',y-L/2,['r',x-.8,y-L/2,x+.8,y+L/2])
def murod_(x,y,l,L=2.6,h=HM):   # trecho em diagonal
    rz=l*math.pi/4; ca,sa=math.cos(rz),math.sin(rz); s=Peca().cx(x,y,h/2,L,1.4,h,BR2,rz=rz).cx(x,y,.22,L,1.7,.44,PED,rz=rz)
    for k in range(int(L/.86)):
        for q in(-.55,.55): t=-L/2+.45+k*.86; s.cx(x+t*ca-q*sa,y+t*sa+q*ca,h+.28,.5,.24,.58,BR2,rz=rz)
    s.fecha('muralha',y-1.3,[['c',x+t*ca,y+t*sa,.85] for t in(-.9,0,.9)])
def torre(x,y,r=1.5,h=5,cor=None,ban=0,nome='torre',tel=1,z0=0,col=1,bm=None):
    s=Peca(); bm=bm or BAN; z0 or s.cil(x,y,0,r*1.14,.6,PED,r*1.06,18); s.cil(x,y,z0,r,h-z0,BRA,r*.95,18).cil(x,y,z0+(h-z0)*.5,r*1.03,.2,PED,None,18).cil(x,y,h-.35,r*.98,.4,BR2,r*1.2,18).cil(x,y,h,r*1.2,.45,BR2,r*1.2,18)
    n=max(9,int(r*7))
    for k in range(n): a=k*math.tau/n; s.cx(x+math.cos(a)*r*1.12,y+math.sin(a)*r*1.12,h+.72,.42,.36,.5,BR2,rz=a+math.pi/2)
    if tel:
        T_=cor or AZ; H=r*2.3; s.cil(x,y,h+.45,r*1.02,.7,BRA,r*1.0,18); zt=h+1.1
        for k in range(6): q=r*1.26*(1-k/6.3); s.cil(x,y,zt-.02+k*H/6.3,q*.97,H/6,M4.tom(T_[0],-2),max(.02,q*.97-r*.2),18)
        with M4.quieto(int(abs(x*7+y))): cone_telhas(s,x,y,zt,r*1.32,H,T_,8,1.05)
        s.cil(x,y,zt+H-.1,.1,.9,OURO,.02,6).pedra(x,y,zt+H+.05,(.15,.15,.15),OURO,0,2).add([(x+.02,y-.02,zt+H+1.15),(x+.95,y-.05,zt+H+.92),(x+.02,y-.02,zt+H+.62)],[(0,2,1)],bm).linha([(x,y,zt+H+.5),(x,y,zt+H+1.2)],.03,OURO,5)
    for z in(z0+(h-z0)*.30,z0+(h-z0)*.74): janela_arco(s,x,y-r*.97,z,.34,.95,PED,VID,0)
    ban and banner(s,x,y-r*1.10,z0+(h-z0)*.66,r*.62,2.1,bm,OURO,'s'); s.fecha(nome,y-r*.9,['c',x,y,r*1.12] if col else None)
def reta(a,b,y): n=math.ceil((b-a)/5-.05); [rep('m',muro_,a+2.5+k*(b-a-5)/max(1,n-1),y+.004*(k%2)) for k in range(n)]   # sempre o mesmo pano de 5 u: a sobra fica por trás das torres
def retav(x,a,b): n=math.ceil((b-a)/5-.05); [rep('v',murov_,x,a+2.5+k*(b-a-5)/max(1,n-1)) for k in range(n)]
TG=lambda x,y:rep('tg',lambda X,Y:torre(X,Y,2.1,6.6,ban=1),x,y); TM=lambda x,y:rep('tm',lambda X,Y:torre(X,Y,1.55,5.4),x,y)
def portao(x,y,w,h=5.6,bm=None):   # casa do portão: arco com grade erguida, brasão e passadiço coberto
    bm=bm or BAN; s=Peca().cx(x,y,h-.9,w+.8,2.0,2.0,BR2).cx(x,y-1.02,h-1.75,w+.4,.12,.26,OURO).cx(x,y-1.02,h+.0,w+.8,.14,.2,PED); H=h-1.9
    for l in(-1,1): s.cx(x+l*(w/2+.05),y,H/2,.5,1.9,H,BR2); [s.cx(x+l*(w/2-.02),y-.98,.3+k*.52,.42 if k%2 else .56,.12,.44,BRA) for k in range(int(H/.52))]
    ameias(s,x,y,h+.1,w+.8,0,.85); [s.cx(x-w/2+.4+k*(w-.8)/max(1,int(w/.62)),y-.5,H-.25,.1,.1,.9,FER) for k in range(int(w/.62)+1)]; s.cx(x,y-.5,H+.02,w-.3,.08,.1,FER)
    s.cil(x,y-1.0,h-.75,.68,.12,OURO,.68,24,rx=math.pi/2).cil(x,y-1.1,h-.75,.56,.10,bm,.56,24,rx=math.pi/2); raios(s,x,y-1.26,h-.75,.40,OURO,10); [banner(s,x+l*w*.32,y-1.08,h-.15,.7,1.5,bm,OURO) for l in(-1,1)]; s.fecha('arco',y-1.0)
# sul: portão grande entre duas torres largas
rep('pt',lambda X,Y:torre(X,Y,2.4,7.6,ban=1),-6.6,MS); rep('pt',None,6.6,MS); portao(0,MS,8.4,6.4)
reta(-MX+CH,-8.6,MS); reta(8.6,MX-CH,MS); [TM(x,MS-.1) for x in(-21.5,21.5)]
# norte
TG(23.8,MN); portao(28,MN,4.9,5.4); reta(-MX+CH,22.1,MN); [TM(x,MN) for x in(-16,-2,12)]
for l in(-1,1):   # lados, com portão na avenida e a grade por onde o canal passa
    X=l*MX; retav(X,MS+CH,YP-6.6); retav(X,YP+6.6,YC-3.4); retav(X,YC+3.4,MN-CH); [rep('tb',lambda X,Y:torre(X,Y,1.7,3.6,tel=0),X,YP+q) for q in(-5.2,5.2)]; [TM(X,YC+q) for q in(-3.0,3.0)]
    s=Peca().cx(X,YC,HM-.4,1.4,4.0,.8,BR2); ameias(s,X,YC,HM,4.0,1); [s.cil(X-.5,YC-1.7+k*.42,-.6,.05,HM,FER,.05,6) for k in range(9)]; s.fecha('muralhav',YC-2.0); COL.append(['r',X-.8,YC-2.4,X+.8,YC+2.4])
    for sy,yb,yt in((-1,MS,MS+CH),(1,MN-CH,MN)):
        for k in range(5): t=(k+.5)/5; a,b=X-l*CH*(1-t),(MS+CH*t if sy<0 else MN-CH*t); rep(('d',l*-sy),lambda u,v,q=l*-sy:murod_(u,v,q,2.95),a,b)
        TG(X,MS+CH if sy<0 else MN-CH); TG(33.0 if sy>0 and l>0 else X-l*CH,MS if sy<0 else MN)
# ---- casas (a porta decide o serviço: as com nome vêm primeiro)
kc=kit.casa
def C(x,y,w,d,h,p,t,nm='casa',**k): kc(x,y,w,d,h,p,t,rot=nm,**k)
YA=YP+5.9   # fileira da avenida
C(17.6,YA,4.6,3.0,2.1,-.7,AZ); C(23.0,YA,4.6,3.0,2.1,.7,AZ); C(-34.4,-34.3,4.4,3.0,2.1,-.7,AZ); C(-25.4,-46.3,4.4,3.0,2.1,.7,VERM)   # casa0 livre, casa1 Ysabel, casa2 Orivaldo, casa3 Tobias
C(-17.8,YA,5.2,3.2,3.2,-1.1,AZ,'taverna'); C(33.4,YA,5.0,3.2,3.2,1.2,VERM,'banco'); C(-23.4,YA,4.6,3.0,2.1,0,VERM,'ferraria'); C(-34.0,YA,5.0,3.2,3.2,0,AZ,'armazem')
ARQ=[(4.4,3.0,2.1,.7,AZ),(4.8,3.2,3.3,-1.0,VERM),(4.4,3.0,2.1,-.7,VERM),(4.8,3.2,3.3,1.0,AZ),(4.6,3.0,3.0,0,TELS_:=M2.TELS['marrom']),(4.4,3.0,2.1,.0,M2.TELS['palha']),(4.6,3.2,3.3,.9,M2.TELS['laranja']),(4.4,3.0,2.9,-.8,M2.TELS['ardosia'])]
def casab(x,y,k):
    k={5:0,6:3,7:2}.get(k,k); w,d,h,p,t=ARQ[k]; rep(('casa',k),lambda X,Y:C(X,Y,w,d,h,p,t),x,y)
for x,k in((-39.6,7),(39.4,3)): casab(x,YA,k)
for x,k in((-29.8,3),(-16.0,1),(-11.4,5),(11.4,3),(16.0,2),(25.2,0),(29.8,6)): casab(x,-46.3,k)
for x,k in((-29.6,4),(-24.8,1),(-15.0,6),(15.0,4),(24.8,5),(29.6,1),(34.4,0)): casab(x,-34.3,k)
for x,k in((33.6,2),(38.4,4)): casab(x,12.8+.3,k)
for x,k in((-38.9,4),(33.2,7),(38.2,1)): casab(x,46.8,k)
# quartel: casarão de pedra com torre
import nat as _n
def quartel(x,y):
    o=_n.PAR; _n.PAR=M2.PAREDES['pedra']; C(x,y,6.2,3.6,3.4,0,M2.TELS['vinho'],'quartel'); _n.PAR=o
quartel(34.8,35.9); rep('tq',lambda X,Y:torre(X,Y,1.35,6.0,M2.TELS['vinho'],1,bm=BANV),39.8,36.4)
def alojamento(x,y): kc(x,y,5.4,3.2,2.3,0,M2.TELS['vinho'],rot='casa')
rep('alo',alojamento,20.6,37.0-.4)if 0 else None
# ---- telhado de duas águas com a frente para o sul
def aguas(s,x,y0,y1,z,w,h,T_,of=.42,nf=None,borda=OURO):
    W=w/2+of; L=math.hypot(W,h*W/(w/2)); hz=h*W/(w/2); nf=nf or round(L/.34); D_=y1-y0; nt=round(D_/.32)
    for l in(-1,1):
        n=V3((l*hz,0,W)).normalized(); dn=V3((l*W,0,-hz)).normalized(); tp=V3((x,y0,z+h+.06)); a,b=tp-n*.06,tp-n*.06+dn*L; e=V3((0,D_,0)); s.add([a,b,b+e,a+e],[(0,1,2,3) if l>0 else (3,2,1,0)],M4.tom(T_[0],-2))
        for i in range(nf):
            for j in range(nt+i%2): M4.telha(s,tp+dn*L*i/nf+V3((0,min(D_-.1,max(.1,(j+.5-(i%2)*.5)*D_/nt)),0)),V3((0,1,0)),n,D_/nt,L/nf*1.25,.05,M4.tom(random.choice(T_),random.choice((0,0,0,1,-1))))
        s.linha([tp+V3((0,-.04,.05)),tp+dn*(L+.05)+V3((0,-.04,.05))],.10,borda,6)
    s.linha([(x,y0,z+h+.14),(x,y1,z+h+.14)],.12,borda,6)
def rosacea(s,x,yf,z,r,m=None):
    m=m or OURO; s.cil(x,yf,z,r*1.16,.2,PED,rx=math.pi/2,n=24).cil(x,yf-.06,z,r*1.05,.2,m,rx=math.pi/2,n=24).cil(x,yf-.12,z,r*.92,.2,VIT,rx=math.pi/2,n=24).cil(x,yf-.15,z,r*.34,.2,VIA,rx=math.pi/2,n=16)
    for k in range(8): a=k*math.tau/8; s.cil(x+math.cos(a)*r*.64,yf-.30,z+math.sin(a)*r*.64,r*.17,.06,VIR if k%2 else VIA,r*.17,12,rx=math.pi/2); s.linha([(x+math.cos(a+.39)*r*.34,yf-.37,z+math.sin(a+.39)*r*.34),(x+math.cos(a+.39)*r*.95,yf-.37,z+math.sin(a+.39)*r*.95)],.035,BRA,5)
def contraforte(s,x,yf,h): s.cx(x,yf-.18,h/2,.62,.6,h,BR2).cx(x,yf-.2,h*.55,.76,.72,.18,PED).cx(x,yf-.2,h+.05,.8,.76,.2,PED).cil(x,yf-.18,h+.12,.3,.8,BR2,0,4,rz=math.pi/4)
# ---- palácio ao fundo da avenida
Y=37.0
def ala(x,y,w=11.0,d=6.0,h=6.4):
    yf=y-d/2; s=Peca().cx(x,y,h/2,w,d,h,BRA).cx(x,y-.06,.35,w+.2,d+.2,.7,PED).cx(x,yf-.04,h*.5,w,.12,.2,PED).cx(x,yf-.08,h-.1,w+.1,.2,.26,OURO)
    for k in range(4): X=x+(k-1.5)*w/4; janela_arco(s,X,yf,1.15,.95,1.75,BR2,VIT); janela_arco(s,X,yf,3.85,.95,1.75,BR2,VIT)
    for k in range(5): contraforte(s,x+(k-2)*w/4,yf,h-.5)
    for k in(0,2): banner(s,x+(k-1)*w/4,yf-.55,h-1.0,.62,2.6,BAN,OURO)
    M4.telhado(s,x,y,h+.05,w,d,.62,AZ,.30,.1,cume=OURO) if hasattr(M4,'telhado') else M2.telhado(s,x,y,h+.05,w,d,.62,AZ,.30,.1,cume=OURO)
    for k in range(3): X=x+(k-1)*w/3.2; yt=y-d*.30; zt=h+.6; s.cx(X,yt,zt+.2,1.0,1.1,1.0,BRA).add([(X-.72,yt-.62,zt+.7),(X+.72,yt-.62,zt+.7),(X,yt-.62,zt+1.6)],[(0,1,2)],BR2); janela_arco(s,X,yt-.55,zt-.05,.42,.66,BR2,VID,0); aguas(s,X,yt-.7,yt+.9,zt+.68,1.1,.8,AZ,.2,4); BR.append((X,yt-.6,zt+.2,'l'))
    s.fecha('castelo',yf,['r',x-w/2,yf-.6,x+w/2,y+d/2])
rep('ala',ala,-13.0,Y+3.2); rep('ala',None,13.0,Y+3.2)
def corpo(x,y,w=10.4,d=5.0,h=7.6):   # corpo do meio: portão real, rosácea e empena dourada
    yf=y-d/2; s=Peca().cx(x,y,h/2,w,d,h,BRA).cx(x,y-.06,.4,w+.24,d+.24,.8,PED).cx(x,yf-.05,h*.56,w,.14,.24,OURO).cx(x,yf-.08,h-.06,w+.1,.2,.28,OURO); s.add([(x-w/2,yf-.02,h),(x+w/2,yf-.02,h),(x,yf-.02,h+3.3)],[(0,1,2)],BRA); aguas(s,x,yf-.4,y+d/2,h,w,3.3,AZ,.3)
    porta_arco(s,x,yf-.1,2.7,3.6,.5,BR2,MAD,OURO); s.cil(x,yf-.16,.6,.0,.0,OURO); [contraforte(s,x+l*q,yf,h-.3) for l in(-1,1) for q in(2.35,w/2-.3)]
    for l in(-1,1): banner(s,x+l*3.6,yf-.3,h*.52,1.0,2.9,BAN,OURO,'s'); janela_arco(s,x+l*3.6,yf,h*.62,1.0,1.9,BR2,VIT)
    rosacea(s,x,yf,h*.80,1.15); raios(s,x,yf-.1,h+1.35,.62,OURO,14)
    for k in range(5): s.cx(x,yf-.55-k*.42,.44-k*.09,5.6+k*.5,.46,.88-k*.18,PED2 if k%2 else BR2)
    s.cil(x,yf-.3,h+3.2,.12,1.0,OURO,0,6); s.fecha('entrada',yf,['r',x-w/2,yf-.2,x+w/2,y+d/2]); BR.append((x-1.9,yf-.6,2.6,'l')); BR.append((x+1.9,yf-.6,2.6,'l'))
corpo(0,Y+1.4)
rep('tc',lambda X,Y_:torre(X,Y_,2.6,9.4,ban=1,nome='torrao'),-19.5,Y+2.0); rep('tc',None,19.5,Y+2.0); rep('ti',lambda X,Y_:torre(X,Y_,1.6,11.0,ban=1,nome='torrao'),-6.7,Y+1.2); rep('ti',None,6.7,Y+1.2)
torre(0,Y+8.4,3.0,14.2,nome='torrao',z0=6,col=0); rep('ti',None,-9.6,Y+9.6); rep('ti',None,9.6,Y+9.6)
COL.append(['r',-19,Y,19,Y+12])
def urna(x,y): s=Peca().cx(x,y,.45,1.1,1.1,.9,BR2).cx(x,y,.95,1.3,1.3,.16,PED); M4.copa(s,x,y,1.45,.55,.5,.55,FOL[1],.16); [M4.flor5(s,x+rs(-.4,.4),y-.45+rs(-.1,.1),1.5+rs(-.3,.35),.09,FLO[k%4]) for k in range(9)]; s.fecha('canteiro',y-.5,['r',x-.55,y-.55,x+.55,y+.55])
for x,y in((-4.3,31.2),(4.3,31.2),(-11.4,30.4),(11.4,30.4),(-4.3,16.8),(4.3,16.8)): rep('urna',urna,x,y)
# ---- catedral do Sol
CATP=matr('catp',[(206,198,182),(226,218,202),(242,236,222)],1.2,tipo='pedra')
def catedral(X,y):
    w,d,h=7.4,8.4,6.6; yf=y-d/2; s=Peca().cx(X,y,h/2,w,d,h,CATP).cx(X,y,.35,w+.4,d+.4,.7,PED2).cx(X,yf-.05,h*.60,w,.14,.24,OURO); s.add([(X-w/2,yf-.02,h),(X+w/2,yf-.02,h),(X,yf-.02,h+4.6)],[(0,1,2)],CATP); aguas(s,X,yf-.42,y+d/2,h,w,4.6,AZ,.4)
    rosacea(s,X,yf,h*.98,1.55); porta_arco(s,X,yf-.25,2.0,3.1,.4,BR2,MAD,OURO); s.cx(X,yf-.1,3.9,3.3,.5,.22,PED2).tri(X,yf-.1,4.0,3.3,.5,1.1,AZ[1]); [janela_arco(s,X+l*2.1,yf,1.2,.62,2.0,BR2,VIT,0) for l in(-1,1)]
    for k in range(4): s.cx(X,yf-.7-k*.42,.32-k*.08,4.2+k*.6,.46,.64-k*.16,PED2 if k%2 else BR2)
    raios(s,X,yf-.12,h+3.0,.62,OURO,14); s.cil(X,yf-.3,h+4.6,.12,.5,OURO,.1,8); s.linha([(X,yf-.3,h+4.8),(X,yf-.3,h+6.4)],.07,OURO,6); raios(s,X,yf-.34,h+6.2,.5,OURO,12); PORTAS.append((X,yf-2.75,'catedral')); BR.append((X,yf-.4,h*.98,'l')); s.fecha('catedral',yf,['r',X-w/2,yf-.5,X+w/2,y+d/2])
def campanario(x,y,h=10.6):
    a=2.5; yf=y-a/2; s=Peca().cx(x,y,h/2,a,a,h,CATP).cx(x,y,.4,a+.3,a+.3,.8,PED2); [s.cx(x,y,z,a+.24,a+.24,.24,BR2) for z in(h*.36,h*.70,h)]; [s.cx(x+l*(a/2-.1),yf-.06,h/2,.36,.3,h,BR2) for l in(-1,1)]
    janela_arco(s,x,yf,1.5,.7,1.8,BR2,VIT); janela_arco(s,x,yf,h*.42,.7,2.0,BR2,VIT); porta_arco(s,x,yf,1.15,1.9,h*.74,BR2,mat('escu',(44,36,56)),OURO); s.cil(x,yf-.25,h*.80,.36,.5,OURO,.2,12); banner(s,x,yf-.25,h*.68,.7,1.0,BANB,OURO)
    T_=[M4.V3((x+i*a*.62,y+j*a*.62,h+.1)) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; t=M4.V3((x,y,h+5.6)); s.add([*T_,t],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],M4.tom(AZ[0],-1)); n=13   # agulha de quatro águas com telhas
    for q in((0,1),(1,2),(3,0)):
        p0,p1=T_[q[0]],T_[q[1]]
        for i in range(n):
            u=i/n; A,B=p0.lerp(t,1-u-1/n+.0),p1.lerp(t,1-u-1/n); m=max(1,round((B-A).length/.34)); nn=(p1-p0).cross(t-p0).normalized()
            for k in range(m): M4.telha(s,A.lerp(B,(k+.5)/m)+(t-p0.lerp(p1,.5)).normalized()*.42+nn*.03,(B-A).normalized() if (B-A).length>1e-4 else V3((1,0,0)),nn,(B-A).length/m,.52,.05,M4.tom(random.choice(AZ),random.choice((0,0,1,-1))))
    s.cil(x,y,h+5.3,.1,1.1,OURO,.02,6).pedra(x,y,h+5.6,(.17,.17,.17),OURO,0,2); [s.cil(x+i*a*.5,y+j*a*.5,h+.1,.2,1.1,BR2,0,4,rz=math.pi/4) for i in(-1,1) for j in(-1,1)]; s.fecha('campanario',yf,['r',x-a/2,yf-.1,x+a/2,y+a/2])
catedral(-29,34.6); rep('cam',campanario,-34.2,32.6); rep('cam',None,-23.8,32.6)
# ---- praça: mosaico, fonte do rei, bancos, bancas
s=Peca(); q=YP
for k in range(8):
    a=k*math.tau/8; b=math.tau/16; R1=(5.6 if k%2==0 else 4.6); o=(0,q,.03); A=(math.cos(a)*R1,q+math.sin(a)*R1,.03); s.add([o,(math.cos(a-b)*3.4,q+math.sin(a-b)*3.4,.03),A],[(0,1,2)],OURO if k%2==0 else BANV).add([o,A,(math.cos(a+b)*3.4,q+math.sin(a+b)*3.4,.03)],[(0,1,2)],M4.tom(OURO,-1) if k%2==0 else M4.tom(BANV,-1))
for r0,r1,m in((5.75,6.05,BAN),(6.1,6.2,OURO)):
    for k in range(48): a,b=k*math.tau/48+.008,(k+1)*math.tau/48-.008; s.add([(math.cos(t)*r,q+math.sin(t)*r,.025) for r,t in((r0,a),(r1,a),(r1,b),(r0,b))],[(0,1,2,3)],M4.tom(m,-(k%2)))
s.fecha('praca')
X=0; s=Peca().cil(X,YP,0,2.5,.55,BR2,2.5,20).cil(X,YP,.45,2.2,.12,AGM,2.2,20).cil(X,YP,.5,1.0,3.5,BR2,.6,10); s.fecha('fonte',YP-2.4,['c',X,YP,2.55])   # o jogo põe a estátua do rei aqui
banca=kit.banca; poste2=lambda x,y:rep('poste',kit.poste2,x,y); BANC=[(VRM,CR),(AZC,CR),(VRD,CR),(LJA,CR)]
def bk(x,y,k): rep(('bk',k),lambda X,Y:banca(X,Y,*BANC[k]),x,y)
for i,(x,y) in enumerate(((-8.6,-27.4),(12.2,-24.6+.4),(-12.2,-24.2),(-7.4,-31.6),(24.6,-24.0),(29.2+3,-24.0),(-24.6,-24.0),(-32.2,-24.0))): bk(x,y,i%4)
for k in range(8): a=k*math.tau/8+.39; poste2(math.cos(a)*9.9,YP+math.sin(a)*9.9)
def banco(x,y): rep('banco',lambda X,Y:(M4.bancoj(X,Y),COL.append(['r',X-.6,Y-.18,X+.6,Y+.28])),x,y)
for x,y in((-6.4,-13.0),(6.4,-13.0),(-4.8,-28.6),(4.8,-28.6)): banco(x,y)
# avenida: postes, estandartes, árvores e canteiros nas beiradas
est=lambda x,y,c=0:rep(('est',c),lambda X,Y:(M4.estand(X,Y,(BAN,BANV,BANB)[c],OURO),COL.append(['c',X,Y,.14])),x,y)
CT=lambda x,y,w=2.2,d=.9:rep(('ct',w,d),lambda X,Y:(M4.canteiro(X,Y,w,d,BR2),COL.append(['r',X-w/2,Y-d/2,X+w/2,Y+d/2])),x,y)
for l in(-1,1):
    for y in(-54.6,-41.6,-33.6): est(l*4.4,y)
    for y in(-51.8,-47.4,-43.6): poste2(l*4.4,y)
    for y in(-6.6,11.6,14.6): poste2(l*4.4,y)
    est(l*4.4,-9.6); est(l*4.4,12.9); est(l*7.2,30.6)
    for x in(16.6,22.6,36.4): poste2(l*x,-23.9)
    for x in(12.4,17.6,34.6): poste2(l*x,-52.2); 
    for x in(17.4,24.2,37.4): poste2(l*x,-36.0)
    for x in(9.4,16,22.6,34): poste2(l*x,.9); poste2(l*x,7.2)
    for x in(12.6,19.2,37.0): banco(l*x,-2.2)
    for x in(9.8,15.8,33.6): CT(l*x,-2.9)
    for y in(-57+2.4,): CT(l*12,y); CT(l*27,y)
    for y in(18.8,23.4,28.0): poste2(l*12.6,y)
for x in(-37.6,-18.4): [poste2(x,y) for y in(16.0,21.6,27.0)]
for x in(-32.6,-23.4): est(x,27.2,2)
for x,y in((-34.8,21.0),(-21.2,21.0),(-34.8,17.0),(-21.2,17.0)): CT(x,y,2.8,1.4)
for y in(18.2,24.6,30.6,40.4,47.6,56.4): poste2(25.0,y); y in(18.2,30.6,47.6) and est(31.0,y,1)
with M4.quieto(): M4.fonte(-28,20.4,1.6).fecha('chafariz',18.9)   # nome próprio: 'fonte' o jogo troca pela do rei
COL.append(['c',-28,20.4,1.9])
# canal: beira de pedra, pontes em arco, barquinhos
def beira(x,y,L=5.0):
    s=Peca()
    for l in(-1,1): s.cx(x,y+l*2.15,-.18,L,.36,.62,PED2); [s.cx(x-L/2+(k+.5)*L/6,y+l*2.15,.16,L/6*.95,.46,.14,BR2 if k%2 else PED) for k in range(6)]
    s.fecha('beira')
PON=((-28,3.1),(0,4.4),(28,3.1)); LI=[(-MX+.8,-31.2),(-24.8,-4.5),(4.5,24.8),(31.2,MX-.8)]
for a,b in LI: n=math.ceil((b-a)/5-.05); [rep('be',beira,a+2.5+k*(b-a-5)/max(1,n-1),YC) for k in range(n)]; COL.append(['r',a,YC-2.4,b,YC+2.4])
def ponte(x,y,w):
    s=Peca(); n=round(2*w/.62)
    for j in range(11): [s.cx(x-w+(k+.5)*2*w/n,y-2.75+j*.55,.04+.0*j,2*w/n*.95,.50,.16,(BRA,BR2,BRA,PED2)[(k*3+j*5)%4]) for k in range(n)]
    s.cx(x,y,-.35,2*w,4.6,.6,PED).fecha('ponte')
    for l in(-1,1):
        s=Peca().cx(x+l*(w+.12),y,.5,.34,5.6,.8,BR2).cx(x+l*(w+.12),y,.94,.5,5.7,.14,PED); [s.cx(x+l*(w+.12),y+q,.62,.62,.62,1.24,BRA).pedra(x+l*(w+.12),y+q,1.45,(.27,.27,.27),OURO,0,2) for q in(-2.75,0,2.75)]; s.fecha('mureta',y-3.0,['r',x+l*(w+.12)-.24,y-3.0,x+l*(w+.12)+.24,y+3.0])
for x,w in PON: ponte(x,YC,w-.0)
def barquinho(x,y,c=0):
    s=Peca(); n=8; P=lambda t,l,q,h:(x+t*1.2,y+l*q*.46*(1-abs(t)**2.6),-.62+h+(.14*t*t if h>.2 else 0))
    for k in range(n):
        t,u=-1+2*k/n,-1+2*(k+1)/n
        for l in(-1,1): s.add([P(t,l,.6,0),P(u,l,.6,0),P(u,l,1,.46),P(t,l,1,.46)],[(0,1,2,3)[::l]],MAD if k%2 else MAE); s.linha([P(t,l,1,.46),P(u,l,1,.46)],.05,(BAN,BANV)[c],5)
        s.add([P(t,-1,.8,.14),P(u,-1,.8,.14),P(u,1,.8,.14),P(t,1,.8,.14)],[(0,1,2,3)],MAD)
    for t in(-.45,.3): s.linha([P(t,-1,.95,.36),P(t,1,.95,.36)],.08,MAE,5)
    s.fecha('bote',y-.4)
for x,c in((-36.4,0),(-15.4,1),(12.6,0),(38.0,1)): rep(('bq',c),lambda X,Y,c=c:barquinho(X,Y,c),x,YC)
# rio do sul e ponte grande com as quatro estátuas da guarda (o jogo troca pela estátua nova)
yr=rio(0); s=Peca()
for j in range(15): [s.cx(-3.72+k*.62*1.0+.31,yr-4.1+j*.58,.05,.59,.54,.18,(BRA,BR2,PED2,BRA)[(k*3+j*5)%4]) for k in range(12)]
s.cx(0,yr,-.4,7.5,7.4,.7,PED).fecha('ponte')
for l in(-1,1):
    for q in(-1,1): s=Peca().cx(l*4.0,yr+q*2.1,.5,.4,4.3,.9,BR2).cx(l*4.0,yr+q*2.1,1.0,.58,4.3,.16,PED); s.fecha('mureta',yr+q*2.1-2.15)
    COL.append(['r',l*4.0-.3,yr-4.4,l*4.0+.3,yr+4.4])
    for q in(-1,1): s=Peca().cx(l*5.4,yr+q*4.6,1.4,1.3,1.1,2.8,BR2); s.fecha('estatua',yr+q*4.6-.55,['r',l*5.4-.75,yr+q*4.6-.6,l*5.4+.75,yr+q*4.6+.6])
COL.append(['r',-60,yr-3.0,-4.0,yr+3.0]) if 0 else None
# bairro militar: treino, armas, barracas
def alvo(x,y): s=Peca().cil(x,y,0,.09,1.1,MAE).cil(x,y,.62,.28,.7,PALHA,.3,10).pedra(x,y,1.52,(.2,.2,.21),PALHA,.05).cx(x,y,1.15,1.05,.1,.1,MAE).cx(x,y-.29,.95,.34,.05,.4,BANV); s.fecha('treino',y-.2,['c',x,y,.3])
for x,y in((32.6,30.4),(34.6,30.4),(36.6,30.4)): rep('alvo',alvo,x,y)
def cavalete(x,y):
    s=Peca().cx(x,y,.95,2.0,.09,.09,MAE).cx(x,y,.45,2.0,.09,.09,MAE); [s.cx(x+l*.95,y,.55,.1,.5,1.1,MAE) for l in(-1,1)]
    for k in range(5): a=x-.7+k*.35; s.linha([(a,y-.12,.1),(a,y-.04,1.7)],.03,MAD,5); s.cil(a,y-.04,1.68,.07,.34,FER,0,5) if k%2 else s.cx(a,y-.06,1.5,.34,.05,.24,FER)
    s.fecha('treino',y-.2,['r',x-1,y-.25,x+1,y+.25])
for x,y in((32.4,22.2),(37.0,22.2)): rep('cav',cavalete,x,y)
cerca=kit.cerca; [cerca([(a,32.9),(b,32.9)]) for a,b in((31.2,33.2),(36.6,38.4))]; cerca([(31.0,19.7),(33.4,19.7)]); cerca([(36.4,19.7),(38.4,19.7)])
for x,y in((21.4,20.4),(21.4,24.8),(17.4,22.6)): rep('bar',lambda X,Y:kit.barraca(X,Y,kit.LON[1]),x,y)
kit.fogueira(19.4,20.0); kit.poco(17.0,13.4); COL.append(['c',17,13.4,.9])
# cemitério e jardim da catedral, jardim atrás do palácio
for k,(x,y) in enumerate([(-40.4+i*1.9,36.6-j*2.3) for j in range(3) for i in range(3) if (i,j)!=(1,2)]): rep(('tu',k%3),lambda X,Y,k=k:kit.tumulo(X,Y,k%3==1),x,y)
[cerca([(a,y),(b,y)]) for a,b,y in((-41.8,-35.4,38.4),)]
# casas do interior e tralha
def tralha(x,y): s=Peca(); barril(s,x,y); barril(s,x+.55,y-.12,.9); caixote(s,x+1.3,y,.7); caixote(s,x+1.32,y-.02,.5,.7,.3); s.fecha('tralha',y-.35,['r',x-.35,y-.4,x+1.75,y+.4])
for x,y in((10.9,-14.3),(-12.4,-14.3),(36.8,-14.6),(-21.8,-46.0),(19.0,-33.8),(20.6+1.2,-34.0),(-37.8+.4,-46.4),(30.4,37.2),(-11.8,-34.2)): rep('tr',tralha,x,y)
with M4.quieto():
    for x,y,c in((36.4,-41.2,'feno'),): s=Peca(); M4.carroca(s,x,y,c); s.fecha('carroca',y-.6,['r',x-1.2,y-.6,x+1.2,y+.55])
# ---- árvores
arv=[]
def A(x,y,e,k): arv.append((x,y)); arvore(x,y,e,k)
for l in(-1,1):
    for y in(-9.0,-5.2,14.4,20.6,25.8): A(l*(7.0 if y<0 else 14.6),y,.8,(y>0)*1)
    for x,y in((13.0,-8.0),(20.0,-8.4),(26.0-.4,-7.6),(33.2,-8.0),(38.8,-7.2)): A(l*x,y,.85,int(x)%2)
    for x,y in((9.6,-55.4),(16.4,-55.0),(22.0,-54.8),(31.4,-54.4),(36.0,-51.0),(41.2,-44.6),(41.4,-32.0),(41.2,-9.4),(41.6,50.6),(38.0,55.0),(33.0+1.4,57.6)): A(l*x,y,.95,int(x*3)%2)
for x,y,e,k in((-12,54,1.1,0),(-5,53,1.0,1),(4,52.6,1.1,0),(11,54,1.0,1),(18,55,1.1,0),(-19,53,1.1,1),(-23,58.4,1.0,0),(-13,59.4,1.0,1),(-3,59.6,1.0,0),(8,59.8,1.0,1),(16,59.2,1.0,0),(-32,53,1.05,1),(-23.0,48.6,1.0,0),(-19.4,45.6,1,1),(22,48.4,1,0),(-34.6,39.8,.9,1),(-41,27,.95,0),(-41.4,20.6,.9,1),(-41,31.8,1.0,0),(24.0-.2,33.6,.85,1),(41.4,17.4,.95,1),(41.6,24,1,0),(41.4,30,1,1),(23.4,14.0,.9,0),(-15.2,12.2,.85,1),(-18.6,12.0,.8,0)): A(x,y,e,k)
# fora da muralha: fazendas ao sul, mata nas beiradas
fora=lambda x,y,m=1.0:not dentro(x,y,-3.2) and not agua(x,y,-m-.6) and not(y<MS and abs(x)<5.2+m) and not(abs(x)>MX-1 and abs(y-YP)<4.2+m) and not(y>MN-2 and abs(x-28)<4.0+m)
OCU=[]
for x,y,k in((-30,-79.4,0),(27,-79.2,6),(-22,72.0,2)):
    casab(x,y,k); kit.trigal(x+4.2,y-3.0,x+10.4,y-.2); kit.trigal(x-10.2,y-2.6,x-4.2,y+.6); cerca([(x+4.0,y-3.4),(x+10.8,y-3.4)]); cerca([(x-10.6,y-3.0),(x-4.0,y-3.0)]); OCU+=[(x,y,3.4),(x-2,y-4.4,3.2),(x+2,y-4.4,3.2),(x+7,y-5,2.4),(x-7,y-5,2.4)]; OCU+=[(x+7.3,y-1.6,3.7),(x-7.2,y-1,3.6)]; COL.append(['r',x+4.2,y-3.0,x+10.4,y-.2]); COL.append(['r',x-10.2,y-2.6,x-4.2,y+.6])
M4.feno(-26.4,-76.6); M4.feno(30.8,-76.4)
R1=random.Random(8)
for t in range(5200):
    x,y=R1.uniform(-XM-1,XM+1),R1.uniform(-YM-1,YM); bd=max(abs(x)-XM+5,abs(y)-YM+7)
    if len(arv)>330: break
    if fora(x,y,1.2) and (bd>0 or fbm(x,y,.12,3)>.05) and all(math.hypot(x-a,y-b)>2.5 for a,b in arv) and all(math.hypot(x-a,y-b)>c+1.2 for a,b,c in OCU): A(x,y,R1.uniform(.85,1.2),R1.randrange(2))
for t in range(420):
    x,y=R1.uniform(-XM,XM),R1.uniform(-YM,YM)
    ok=fora(x,y,.6) if not dentro(x,y,2) else (cid(x,y)>1.0 and dentro(x,y,3) and abs(y-YC)>4 and not(TRE[0]-1<x<TRE[2]+1 and TRE[1]-1<y<TRE[3]+1) and not any((c[0]=='r' and c[1]-.6<x<c[3]+.6 and c[2]-.6<y<c[4]+.6) or (c[0]=='c' and math.hypot(x-c[1],y-c[2])<c[3]+.6) for c in cen.COL))
    if ok and all(math.hypot(x-a,y-b)>1.3 for a,b in arv) and all(math.hypot(x-a,y-b)>c for a,b,c in OCU): (moita(x,y,R1.uniform(.6,.85),None,R1.choice(FLO)) if R1.random()<.72 or dentro(x,y) else rocha(x,y,R1.uniform(.35,.6)))
# ---- gente: bairros por onde os moradores andam e postos da guarda
P_=lambda L:[[round(PX_(q[0])),round(PY_(q[1])),*q[2:]] for q in L]
BAI=P_([(-6,-25),(7,-24),(-9,-17),(9,-16),(0,-31),(-5,-41),(5,-46),(-14,-38),(14,-38),(-28,-38),(29,-38),(-14,-50),(13,-50),(28,-50),(-29,-50),(-20,-28),(20,-28),(-30,-20.5),(31,-20.5),(-18,-1),(18,-1),(-32,9),(-28,20),(-24,24),(-34,25),(0,12),(4,20),(-6,24),(28,12),(29,26),(34,43),(-34,43),(0,57),(16,-20),(-17,-20)])
POS=P_([(-3.6,28.0),(3.6,28.0),(-3.2,-43.6),(3.2,-43.6),(41.0,-17.2),(-41.0,-17.2),(30.6,58.6),(25.4,58.6),(33.0,26.2),(35.4,26.2),(-4.9,8.0),(4.9,8.0),(30.8,35.4),(36.4,33.4)])
SEM=lambda x,y:not agua(x,y) or abs(x)<4.0 and abs(y-YC)<3 or abs(abs(x)-28)<3.0 and abs(y-YC)<3 or abs(x)<3.7 and abs(y-rio(0))<4.4
def anda(x,y):
    if not(abs(x)<XM-.3 and -YM+.4<y<YM-.6): return False
    if y>MS and y<MN and MX-.9<abs(x)<MX+.9 and abs(y-YP)>3.4: return False
    return SEM(x,y)
def rua(x,y): return (abs(x)<1.5 and (y<YP-13.5 or YP+13.5<y<14)) or (abs(y-YP)<1.4 and abs(x)>13.8) or (abs(x-28)<1.2 and y>YP+1)
fecha('cidade',anda,[],(0,-27.5),agua=[(rs(-40,40),rs(2.4,5.6),-.5) for _ in range(120)]+[(x,rio(x)+rs(-2.4,2.4),-.5) for x in[rs(-51,51) for _ in range(160)]]+[(math.cos(a)*1.7,YP+math.sin(a)*1.7,.6) for a in range(20)],portal={},
 entradas=dict(desfiladeiro=[PX_(0),PY_(-81.6),4],floresta=[PX_(28),PY_(80.2),0],pantano=[PX_(-49.8),PY_(YP),2],pradaria=[PX_(49.8),PY_(YP),6]),
 saidas=[saida(-3.2,-85.5,3.2,-83,'desfiladeiro'),saida(25,82,31,86,'floresta'),saida(-53,YP-3.2,-51.3,YP+3.2,'pantano'),saida(51.3,YP-3.2,53,YP+3.2,'pradaria')],
 seguro=1,nome='Cidade Real de Aldren',sub='Capital: cidade segura',off=[0,0],mio=[cen.IW,cen.IH],tl=[1,1,cen.IW,cen.IH],bairros=BAI,postos=POS,_rua=rua)
