"""Anel: mapa pronto (vila, cidade, campo feito à mão) ganha o dobro de largura e de altura, com campo novo em volta. ANEL=1 (em volta) ou ANEL=sul (mar ao sul: cresce para cima).
O miolo não muda: o json leva 'off' = quanto cada ponto antigo andou em pixels."""
import json,math,random,os
import cen
from cen import *
NOME=os.environ.get('ANEL_N',''); OLD=json.load(open(f'/home/claude/mundo40/v1/{NOME}.json')) if NOME else {}
W0,H0,eT,CY0=cen.W0,cen.H0,cen.ANT,cen.CY0; X0=W0/PP/2; Y1=CY0+H0/2/PP/SE; Y0_=CY0-H0/2/PP/SE   # limites do miolo no mundo
XN=IW/PP/2; YT=cen.CY+IH/2/PP/SE; YB=cen.CY-IH/2/PP/SE; R=random.Random(sum(map(ord,NOME))+99); rr=R.uniform
dentro=lambda x,y,m=0:abs(x)<X0-m and Y0_+m<y<Y1-m
EST=[]; MOV={}
for s in OLD.get('saidas',[]):
    a,b,c,d=s['r']; px,py=(a+c)/2,(b+d)/2; x=(px-W0/2)/PP; y=CY0-(py-H0/2)/PP/SE; e=min((px,'W'),(W0-px,'E'),(py,'N'),(H0-py,'S'))[1]
    al=rr(-7,7) if s['para'] else 0
    if e in'WE': l=-1 if e=='W' else 1; F=(l*XN,max(YB+6,min(YT-6,y+al))); L=XN-X0; P=[(l*(X0-1.5),y),(l*(X0+1),y),(l*(X0+L*.35),y+rr(-2.5,2.5)),(l*(X0+L*.68),(y+F[1])/2+rr(-2,2)),(F[0]-l*2,F[1]),(F[0]+l*3,F[1])]; dv=(l*(W0/2),round((y-F[1])*PP*SE))
    else:
        l=1 if e=='N' else -1; yb=Y1 if l>0 else Y0_; yn=YT if l>0 else YB
        if abs(yn-yb)<2: MOV[s['para']]=(e,(0,0)); continue
        F=(max(-XN+6,min(XN-6,x+al)),yn); L=abs(yn-yb); P=[(x,y),(x,yb+l*1),(x+rr(-2.5,2.5),yb+l*L*.35),((x+F[0])/2+rr(-2,2),yb+l*L*.68),(F[0],yn-l*2),(F[0],yn+l*3)]; dv=(round((F[0]-x)*PP),-l*round(abs(yn-yb)*PP*SE))
    MOV[s['para']]=(e,dv)
    if s['para']: EST.append(P)
def curva(P):
    o=[]; Q=[P[0]]+P+[P[-1]]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(5): t=k/5; o.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return o+[P[-1]]
EST=[curva(P) for P in EST]; via=lambda x,y:min([dist(P,x,y) for P in EST] or [99])
FCH=[None]; TERRA=[None]
def chao_f(f,G_):   # o chão do miolo continua para fora; a estrada nova entra por cima
    E_=G_.get('E_') or G_.get('T') or [(142,106,70),(172,132,86),(198,160,106)]; E_=E_ if isinstance(E_[0],(tuple,list)) else [(142,106,70),(172,132,86),(198,160,106)]
    def g(x,y,r):
        if dentro(x,y,.6): return f(x,y,r)
        k,z=f(x,y,r)
        if z<-.2: return k,z
        d=via(x,y)*.62+fbm(x,y,1.0,9)*.3
        if d<.85: n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; return E_[0 if d>.72 or n<-.2 else 1 if n<.22 else 2],-.03
        return k,z
    FCH[0]=g; return g
OCU=[]
def agua(x,y): return FCH[0](x,y,.5)[1]<-.2
def cabe(x,y,q,mar=.8): return not dentro(x,y,-q-.3) and abs(x)<XN+1 and via(x,y)>q+1.9 and all(math.hypot(x-a,y-b)>q+c+mar for a,b,c in OCU) and not any(agua(x+a*(q+.7),y+b*(q+.7)) for a,b in((0,0),(1,0),(-1,0),(0,1),(0,-1)))
def acha(q,mar=.8,perto=None):
    for _ in range(700):
        x,y=rr(-XN+1,XN-1),rr(YB+2,YT-3)
        if cabe(x,y,q,mar) and(not perto or via(x,y)<perto): OCU.append((x,y,q)); return x,y
BI=dict(ribeira='campo',campos='campo',cidade='campo',porto='campo',garganta='rubro',caldeira='brasa',lunaria='lua',folhaurea='ouro',rakkgor='rubro',amanhecer='areia',sahrim='areia',skarn='neve',ultima_chama='neve')
def enche(K):   # árvores, lugares e miudezas do anel. K = funções dos modelos (kit)
    b=BI[NOME]; A=(XN*2*(YT-YB)-X0*2*(Y1-Y0_))/1000; ran=lambda *L:R.choice(L); random.seed(77); M4=K['M4']; FLO=K['FLO']; PED=K['PED']
    FO=lambda n,a,b_,c:matr(n,[a,b_,c],3.2)
    if b=='campo': ar=lambda x,y,e:K['arvore'](x,y,e,ran(0,1))
    if b=='lua': LV=[FO('l1',(60,58,130),(84,80,164),(120,116,200)),FO('l2',(44,84,120),(62,112,146),(96,150,176))]; ar=lambda x,y,e:K['arvore'](x,y,e,0,ran(*LV))
    if b=='ouro': LV=[FO('o1',(196,128,40),(226,160,56),(248,196,92)),FO('o2',(178,84,44),(208,110,52),(234,146,76))]; ar=lambda x,y,e:K['arvore'](x,y,e,0,ran(*LV))
    if b in('rubro','brasa'): ar=lambda x,y,e:K['morta'](x,y,e)
    if b=='areia': ar=lambda x,y,e:K['palma'](x,y,e*1.1)
    if b=='neve': ar=lambda x,y,e:K['pinheiro'](x,y,e,1)
    arv=lambda x,y,e:via(x,y+2.4)>1.5 and ar(x,y,e)
    if b in('rubro','brasa','neve','areia'):   # paredões na beirada
        PC=dict(rubro=((176,84,54),(206,108,64),(150,66,48),(222,130,76)),brasa=((74,60,66),(92,74,78),(60,50,58),(108,88,88)),neve=((96,98,116),(118,120,138),(82,84,102),(134,136,152)),areia=((206,166,108),(224,186,126),(188,148,96),(236,202,146)))[b]
        TP=dict(rubro=[(206,118,70),(226,142,86),(240,168,108)],brasa=[(98,80,84),(116,94,96),(134,110,108)],neve=[(200,212,232),(224,234,246),(246,250,255)],areia=[(222,188,130),(236,206,150),(246,222,172)])[b]
        ms=[mat('anr%d'%i,c) for i,c in enumerate(PC)]; tp=matr('antopo',TP,.8)
        for i in range(int(16*A**.5)+16):
            l=i%4; q=rr(-1,1); x,y=((q*XN,YT-rr(0,2)),(XN-rr(0,1.6),(YB+YT)/2+q*(YT-YB)/2),(q*XN,YB+rr(0,1.4)),(-XN+rr(0,1.6),(YB+YT)/2+q*(YT-YB)/2))[l] if i%5 else (rr(-XN,XN),rr(YB,YT)); a=rr(1.7,3.2)
            if cabe(x,y,a*.8,.1): OCU.append((x,y,a*.8)); K['mesa0'](x,y,a,a*.8,rr(1.4,3.2)*(.7 if l==2 else 1),ms,tp)
    # lugares
    def fazenda():
        p=acha(6.2,1.2)
        if not p: return
        x,y=p; K['casa'](x-1.4,y+2.0,4.4,3.0); K['trigal'](x-4.6,y-4.4,x+3.6,y-1.6); K['cerca']([(x-4.9,y-4.8),(x+3.9,y-4.8)]); [M4.feno(x+a_,y+b_) for a_,b_ in((3.6,1.2),(4.4,.4))]
    def horta():
        p=acha(4.4,1.2)
        if p: x,y=p; K['trigal'](x-3.2,y-2.2,x+3.2,y+2.2); K['cerca']([(x-3.5,y-2.6),(x+3.5,y-2.6)]); K['cerca']([(x-3.5,y+2.6),(x+3.5,y+2.6)])
    def acampa():
        p=acha(3.2,1.2)
        if p: x,y=p; K['barraca'](x-1.3,y+.4,ran(*K['LON'][1:])) if b!='rubro' else K['tenda'](x-1.4,y+.6,1.0,K['LON'][1],K['MAD']); K['fogueira'](x+1.2,y-.5)
    def pedras():
        p=acha(3.0,1.2)
        if p: x,y=p; [M4.menir(x+math.cos(a)*2,y+math.sin(a)*1.7,a,rr(1.4,2.2),K['CRIS'][1]) for a in[q*1.047 for q in range(6)]]
    def torre(): p=acha(2.4,1.2); p and M4.torre_vigia(*p)
    def ossos(): p=acha(2.8,1.2); p and (K['caveira'](*p) if rr(0,1)<.5 else K['costelas'](*p))
    def totem(): p=acha(1.2,1.2); p and K['totem'](*p)
    def poco(): p=acha(1.6,1.2); p and K['poco'](*p)
    def rochas():
        p=acha(2.4,1.0)
        if p: [K['rocha'](p[0]+a_,p[1]+b_,e,None) for a_,b_,e in((0,0,.8),(1.2,.5,.55),(-1.1,-.4,.5),(.4,-1.0,.4))]
    L=dict(campo=[fazenda]*3+[horta]*4+[acampa]*3+[torre]*2+[pedras]*2+[poco]+[rochas]*4,lua=[pedras]*4+[acampa]*3+[poco]*2+[rochas]*5,ouro=[pedras]*3+[acampa]*4+[poco]*2+[torre]+[rochas]*4,rubro=[totem]*5+[acampa]*5+[ossos]*6+[torre]*2+[rochas]*5,brasa=[ossos]*4+[rochas]*8+[acampa]*2,areia=[acampa]*4+[ossos]*4+[poco]*3+[torre]*2+[rochas]*5,neve=[acampa]*3+[pedras]*3+[ossos]*4+[torre]*2+[rochas]*5)[b]
    for q in L: q()
    # bosques e árvores soltas
    nb,ns=dict(campo=(1.2,3.2),lua=(1.5,3.4),ouro=(1.5,3.4),rubro=(0,4),brasa=(0,4),areia=(.7,2.6),neve=(1.4,3.4))[b]
    for _ in range(int(nb*A)):
        p=acha(3.2,.5)
        if not p: break
        OCU.pop()
        for _q in range(24):
            a_,d_=rr(0,6.28),3.5*math.sqrt(rr(0,1)); x,y=p[0]+math.cos(a_)*d_*1.2,p[1]+math.sin(a_)*d_
            if cabe(x,y,.7,.35): OCU.append((x,y,.7)); arv(x,y,rr(.85,1.2))
    for _ in range(int(ns*A)): p=acha(.8,1.4); p and arv(*p,rr(.8,1.15))
    for i in range(int(26*A**.5)*2):   # beirada
        q=rr(-1,1); l=i%4; x,y=((q*XN,YT+1-rr(0,4)),(XN-rr(-.6,3),(YB+YT)/2+q*(YT-YB)/2),(q*XN,YB+rr(-1.4,2.4)),(-XN+rr(-.6,3),(YB+YT)/2+q*(YT-YB)/2))[l]
        if cabe(x,y,.7,.55): OCU.append((x,y,.7)); arv(x,y,rr(.85,1.2))
    for _ in range(int(5*A)): p=acha(.6,.6); p and K['rocha'](*p,rr(.32,.6),None)
    ex=dict(campo=lambda x,y:K['moita'](x,y,rr(.6,.85),None,ran(*FLO)),lua=lambda x,y:K['moita'](x,y,rr(.6,.8),LV[0],ran(*FLO)),ouro=lambda x,y:K['moita'](x,y,rr(.6,.8),LV[0],ran(*FLO)),rubro=lambda x,y:(K['cacto'] if rr(0,1)<.4 else K['espinho'])(x,y,rr(.7,1.1)),brasa=lambda x,y:K['espinho'](x,y,rr(.7,1.1)),areia=lambda x,y:(K['cacto'] if rr(0,1)<.5 else K['espinho'])(x,y,rr(.7,1.1)),neve=lambda x,y:K['espinho'](x,y,rr(.6,1)))[b]
    for _ in range(int(7*A)): p=acha(.6,.6); p and ex(*p)
    ok=lambda x,y:not dentro(x,y) and via(x,y)>1.6 and not agua(x,y)
    s=Peca(); [s.pedra(x,y,.04,(rr(.05,.15),rr(.05,.12),.08),PED,.3,1) for x,y in[(rr(-XN,XN),rr(YB,YT)) for _ in range(int(150*A))] if ok(x,y)]; s.fecha('miudezas')
    TC=dict(campo=[(66,130,60),(96,160,66),(150,200,86)],lua=[(56,96,116),(80,126,138),(126,170,170)],ouro=[(170,140,60),(204,172,76),(236,208,116)],rubro=[(122,132,66),(150,158,78),(186,184,98)]).get(b)
    if TC:
        lx,ly=cen.LX,cen.LY; cen.LX,cen.LY=XN,max(abs(YB),abs(YT)); tufos(int(620*A*(.25 if b=='rubro' else 1)),ok,TC); cen.LX,cen.LY=lx,ly
    if b in('campo','lua','ouro'):
        s=Peca()
        for _ in range(int(190*A)):
            x,y=rr(-XN,XN),rr(YB,YT)
            if ok(x,y): c=ran(*FLO); [s.cx(x+rr(-.3,.3),y+rr(-.2,.2),.13,.09,.09,.09,c) for _ in range(3)]
        for q in range(int(9*A)):
            u,v=rr(-XN,XN),rr(YB,YT); c=ran(*FLO)
            for _ in range(40):
                a_,d_=rr(0,6.28),2.5*math.sqrt(rr(0,1)); x,y=u+math.cos(a_)*d_*1.3,v+math.sin(a_)*d_
                if ok(x,y): s.cx(x,y,.13,.1,.1,.1,c)
        s.fecha('flores')
def anda2(anda):   # miolo: regra antiga; fora dele: tudo que não é água nem beirada
    P=[(x/2,y/2) for x in range(int(-X0*2)-1,int(X0*2)+2) for y in range(int(Y0_*2)-1,int(Y1*2)+2) if anda(x/2,y/2)]; a,b,c,d=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P); C={}
    def ok(x,y):
        if a-.3<=x<=b+.3 and c-.3<=y<=d+.3 and anda(x,y): return True
        if a+.6<x<b-.6 and c+.6<y<d-.6: return False
        if not(abs(x)<XN-.1 and YB+.4<y<YT-.9): return False
        k=(round(x*4),round(y*4)); C.__contains__(k) or C.__setitem__(k,not agua(x,y)); return C[k]
    return ok
def muda(extra):   # saídas e entradas vão para a beirada nova
    for s in extra.get('saidas',[]):
        e,(dx,dy)=MOV.get(s['para'],('',(0,0))); r=s['r']; s['r']=[r[0]+dx,r[1]+dy,r[2]+dx,r[3]+dy]
        if e in('W','E') and s['para']: s['r'][1]-=20; s['r'][3]+=20
    for k,v in extra.get('entradas',{}).items():
        if k in MOV: dx,dy=MOV[k][1]; v[0]+=dx; v[1]+=dy
    extra['off']=[(IW-W0)//2,cen.ANT]; extra['mio']=[W0,H0]; return extra
