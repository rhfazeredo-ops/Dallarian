"""Chefes de masmorra e raid, cada um com modelo próprio.  python3 chefes.py <nome> [t]
Saídas: ch_<nome>.png (11 colunas: 6 andar, 4 atacar, 1 caído) e ch_<nome>_h.png (6 colunas: a habilidade), 8 direções. Cores em cores.json.
Base orgânica do montaria.py (volumes fundidos). Gente: hum(); bichos: função própria. Pose = mãos, direção da arma, inclinação."""
import sys
NOME=sys.argv[1]; T='t' in sys.argv[2:]; _a=sys.argv; sys.argv=['montaria.py','cavalo']+(['t'] if T else [])
_s=open('montaria.py').read(); _i=_s.index("# ---- volumes fundidos"); _j=_s.index("def cavalo("); _h=_s[:_i]
Z2={}; GELO2_=open('mobs_gelo2.txt').read().split('#---MODELOS'); GELO3_=open('mobs_gelo3.txt').read().split('#---MODELOS'); GELO4_=open('mobs_gelo4.txt').read().split('#---MODELOS'); GELO5_=open('mobs_gelo5.txt').read().split('#---MODELOS'); VH3_=open('vharen3.txt').read().split('#---MODELOS'); GELO6_=open('mobs_gelo6.txt').read().split('#---MODELOS')
PXS=dict(tirano=384,nyxaros=416,aracna=304,mare=348,vharen2=384,hroth=352,remendo=352,vyrmira=448,afogado=152,arpoeiro=144,lamento=152,cavgeada=160,morsa=144,lobop=168,mamute=288,urgoth=464)
class _CB(dict): pass
CB=_CB(); exec(GELO2_[0]); exec(GELO3_[0]); exec(GELO4_[0]); exec(GELO5_[0]); exec(VH3_[0]); exec(GELO6_[0]); CB2_=dict(CB)
exec(_h.replace("PX=240 if VOO else 200 if BA in('varano','galhado') else 150","PX=%d"%(PXS.get(NOME,320)+int(__import__("os").environ.get("MAIS","0")))).replace("Z0=.6 if VOO else .6 if BA=='galhado' else .5","Z0=%s"%dict(tirano=1.0,nyxaros=1.0,aracna=.7,mare=.85,vyrmira=1.3,vharen2=1.4,afogado=.55,arpoeiro=.6,lamento=.6,cavgeada=.65,morsa=.45,lobop=.45,mamute=.8,urgoth=2.2,**Z2).get(NOME,1.25)).replace("SS=3 if VOO else 4","SS=3")+_s[_i:_j]); sys.argv=_a
NS=1
CB=dict(
 grosk=dict(pele=(178,64,52),claro=(226,166,124),couro=(116,74,48),pano=(178,150,112),metal=(150,150,164),ferro=(74,68,80),ouro=(240,190,76),vela=(246,236,210),fogo=(255,206,84),olho=(255,226,70),dente=(250,240,216),chifre=(222,206,178)),
 aracna=dict(corpo=(50,40,54),perna=(66,48,62),ver=(214,48,44),abd=(142,28,42),ouro=(236,172,64),pelo=(110,30,44),olho=(255,60,50),dente=(240,224,196),veneno=(150,240,96)),
 najtess=dict(pele=(112,190,178),claro=(196,214,166),esc=(28,106,106),nad=(206,48,50),nad2=(240,104,76),ouro=(238,180,64),olho=(255,226,70),dente=(248,244,226),gema=(60,230,140),cab=(30,84,96)),
 morvane=dict(manto=(94,46,138),manto2=(62,32,96),ouro=(232,176,66),pele=(28,18,40),chifre=(206,176,132),olho=(226,110,255),fogo=(200,96,255),fogo2=(246,206,255),pau=(206,150,58),ferro=(176,130,60),pano=(50,24,78),mao=(214,190,170),ver=(200,44,56)),
 ignaroth=dict(ferro=(64,54,62),ferro2=(94,80,88),lava=(255,122,34),lava2=(255,214,92),fogo=(255,164,48),olho=(255,240,150),ouro=(196,112,52),pedra=(74,54,56)),
 inverno=dict(gelo=(112,182,234),gelo2=(62,126,204),claro=(206,236,255),neve=(244,246,255),olho=(90,236,255),azul=(44,92,176),prata=(160,206,240),pele=(150,196,232)),
 sahrek=dict(faixa=(222,204,166),faixa2=(186,160,122),ouro=(242,184,58),turq=(40,132,140),azul=(24,92,104),olho=(210,255,250),vidro=(170,244,236),pele=(58,186,184),pele2=(126,226,216),ver=(60,220,210)),
 mare=dict(casco=(58,72,132),casco2=(40,46,94),claro=(98,104,150),cor1=(240,92,112),cor2=(248,176,96),cor3=(178,96,196),olho=(90,250,255),mad=(122,82,56),vela=(222,208,182),garra=(72,86,160),ponta=(238,136,116),osso=(150,128,120)),
 esporo=dict(chapeu=(104,50,150),chapeu2=(72,32,112),mancha=(252,204,66),talo=(214,190,190),talo2=(178,150,164),lamela=(240,92,164),raiz=(126,88,62),raiz2=(94,64,52),osso=(196,166,126),olho=(255,214,70),boca=(120,60,90),brilho=(255,220,110)),
 guardia=dict(pele=(190,168,240),cris=(142,108,222),cris2=(200,142,238),claro=(230,220,255),luz=(255,255,255),ciano=(142,196,252),ouro=(176,150,236),olho=(255,255,255),pano=(110,84,190)),
 vorgath=dict(manto=(42,92,58),manto2=(28,60,44),osso=(232,214,176),osso2=(190,166,128),fogo=(110,240,60),fogo2=(216,255,150),ferro=(80,86,90),ouro=(170,150,84),olho=(130,255,70),pano=(34,34,34),cab=(226,222,212)),
 tirano=dict(pelo=(222,222,236),claro=(240,184,72),ouro=(236,176,64),asa=(236,178,70),membr=(196,192,222),chifre=(244,190,76),raio=(120,196,255),olho=(80,170,255),garra=(240,186,74),dente=(255,250,236),crina=(240,190,84),foc=(196,196,216)),
 nyxaros=dict(pelo=(58,48,68),claro=(136,66,170),ouro=(150,64,204),asa=(48,38,56),membr=(150,58,206),chifre=(150,134,152),raio=(255,196,84),olho=(214,90,255),garra=(222,200,176),dente=(250,240,220),crina=(98,52,146),foc=(112,96,128),boca=(206,84,255),preto=(30,20,38)),
 maelor=dict(pele=(188,48,46),claro=(222,150,104),ferro=(58,56,72),ferro2=(92,92,112),ouro=(206,166,110),pano=(110,44,150),capa=(150,32,42),olho=(255,214,80),dente=(250,240,220),chifre=(226,206,170),gema=(190,90,255)),
 syrith=dict(pele=(214,204,220),claro=(240,232,240),manto=(112,46,160),manto2=(74,34,112),ouro=(222,178,112),olho=(226,80,140),dente=(250,240,250),chifre=(206,184,170),fogo=(176,84,255),pau=(170,134,96),gema=(222,170,255)),
 perjuro=dict(pele=(222,180,150),ferro=(92,98,116),ferro2=(150,158,178),ouro=(232,180,74),capa=(42,66,144),capa2=(28,42,98),pano=(176,38,48),couro=(98,64,50),barba=(196,190,196),lamina=(204,214,232),olho=(255,70,60),fogo=(255,96,70)),
 eclipsada=dict(pele=(186,168,226),cab=(230,236,252),cab2=(170,184,226),manto=(64,54,142),manto2=(44,36,104),prata=(196,210,240),pano=(108,84,196),pau=(120,112,170),olho=(190,240,255),fogo=(120,190,255),fogo2=(236,246,255)),
 regente=dict(pele=(250,206,166),cab=(238,196,96),cab2=(196,146,60),ouro=(240,184,64),ouro2=(200,132,48),pano=(188,34,46),pano2=(126,22,40),branco=(246,232,208),couro=(120,64,48),olho=(120,255,110),fogo=(255,190,60),fogo2=(255,244,190)),
 quebracla=dict(pele=(204,52,44),pele2=(150,30,36),cab=(40,32,40),osso=(236,222,186),osso2=(196,172,132),ferro=(82,78,92),ferro2=(142,140,156),couro=(110,68,48),couro2=(78,48,40),pelo=(150,112,84),ver=(140,26,36),tinta=(250,236,214),olho=(255,214,70),dente=(250,240,216),lamina=(186,190,206)),
 ignarok=dict(pele=(62,92,160),claro=(222,196,158),ferro=(62,58,72),ferro2=(196,120,246),ouro=(206,166,110),pano=(118,44,160),olho=(255,220,90),dente=(250,240,220),chifre=(218,196,166),lava=(224,160,255),lava2=(250,226,255),couro=(96,72,68)))
exec(open('chefes_gelo.txt').read().split('#---MODELOS')[0]); exec(open('mobs_gelo.txt').read().split('#---MODELOS')[0]); CB.update(CB2_)
CR=CB[NOME]; M.clear(); [M.setdefault(n,mat('b'+n,c)) for n,c in CR.items()]; CORES=list(CR.values()); BR=tuple(i for i,k in enumerate(CR) if (k in('boca','preto') and NOME=='nyxaros') or k in('olho','fogo','fogo2','lava','lava2','raio','luz','gema','brilho','veneno','ciano'))
L3=lambda a,b,u:Vector(a).lerp(Vector(b),u)
def chama(p,h,r,m,m2,f,n=5):   # labareda que se mexe
    for k in range(n): a=k*TAU/n+f*TAU; d=V3(S(a)*.35,Co(a)*.35,1); tufo(Vector(p)+V3(S(a),Co(a),0)*r*.45,d,h*(.75+.25*S(f*TAU*2+k*2)),r*.55,m,300+k,-.25)
    tufo(p,V3(.1*S(f*TAU),0,1),h*.72,r*.6,m2,310,-.2)
def lasca(a,b,r,m,n=5):   # cristal/gelo: prisma com ponta
    a,b=Vector(a),Vector(b); q=a.lerp(b,.62); C(a,q,r*.7,r,m,n); C(q,b,r,.004,m,n)
def faixa_(pts,w,m,n=(0,-1,0),g=70):   # tira de pano
    pts=[Vector(p) for p in pts]; V=[]; F=[]
    for i,p in enumerate(pts): d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); s=d.cross(Vector(n)); s=s.normalized() if s.length>.01 else V3(1,0,0); q=w*(1-.35*i/len(pts)); V+=[p-s*q,p+s*q]
    [F.append((2*i,2*i+1,2*i+3,2*i+2)) for i in range(len(pts)-1)]; poli(V,F,m,g)
def saia(c,z0,z1,r0,r1,m,m2,f,n=18,g=80,ab=.0,ey=.8):   # manto: pregas, aberto na frente se ab
    for k in range(n):
        a0,a1=[(j/n)*TAU for j in(k,k+1)]
        if ab and (abs((a0+a1)/2-math.pi)<ab): continue
        def q(a,z,r): w=1+.07*S(a*5+f*TAU)*(z1!=z); return Vector(c)+V3(S(a)*r*w,Co(a)*r*ey*w,z)
        P_=[q(a0,z0,r0),q(a1,z0,r0),q(a1,(z0+z1)/2,(r0*.42+r1*.58)),q(a0,(z0+z1)/2,(r0*.42+r1*.58)),q(a1,z1+.03*(k%2),r1),q(a0,z1+.03*((k+1)%2),r1)]
        poli(P_,[(0,1,2,3),(3,2,4,5)],m if k%2 else m2,g+k%2)
# ---- gente grande
POST=[Matrix()]
def P_(**k): return k
REP=dict(hr=(-.44,-.06,.82),hl=(.44,-.06,.82),wd=(0,-.5,1),le=0,tw=0,dz=0,cb=0,ab=0,wl=(0,-.6,.8))
def mist(a,b,u):
    o={}
    for k in REP: x,y=a.get(k,REP[k]),b.get(k,REP[k]); o[k]=tuple(L3(x,y,u)) if isinstance(x,(tuple,list)) else x+(y-x)*u
    return o
def trilha(ks,f):   # ks = [(tempo, pose)]
    for (t0,a),(t1,b) in zip(ks,ks[1:]):
        if f<=t1: u=(f-t0)/max(t1-t0,1e-6); u=u*u*(3-2*u); return mist(a,b,u)
    return mist(ks[-1][1],ks[-1][1],0)
DUAS=dict(anda=P_(hr=(-.2,-.34,1.0),hl=(.12,-.34,.78),wd=(-.35,.45,1)),
 bate=[(0,P_(hr=(-.12,-.16,1.45),hl=(.1,-.2,1.3),wd=(0,.7,1),le=-.12)),(.34,P_(hr=(-.1,-.02,1.78),hl=(.1,-.04,1.66),wd=(0,1,.25),le=-.2)),(.67,P_(hr=(-.08,-.55,.95),hl=(.1,-.42,.98),wd=(0,-1,-.12),le=.3)),(1,P_(hr=(-.08,-.5,.6),hl=(.1,-.38,.7),wd=(0,-1,-.42),le=.36))],
 mag=[(0,P_(hr=(-.12,-.3,1.3),hl=(.1,-.3,1.15),wd=(0,.3,1))),(.3,P_(hr=(-.1,-.0,1.86),hl=(.1,-.02,1.74),wd=(0,.8,.6),le=-.22,dz=.0)),(.58,P_(hr=(-.1,.0,1.9),hl=(.1,-.02,1.78),wd=(0,.9,.5),le=-.24,dz=.34)),(.76,P_(hr=(-.08,-.56,.55),hl=(.1,-.42,.66),wd=(0,-1,-.45),le=.42)),(1,P_(hr=(-.08,-.52,.55),hl=(.1,-.4,.66),wd=(0,-1,-.42),le=.36))])
CAJ=dict(anda=P_(hr=(-.46,-.26,.98),hl=(.42,-.08,.84),wd=(-.05,-.08,1)),
 bate=[(0,P_(hr=(-.44,-.05,1.2),wd=(-.2,.2,1),hl=(.4,-.3,1.1),le=-.08)),(.34,P_(hr=(-.42,.08,1.45),wd=(-.15,.4,1),hl=(.36,-.45,1.25),le=-.12)),(.67,P_(hr=(-.24,-.62,1.2),wd=(0,-.75,.6),hl=(.42,-.05,1.0),le=.2)),(1,P_(hr=(-.24,-.58,1.1),wd=(0,-.6,.7),hl=(.42,-.05,.95),le=.18))],
 mag=[(0,P_(hr=(-.46,-.26,1.05),wd=(0,-.1,1),hl=(.46,-.26,1.05))),(.35,P_(hr=(-.5,-.2,1.5),wd=(-.1,0,1),hl=(.52,-.2,1.5),le=-.12,dz=.1,ab=1)),(.62,P_(hr=(-.5,-.12,1.8),wd=(-.1,0,1),hl=(.56,-.12,1.76),le=-.2,dz=.24,ab=1)),(.78,P_(hr=(-.42,-.5,1.0),wd=(0,-.12,1),hl=(.42,-.6,1.02),le=.24)),(1,P_(hr=(-.44,-.42,.98),wd=(0,-.1,1),hl=(.42,-.5,1.0),le=.18))])
LAN=dict(CAJ,bate=[(0,P_(hr=(-.4,.05,1.1),wd=(0,-1,.2),hl=(.05,-.4,1.12),le=-.05)),(.34,P_(hr=(-.42,.28,1.18),wd=(0,-1,.1),hl=(.05,-.2,1.16),le=-.14)),(.67,P_(hr=(-.2,-.6,1.08),wd=(0,-1,-.05),hl=(.08,-.72,1.1),le=.26)),(1,P_(hr=(-.24,-.5,1.05),wd=(0,-1,.0),hl=(.08,-.66,1.06),le=.2))])
LAM=dict(anda=P_(hr=(-.5,-.16,.74),hl=(.5,-.16,.74),wd=(-.25,-.8,-.2),wl=(.25,-.8,-.2)),
 bate=[(0,P_(hr=(-.5,.0,1.4),hl=(.5,-.1,.9),wd=(-.3,.4,1),wl=(.3,-.6,.6),tw=.35)),(.34,P_(hr=(-.46,.12,1.7),hl=(.52,.05,1.1),wd=(-.2,.8,.7),wl=(.6,.3,.7),tw=.5,le=-.12)),(.67,P_(hr=(.1,-.6,.95),hl=(.5,.1,1.4),wd=(.4,-.9,-.1),wl=(.4,.6,.8),tw=-.4,le=.24)),(1,P_(hr=(.12,-.5,.7),hl=(-.05,-.62,.95),wd=(.6,-.7,-.3),wl=(-.4,-.9,0),tw=-.2,le=.28))],
 mag=[(0,P_(hr=(-.56,-.1,1.1),hl=(.56,-.1,1.1),wd=(-.7,-.4,.6),wl=(.7,-.4,.6))),(.3,P_(hr=(-.34,-.1,1.75),hl=(.34,-.1,1.75),wd=(.35,0,1),wl=(-.35,0,1),le=-.18,dz=.12)),(.6,P_(hr=(-.62,-.08,1.15),hl=(.62,-.08,1.15),wd=(-1,-.1,.1),wl=(1,-.1,.1),tw=.8,dz=.2)),(.78,P_(hr=(-.6,-.16,1.0),hl=(.6,-.16,1.0),wd=(-1,-.2,0),wl=(1,-.2,0),tw=-.7,le=.2)),(1,P_(hr=(-.5,-.3,.8),hl=(.5,-.3,.8),wd=(-.5,-.8,-.2),wl=(.5,-.8,-.2),tw=-.3,le=.26))])
ESC=dict(anda=P_(hr=(-.5,-.12,.78),hl=(.34,-.42,1.02),wd=(-.15,-.8,.3),wl=(0,-1,0)),
 bate=[(0,P_(hr=(-.5,.05,1.4),hl=(.34,-.4,1.05),wd=(-.2,.5,1),wl=(0,-1,0))),(.34,P_(hr=(-.44,.1,1.74),hl=(.4,-.3,1.05),wd=(0,.9,.6),wl=(.2,-1,0),le=-.12)),(.67,P_(hr=(-.16,-.62,.95),hl=(.46,-.14,1.0),wd=(.1,-1,-.1),wl=(.6,-.8,0),le=.26)),(1,P_(hr=(-.16,-.52,.72),hl=(.46,-.14,1.0),wd=(.1,-.9,-.4),wl=(.6,-.8,0),le=.26))],
 mag=[(0,P_(hr=(-.5,-.1,.9),hl=(.3,-.4,1.2),wd=(-.3,-.5,.7),wl=(0,-1,0))),(.32,P_(hr=(-.52,.05,1.1),hl=(.24,-.2,1.7),wd=(-.5,.3,.8),wl=(0,-.8,.5),le=-.2,dz=.05)),(.6,P_(hr=(-.52,.08,1.2),hl=(.2,-.1,1.86),wd=(-.5,.4,.9),wl=(0,-.7,.7),le=-.24,dz=.26)),(.77,P_(hr=(-.5,.1,1.0),hl=(.14,-.56,.72),wd=(-.6,.2,.8),wl=(0,-1,-.15),le=.4)),(1,P_(hr=(-.5,.05,.95),hl=(.14,-.52,.74),wd=(-.6,.1,.7),wl=(0,-1,-.1),le=.34))])
PUN=dict(anda=P_(hr=(-.44,-.14,.8),hl=(.44,-.14,.8)),bate=[(0,P_(hr=(-.42,.05,1.2),hl=(.36,-.35,1.1),tw=.2,le=-.06)),(.34,P_(hr=(-.44,.2,1.36),hl=(.32,-.42,1.16),tw=.4,le=-.12)),(.67,P_(hr=(-.1,-.72,1.2),hl=(.42,.0,1.0),tw=-.35,le=.22)),(1,P_(hr=(-.12,-.62,1.12),hl=(.42,-.05,.95),tw=-.25,le=.18))],mag=CAJ['mag'])
def pose(J,f,mo):
    if mo=='corre':
        p=mist(J['anda'],J['anda'],0); b=.05*S(f*TAU); p['hr']=(p['hr'][0],p['hr'][1]+b,p['hr'][2]+.02*Co(f*TAU*2)); p['hl']=(p['hl'][0],p['hl'][1]-(b if J is not DUAS else -b),p['hl'][2]+.02*Co(f*TAU*2)); p['tw']+=.1*S(f*TAU); p['dz']=.03*abs(S(f*TAU)); p['le']=.1
        if NOME in('peregrino','sineiro'): p['hr']=(p['hr'][0],p['hr'][1]+3*b,p['hr'][2]+.03*Co(f*TAU)); p['hl']=(p['hl'][0],p['hl'][1]-4*b,p['hl'][2]); p['tw']+=.1*S(f*TAU); p['le']=.26; p['dz']=.05*abs(S(f*TAU))
        return p
    if mo=='pose': p=mist(J['anda'],J['anda'],0); w=.012*S(f*TAU); p.update(hr=(-.5,-.06,.74+w),hl=(.5,-.06,.74+w)); return p
    if mo=='bate': return trilha(J['bate'],f)
    if mo=='mag': return trilha(J['mag'],f)
    if globals().get('IDLE') and not MORTO:   # parado em guarda: arma na mao como ao andar, so respirando
        p=mist(J['anda'],J['anda'],0); w=.018*S(f*TAU); p['hr']=(p['hr'][0],p['hr'][1],p['hr'][2]+w); p['hl']=(p['hl'][0],p['hl'][1],p['hl'][2]+w); return p
    p=mist(J['anda'],J['anda'],0); p.update(hr=(-.6,-.12,1.0),hl=(.6,-.1,1.0),wd=(-.12,-.15,-1),wl=(.12,-.6,-1)); return p
MORTO=0; DZ=dict(perjuro=.3,quebracla=.2,eclipsada=.4,najtess=.4,inverno=.6,vorgath=0,vharen=.4,vharen2=.2,hroth=.2,aldric=.4,ysmere=.6,isaldra=.6,elyra=.4,malvek=.5).get(NOME,1)   # pulo menor de quem encosta no alto do quadro
class Q_: pass
def hum(f,mo,J,larg=1.0,barr=0.,pern=1,br=1.0,tag='pele',mb='pele',perna='pano',pe='couro',ox=0,cau=None,pz=.78):
    """monta tronco, braços e pernas em PR; devolve pontos (cabeça, mãos, ombros, quadril) já com inclinação e giro"""
    p=pose(J,f,mo); q=Q_(); q.p=p; ca,sa=Co(p['le']),S(p['le']); ct,st=Co(p['tw']),S(p['tw']); dz=p['dz']*DZ
    def g(x,y,z):   # ponto do tronco -> mundo
        x,y=x*ct-y*st,x*st+y*ct; z-=pz; y,z=y*ca-z*sa,y*sa*-1*-1+z*ca if False else z*ca+y*sa; return V3(x,y+0,z+pz+dz)
    q.qd=V3(0,0,dz*.7); q.g=g; q.dv=lambda v: (g(v[0],v[1],v[2]+pz)-g(0,0,pz)).normalized(); w=larg
    eli(g(0,.0,pz+.04),(.2*w,.17*w,.15),tag); eli(g(0,.0,pz+.3),(.21*w+barr*.5,.17*w+barr*.6,.2),tag); eli(g(0,.0,pz+.5),(.27*w,.18*w,.18),tag)
    if barr: eli(g(0,-.1-barr*.3,pz+.2),(.2*w+barr,.17+barr,.2+barr*.7),'claro' if 'claro' in M else tag)
    q.sh=[g(s*.29*w,0,pz+.56) for s in(-1,1)]; q.h=[g(*p['hr']),g(*p['hl'])]; q.el=[]
    for i,s in enumerate((-1,1)):
        a,b=q.sh[i],q.h[i]; l=max(.36*max(1,w*.85),(b-a).length*.505); D=(b-a); mid=(a+b)/2; hh=math.sqrt(max(0,l*l-D.length_squared/4)); ab=V3(s*.8,.55,-.45); ab=(ab-D.normalized()*ab.dot(D.normalized())).normalized(); e=mid+ab*hh; q.el.append(e)
        cap(a,e,.105*br,.088*br,mb); cap(e,b,.09*br,.072*br,mb); eli(a,(.12*br,)*3,mb); eli(b,(.075*br,)*3,mb)
    q.pe=[]
    if pern:
        for i,s in enumerate((-1,1)):
            ph=(f+(.5 if i else 0))%1; x=s*.15*w; y,al=(-.26*Co(ph*TAU),max(0,S(ph*TAU))*.16) if mo=='corre' else ((-.2 if i else .2) if mo in('bate','mag') else (-.05),0); a=V3(x,.0,pz+.02+dz); b=V3(x+s*.06*(1+barr*2),y,.07+al+(dz if dz>.2 else 0)); k=ik(a,b,pz*.52,pz*.52,-1)
            cap(a,k,.13*pern,.1*pern,perna); cap(k,b+V3(0,0,.04),.095*pern,.075*pern,perna); eli(b+V3(0,-.06,-.005),(.095*pern,.15*pern,.068),pe); q.pe.append((b,k))
    q.n=g(0,-.02,pz+.74); q.c=g(0,-.08+p['cb'],pz+.9); return q
def cabo(p,d,a,b,r,m): d=Vector(d).normalized(); C(Vector(p)-d*a,Vector(p)+d*b,r,r,m,7); return Vector(p)+d*b
def base2(d,ref=(0,0,1)):
    d=Vector(d).normalized(); r=Vector(ref); r=r if abs(d.dot(r))<.95 else V3(1,0,0); s=d.cross(r).normalized(); return d,s,s.cross(d).normalized()
def ombreira(q,m,m2,r=.15,esp=0):
    for i,s in enumerate((-1,1)):
        o=q.sh[i]+V3(s*.03,0,.05); E(o,(r*1.15,r*1.05,r*.8),m); E(o+V3(s*.02,0,-.05),(r*1.25,r*1.12,r*.42),m2)
        for k in range(esp): a=(k-(esp-1)/2)*.7; C(o+V3(s*r*.6,S(a)*r*.7,r*.4),o+V3(s*r*1.7,S(a)*r*1.5,r*1.7),r*.28,.003,m2,6)
def gola(q,m,r=.19): E(q.g(0,0,1.44),(r,r*.85,.05),m)
def cinto(q,m,m2,w=1.0,z=.84,b=0): C(q.g(0,-b*.3,z-.045),q.g(0,-b*.3,z+.045),.225*w+b,.225*w+b,m,14); E(q.g(0,-.23*w-b*1.25,z),(.075,.03,.07),m2)
# ---- cada chefe
def grosk(f,mo):
    q=hum(f,mo,DUAS,1.2,.13,1.05,1.12,perna='pano',pe='couro'); c=q.c+V3(0,-.03,.02); ra=[q.g(0,.2,.78)]
    for k in range(4): ra.append(ra[-1]+V3(.09*S(f*TAU-k),.17,-.12+.045*k))
    [cap(ra[k],ra[k+1],.095-.02*k,.075-.02*k,'pele') for k in range(4)]
    eli(c,(.165,.16,.15),'pele'); cap(c+V3(0,-.1,-.03),c+V3(0,-.3,-.06),.1,.065,'pele'); cap(c+V3(0,-.1,-.09),c+V3(0,-.25,-.115),.07,.045,'claro'); cap(q.g(0,.02,1.34),c+V3(0,.03,-.02),.17,.14,'pele'); [cap(c+V3(s*.12,.0,.02),c+V3(s*.34,.06,.13),.085,.02,'pele') for s in(-1,1)]
    funde(None); olhos(c,.085,-.14,.045,.034); [E(c+V3(s*.035,-.355,-.045),(.014,)*3,'ferro') for s in(-1,1)]; [C(c+V3(s*.05,-.26,-.09),c+V3(s*.055,-.27,-.02),.014,.002,'dente',5) for s in(-1,1)]
    E(c+V3(0,.05,.1),(.17,.17,.12),'metal'); C(c+V3(0,.05,.09),c+V3(0,.04,.12),.19,.185,'ferro',16); [fio([c+V3(s*.05,-.27,-.05),c+V3(s*(.25),-.3,-.05+k*.05)],.007,'vela',4) for s in(-1,1) for k in(-1,0,1)]; [C(c+V3(x,-.235,-.1),c+V3(x,-.245,-.035),.014,.002,'dente',5) for x in(-.07,-.025,.025,.07)]; C(c+V3(0,-.1,.17),c+V3(0,-.1,.21),.06,.06,'ouro',9); C(c+V3(0,-.1,.2),c+V3(0,-.1,.32),.036,.03,'vela',8); chama(c+V3(0,-.1,.32),.17,.05,'fogo','olho',f,4)
    cinto(q,'couro','ouro',1.18,.8,.12); saia(V3(0,0,q.p['dz']),.8,.44,.31,.36,'pano','couro',f,16,80,.0,1.0); ombreira(q,'metal','ferro',.15,3)
    for a in(-1,1):   # correntes cruzadas, elo por elo
        L_=[q.g(a*.3,-.14,1.42),q.g(a*.2,-.3,1.28),q.g(a*.02,-.42,1.12),q.g(-a*.2,-.41,.98),q.g(-a*.36,-.22,.86)]
        for u0,u1 in zip(L_,L_[1:]): [E(u0.lerp(u1,k/3),(.04,.036,.03) if k%2 else (.03,.036,.042),'ferro' if k%2 else 'metal') for k in range(3)]
    C(q.g(0,-.42,1.12),q.g(0,-.46,1.12),.07,.07,'ferro',10)
    for s in(0,1): C(q.h[s].lerp(q.el[s],.25),q.h[s].lerp(q.el[s],.6),.095,.1,'couro',9)
    d,s,u=base2(q.dv(q.p['wd']),(1,0,0)); t=cabo(q.h[0],d,.5,.78,.034,'couro'); e=d.cross(s) if abs(s.x)<.5 else u; e=(V3(1,0,0).cross(d)).normalized(); E(t,(.09,.09,.09),'ferro')
    for z in(-1,1): P=[t,t+e*z*.2-d*.0,t+e*z*.4-d*.07,t+e*z*.56-d*.2]; [C(P[k],P[k+1],(.075,.06,.045)[k],(.06,.045,.004)[k],'metal' if k else 'ferro',7) for k in range(3)]
    C(t-d*.12,t+d*.12,.06,.06,'ouro',8)
def aracna(f,mo):
    er=0; av=0
    if mo=='bate': er=(.35,.75,.1,-.05)[min(3,int(f*3.99))]; av=(.0,.1,-.32,-.2)[min(3,int(f*3.99))]
    if mo=='mag': er=(.2,.6,.9,1,.25,.05)[min(5,int(f*5.99))]
    z=.5+.03*S(f*TAU*2)*(mo=='corre')+er*.14; t=V3(0,-.18+av,z+er*.16); a=V3(0,.54+av*.4,z+.28-er*.12+(.12 if mo=='mag' else 0)); h=V3(0,-.5+av,z+er*.34)
    eli(t,(.27,.3,.19),'corpo'); eli(h,(.19,.18,.16),'corpo'); eli(a,(.48,.56,.45),'abd'); cap(t,a,.13,.16,'corpo')
    def pin(p,n,tg):
        tg=tg.astype('<U8').copy(); y=p[:,1]-a.y; x=np.abs(p[:,0]); zz=p[:,2]-a.z; m=(zz>.02)&(p[:,1]>a.y-.42)
        tg[m&(np.abs(x-.13-.1*np.cos(y*11))<.035)]='ouro'; tg[m&(x<.05)&((y*3.2+.1)%1<.22)]='ouro'; tg[(np.abs(np.arctan2(p[:,0],zz+.05)*2.2%1-.5)<.07)&m&(y>-.2)]='ouro'; return tg
    funde(pin,.07,.026)
    for k in range(7): an=(k-3)*.36; C(h+V3(S(an)*.14,.05,.1),h+V3(S(an)*(.36 if k%2 else .3),.1,.24+.2*Co(an)+(.07 if k%2==0 else 0)),.036,.003,'ouro',6)
    [E(h+V3(x,-.16+.02*abs(x)*4,y),(r,r*.7,r),'olho') for x,y,r in((-.05,.05,.036),(.05,.05,.036),(-.12,.04,.027),(.12,.04,.027),(-.035,.0+.12,.022),(.035,.12,.022),(-.09,.11,.02),(.09,.11,.02))]
    for s in(-1,1): ab=.05*S(f*TAU)+er*.06; P=[h+V3(s*.07,-.14,-.06),h+V3(s*(.1+ab),-.24,-.12),h+V3(s*(.04+ab),-.27,-.27)]; C(P[0],P[1],.05,.042,'ver',7); C(P[1],P[2],.036,.003,'dente',6); E(P[2]+V3(0,0,-.03),(.018,.018,.026),'veneno') if mo!='corre' else 0
    for i in range(4):
        for s in(-1,1):
            ph=(f+(i%2)*.5+(.5 if s>0 else 0))%1; mv=mo=='corre'; b=(i-1.5)*.62-.02; o=t+V3(s*.2,(i-1.5)*.13,.0); fy=b+(-.15*Co(ph*TAU) if mv else 0); al=max(0,S(ph*TAU))*.18 if mv else 0; fx=s*(1.0-.12*abs(i-1.5)); pf=V3(fx,fy+av*.3,al)
            if i==0 and er>.15: pf=V3(s*(.5+.1*er),-.95+av*.8,.35+er*1.5); 
            if i==1 and mo=='mag' and er>.5: pf=V3(s*.9,-.75,.2+er*.75)
            k=o+(pf-o)*.42+V3(s*.06,0,.5+.1*(i in(1,2))); k2=k.lerp(pf,.55)+V3(s*.08,0,.1); C(o,k,.07,.055,'perna',8); E(k,(.075,)*3,'corpo'); C(k+V3(0,0,.02),k+V3(s*.09,0,.15),.04,.003,'ver',5); C(k,k2,.055,.042,'corpo',8); C(k2,k2+V3(s*.08,0,.1),.03,.003,'ver',5); C(k.lerp(k2,.2)-V3(0,.03,0),k2-V3(0,.03,0),.036,.03,'ver',5); E(k2,(.05,)*3,'corpo'); C(k2,pf,.042,.008,'perna',7)
            [tufo(k.lerp(k2,u),V3(s*.6,0,.9),.12,.02,'pelo',5+i) for u in(.2,.5,.8)]
    for k in range(16): an=k*TAU/16; tufo(a+V3(S(an)*.36,.2+.05*(k%2),Co(an)*.33),V3(S(an),.7,Co(an)),.2,.045,'pelo',20+k%3,.2)
    C(a+V3(0,.48,-.08),a+V3(0,.66,-.1),.08,.02,'ver',8)
def najtess(f,mo):
    q=hum(f,mo,LAN,.92,0,0,.92,ox=0,pz=.92); w=f*TAU; P=[q.g(0,0,.98),V3(.0,.02,.62),V3(.08*S(w),-.12,.3),V3(.3,.06,.17),V3(.36,.42,.15),V3(.02,.62,.15),V3(-.36,.5,.14),V3(-.52,.16+.05*S(w),.13),V3(-.5+.05*S(w),-.2,.12),V3(-.3+.08*S(w+1),-.46,.14),V3(-.12+.1*S(w+2),-.62,.24)]; r=[.19,.2,.21,.2,.185,.165,.14,.115,.085,.055,.02]
    if mo=='corre': P=[P[0]]+[p+V3(.09*S(w-k*.9),0,0) for k,p in enumerate(P[1:])]
    [cap(P[k],P[k+1],r[k],r[k+1],'cauda') for k in range(10)]; c=q.c; eli(c,(.125,.14,.145),'pele'); eli(c+V3(0,-.1,-.05),(.08,.07,.06),'pele'); cap(q.n+V3(0,0,-.08),c,.075,.07,'pele')
    if 1: eli(q.g(-.09,-.13,1.36),(.095,.085,.09),'pele'); eli(q.g(.09,-.13,1.36),(.095,.085,.09),'pele')
    def pin(p,n,tg): tg=tg.astype('<U8').copy(); e=tg=='cauda'; s_=np.sin(p[:,0]*30)*np.sin(p[:,1]*30+p[:,2]*38); tg[e]='esc'; tg[e&(s_>.45)]='pele'; tg[e&(n[:,2]<-.2)|(e&(n[:,1]<-.75)&(p[:,2]<.85)&(p[:,2]>.3))]='claro'; return tg
    funde(pin); olhos(c,.06,-.125,.03,.03); [C(c+V3(s*.03,-.155,-.075),c+V3(s*.03,-.15,-.14),.012,.002,'dente',5) for s in(-1,1)]
    for k in range(7): a=(k-3)*.4; pena(c+V3(S(a)*.09,.04,Co(a)*.1),V3(S(a),.55,Co(a)),.34-.03*abs(k-3),.06,V3(0,-1,.2),'nad' if k%2 else 'nad2',k%2)
    for s in(-1,1): [pena(c+V3(s*.11,.0,-.02),V3(s,.25+.3*k,.45-.45*k),.24,.05,V3(0,-1,.2),'nad2' if k%2 else 'nad',4+k) for k in range(3)]; [pena(q.el[(s+1)//2],V3(s*.8,.6,-.5+k*.5),.26,.05,V3(0,0,1),'nad',8+k) for k in range(3)]
    for k in range(3,10): pena(P[k]+V3(0,0,r[k]*.8),V3(0,.0,1)+(P[k+1]-P[k]).normalized()*.7 if k<10 else V3(0,0,1),.2-.012*k,.06,V3(1,0,0),'nad' if k%2 else 'nad2',12+k%2)
    [pena(P[10],V3(-.4+.4*k,-1,.5),.3,.07,V3(0,0,1),'nad2' if k%2 else 'nad',16+k) for k in range(3)]
    [E(q.g(s*.09,-.19,1.37),(.095,.05,.07),'ouro') for s in(-1,1)]; gola(q,'ouro',.17); E(q.g(0,-.16,1.44),(.045,.03,.045),'gema'); C(q.g(0,0,.9),q.g(0,0,.99),.2,.185,'ouro',14); E(q.g(0,-.2,.94),(.05,.03,.05),'gema'); [C(q.h[s].lerp(q.el[s],.2),q.h[s].lerp(q.el[s],.55),.085,.092,'ouro',9) for s in(0,1)]
    [C(c+V3(x,.02,.12),c+V3(x*1.5,.0,.3-abs(x)),.03,.004,'ouro',6) for x in(-.09,0,.09)]
    d,s,u=base2(q.dv(q.p['wd']),(1,0,0)); s=V3(1,0,0) if abs(d.x)<.8 else V3(0,1,0); t=cabo(q.h[0],d,.75,.72,.028,'ouro'); E(t,(.05,)*3,'gema'); C(t-s*.2,t+s*.2,.03,.03,'ouro',7)
    for k in(-1,0,1): b=t+s*k*.2; C(b,b+d*(.3 if k else .42),.034,.022,'ouro',6); C(b+d*(.26 if k else .38),b+d*(.44 if k else .58),.06,.003,'ouro',6)
def cabeca_osso(c,m='osso',m2='osso2',e=1.0): eli(c+V3(0,.02,.03),(.125*e,.14*e,.13*e),m); eli(c+V3(0,-.08,-.06),(.075*e,.07*e,.07*e),m); eli(c+V3(0,-.085,-.13),(.06*e,.05*e,.03*e),m2)
def morvane(f,mo):
    q=hum(f,mo,CAJ,.95,0,0,.95,'manto','manto',pz=.8); c=q.c; eli(c,(.12,.13,.14),'pele'); funde(None)
    saia(q.qd,.95,.04,.2,.5,'manto','manto2',f,20,80,.0,.86); Z=q.p['dz']*.7; pts=lambda x,y:[q.g(x,-.21-y,1.3),V3(x,-.255-y,.93+Z),V3(x*1.15,-.38-y,.58+Z),V3(x*1.35,-.49-y,.1+Z)]; faixa_(pts(0,0),.15,'pano'); [faixa_(pts(s*.13,.012),.034,'ouro') for s in(-1,1)]; [E(p,(.045,.02,.055),'ouro') and E(p+V3(0,-.02,0),(.022,.014,.025),'ver') for p in(L3(pts(0,.02)[1],pts(0,.02)[2],.1),L3(pts(0,.02)[2],pts(0,.02)[3],.1),L3(pts(0,.02)[2],pts(0,.02)[3],.6))]
    for k in range(20):
        a=k*TAU/20; C(V3(S(a)*.51,Co(a)*.44,.06+q.p['dz']*.7),V3(S(a+.32)*.51,Co(a+.32)*.44,.06+q.p['dz']*.7),.026,.026,'ouro',5)
    # capuz com chifres
    for k in range(9): a=(k-4)*.42; pena(c+V3(S(a)*.12,.1,Co(a)*.12+.02),V3(S(a)*.5,-1,Co(a)*.25),.25,.075,V3(S(a),0,Co(a)),'manto' if k%2 else 'manto2',30+k%2,.2)
    E(c+V3(0,.07,.03),(.17,.15,.19),'manto2'); saia(q.g(0,.0,0)*1,1.5,1.2,.16,.34,'manto2','manto',f,16,90,.0,.9); olhos(c,.05,-.125,.02,.026); [E(c+V3(S(a)*.135,-.09,Co(a)*.16+.01),(.022,.022,.026),'ouro') for a in[k*.3-1.8 for k in range(13)]]
    for s in(-1,1): P=[c+V3(s*.12,.03,.12),c+V3(s*.28,.05,.22),c+V3(s*.36,-.02,.4),c+V3(s*.26,-.1,.54)]; [C(P[k],P[k+1],.05-.014*k,.036-.0115*k,'chifre',8) for k in range(3)]; E(P[1],(.045,)*3,'ouro')
    for i,s in enumerate((-1,1)): d=(q.h[i]-q.el[i]).normalized(); C(q.el[i],q.h[i]-d*.03,.1,.17,'manto2',12); C(q.h[i]-d*.05,q.h[i]-d*.01,.175,.175,'ouro',12); E(q.h[i]+d*.03,(.06,.06,.055),'mao'); [C(q.h[i]+d*.05,q.h[i]+d*.15+V3(z*.045,0,-.03),.02,.007,'mao',5) for z in(-1,0,1)]
    [C(q.sh[i]+V3(s*.02,0,.05),q.sh[i]+V3(s*.16,0,.02),.12,.05,'ouro',9) for i,s in enumerate((-1,1))]; E(q.g(0,-.2,1.32),(.06,.03,.075),'ouro'); E(q.g(0,-.225,1.32),(.03,.02,.04),'fogo')
    d=q.dv(q.p['wd']); t=cabo(q.h[0],d,.9,.75,.03,'pau'); C(t,t+d*.05,.07,.05,'ouro',8); s=V3(1,0,0) if abs(d.x)<.8 else V3(0,1,0); P=[t+d*.05,t+d*.24-s*.1,t+d*.32+s*.06,t+d*.2+s*.22]; fio(P,.026,'ouro'); sw=.06*S(f*TAU); b=P[3]+V3(sw,0,-.3); fio([P[3],b+V3(0,0,.1)],.011,'ferro',4); E(b,(.09,.09,.075),'ouro'); C(b+V3(0,0,.05),b+V3(0,0,.12),.07,.02,'ouro',8); chama(b+V3(0,0,.06),.32+.14*q.p['ab'],.085,'fogo','fogo2',f)
    if mo in('mag','bate'): chama(q.h[1]+V3(0,-.03,.05),.2+.22*q.p['ab'],.08,'fogo','fogo2',f+.3)
def veia(p,k=9,t=.1): x=np.sin(p[:,0]*k+np.sin(p[:,2]*k*.8)*1.6)+np.sin(p[:,2]*k*.9+np.sin(p[:,1]*k)*1.4); return np.abs(x)<t*2
def ignaroth(f,mo):
    q=hum(f,mo,DUAS,1.42,.02,1.3,1.42,'pedra','pedra','pedra','ferro'); c=q.c+V3(0,-.02,.0); eli(c,(.14,.15,.15),'pedra')
    def pin(p,n,tg): tg=tg.astype('<U8').copy(); v=veia(p); tg[(tg!='ferro')&v]='lava'; tg[(tg!='ferro')&veia(p,9,.035)]='lava2'; return tg
    funde(pin,.05,.024)
    # peitoral, saiote e capacete de ferro
    for z,r,m in((1.36,.33,'ferro'),(1.22,.31,'ferro2'),(1.08,.27,'ferro')): E(q.g(0,-.06,z),(r*1.18,r*.86,.1),m)
    E(q.g(0,-.31,1.26),(.1,.05,.1),'lava2'); C(q.g(0,-.28,1.26),q.g(0,-.33,1.26),.14,.12,'ouro',10); cinto(q,'ferro','lava2',1.4,.86)
    for k in range(10): a=k*TAU/10; pena(q.g(S(a)*.29,Co(a)*.24,.84),V3(S(a)*.35,Co(a)*.35,-1),.34,.11,V3(S(a),Co(a),.2),'ferro2' if k%2 else 'ferro',40+k%2)
    ombreira(q,'ferro','ferro2',.23,3); [E(q.sh[i]+V3(s*.1,-.18,.06),(.06,.03,.06),'lava') for i,s in enumerate((-1,1))]
    for i in(0,1): C(q.h[i].lerp(q.el[i],.12),q.h[i].lerp(q.el[i],.62),.13,.155,'ferro',9); E(q.h[i],(.11,)*3,'ferro2'); E(q.pe[i][1]+V3(0,-.07,0),(.12,.08,.13),'ferro2')
    E(c+V3(0,.03,.07),(.175,.18,.15),'ferro'); C(c+V3(0,-.12,.2),c+V3(0,.16,.24),.035,.035,'ouro',6); [C(c+V3(s*.13,0,.1),c+V3(s*.3,-.06,.2),.05,.034,'ferro2',7) or C(c+V3(s*.3,-.06,.2),c+V3(s*.34,-.14,.4),.034,.003,'ferro2',7) for s in(-1,1)]
    olhos(c,.06,-.145,.01,.032); E(c+V3(0,-.13,.07),(.15,.05,.03),'ferro2')
    for r_ in range(3):
        for k in range(6-r_): a=(k-(5-r_)/2)*.42; tufo(c+V3(S(a)*.12,-.1-.02*r_,-.05-.02*r_),V3(S(a)*.5,-.45,-1),(.32+.1*r_)*(1+.12*S(f*TAU+k*1.7)),.055,('lava','fogo','lava2')[(k+r_)%3],50+r_,-.12)
    chama(c+V3(0,.05,.2),.26,.1,'lava','lava2',f)
    d=q.dv(q.p['wd']); t=cabo(q.h[0],d,.55,.66,.045,'ferro2'); s=V3(1,0,0).cross(d).normalized(); r=V3(1,0,0)
    mt=Matrix((( *d,),(*s,),(*r,))).transposed().to_4x4(); hm=lambda p,e,m: novo(malha('cubo',lambda:bpy.ops.mesh.primitive_cube_add(size=1)),m,Matrix.Translation(p)@mt@Matrix.Diagonal((*e,1)))
    hm(t+d*.05,(.3,.5,.3),'ferro'); [hm(t+d*.05+s*z*.27,(.36,.1,.36),'ferro2') for z in(-1,1)]; [hm(t+d*.05+s*z*.33,(.24,.05,.24),'lava') for z in(-1,1)]; hm(t+d*.05,(.31,.16,.31),'lava'); hm(t+d*.05,(.1,.52,.31),'ouro')
def inverno(f,mo):
    q=hum(f,mo,DUAS,1.3,0,1.15,1.25,'gelo','gelo','gelo','gelo2'); c=q.c; eli(c,(.135,.14,.15),'pele')
    def pin(p,n,tg): tg=tg.astype('<U8').copy(); fc=np.sin(p[:,0]*17+p[:,2]*9)*np.sin(p[:,1]*13-p[:,2]*15); g_=tg=='gelo'; tg[g_&(fc>.5)]='claro'; tg[g_&(fc<-.55)]='gelo2'; return tg
    funde(pin,.03,.024); olhos(c,.055,-.13,.03,.03); E(c+V3(0,-.13,.07),(.12,.035,.02),'neve'); E(c+V3(0,-.15,-.02),(.03,.04,.035),'gelo')
    for r_ in range(4):
        for k in range(7-r_): a=(k-(6-r_)/2)*.36; tufo(c+V3(S(a)*.12,-.1-.015*r_,-.05-.035*r_),V3(S(a)*.32,-.3,-1),.26+.13*r_,.055,('neve','claro')[(k+r_)%2],50+r_,.05)
    [tufo(c+V3(S(a)*.12,.06+Co(a)*.06,.05),V3(S(a)*.5,.6,-1),.4,.07,'neve' if k%2 else 'claro',60+k%2,.2) for k,a in enumerate((-1.4,-.9,-.4,.0,.4,.9,1.4))]
    C(c+V3(0,.0,.09),c+V3(0,.0,.16),.155,.165,'prata',14); [lasca(c+V3(S(a)*.14,Co(a)*.14,.14),c+V3(S(a)*.2,Co(a)*.2,.34+(.16 if k%2==0 else .02)),.045,'claro' if k%2 else 'gelo',5) for k,a in enumerate(j*TAU/9+math.pi for j in range(9))]
    # capa de pele e ombros de gelo
    for k in range(16): a=k*TAU/16; tufo(q.g(S(a)*.24,Co(a)*.18,1.46),V3(S(a),Co(a),-.5),.22,.08,'neve' if k%2 else 'claro',70+k%2,.3)
    bx=.05*S(f*TAU); V=[q.g(-.36,.14,1.42),q.g(0,.2,1.44),q.g(.36,.14,1.42),V3(-.5,.36+bx,.8),V3(0,.5+bx,.8),V3(.5,.36+bx,.8),V3(-.5,.5+bx,.1),V3(0,.64+bx,.06),V3(.5,.5+bx,.1)]; poli(V,[(0,1,4,3),(1,2,5,4),(3,4,7,6),(4,5,8,7)],'azul',75); [tufo(V3(-.5+k*.143,.48+bx+.14*(1-abs(k-3.5)/3.5),.13),V3(0,.3,-1),.12,.075,'neve',76) for k in range(8)]
    for i,s in enumerate((-1,1)): o=q.sh[i]; [lasca(o+V3(s*x,y,.0),o+V3(s*(x+.1+.09*k),y*1.7,.3-.05*k),.085-.012*k,('gelo','claro','gelo2')[k],5) for k,(x,y) in enumerate(((.0,.0),(.09,-.09),(.1,.1)))]; C(q.h[i].lerp(q.el[i],.15),q.h[i].lerp(q.el[i],.55),.12,.14,'prata',8); lasca(q.el[i],q.el[i]+V3(s*.12,.2,.02),.06,'claro')
    cinto(q,'prata','olho',1.3,.84); saia(q.qd,.86,.05,.27,.47,'gelo','gelo2',f,16,80,.0,.9); [lasca(q.qd+V3(S(a)*.27,Co(a)*.24,.84),q.qd+V3(S(a)*.47,Co(a)*.43,.2+.1*(k%2)),.09,'claro' if k%2 else 'prata',4) for k,a in enumerate(j*TAU/9 for j in range(9))]
    d=q.dv(q.p['wd']); t=cabo(q.h[0],d,.6,.62,.036,'prata'); s=V3(1,0,0).cross(d).normalized()
    for z,e in((1,1.0),(-1,.72)):
        for k in(-1,0,1): lasca(t+s*z*.03+d*k*.07,t+s*z*.42*e+d*k*.3*e,.09,('gelo2','claro','gelo')[k+1],5)
        poli([t+s*z*.1-d*.12+V3(.05,0,0),t+s*z*.1+d*.12+V3(.05,0,0),t+s*z*.44*e+d*.32*e,t+s*z*.5*e,t+s*z*.44*e-d*.32*e,t+s*z*.1-d*.12-V3(.05,0,0),t+s*z*.1+d*.12-V3(.05,0,0)],[(0,1,2,3,4),(5,6,2,3,4)],'gelo',44+z)
    lasca(t,t+d*.3,.06,'claro'); E(t,(.075,)*3,'olho')
def sahrek(f,mo):
    q=hum(f,mo,CAJ,1.0,0,.95,1.0,'faixa','faixa','faixa','faixa2'); c=q.c+V3(0,0,.02); eli(c,(.12,.13,.15),'mask')
    def pin(p,n,tg): tg=tg.astype('<U8').copy(); m=tg!='mask'; l=np.sin(p[:,2]*46+p[:,0]*9+np.sin(p[:,1]*8)*2)>.62; v=np.sin(p[:,2]*15+p[:,0]*6+np.sin(p[:,1]*8)*1.5); tg[m]='faixa'; tg[m&(np.sin(p[:,2]*60+p[:,0]*24)>.7)]='faixa2'; fc=np.sin(p[:,0]*23+p[:,2]*13)*np.sin(p[:,1]*17-p[:,2]*19); u=m&((v>.1)|(np.abs(p[:,0])>.42)); tg[u]='pele'; tg[u&(fc>.45)]='pele2'; tg[~m]='pele'; tg[(~m)&(fc>.45)]='pele2'; return tg
    funde(pin); olhos(c,.052,-.125,.03,.026); [E(c+V3(s*.055,-.118,.06),(.045,.02,.01),'azul') for s in(-1,1)]; C(c+V3(0,-.12,-.12),c+V3(0,-.15,-.3),.026,.034,'azul',7)
    # nemes listrado
    for k in range(13): a=(k-6)*.37; m='turq' if k%2 else 'ouro'; b=c+V3(S(a)*.125,.03+.06*Co(a)*0,.12*abs(Co(a))+.06); s=1 if a>0 else -1; pena(b,V3(S(a)*1.0,.12,-.55-.4*abs(S(a))),.38 if abs(k-6)>1 else .26,.06,V3(S(a)*.4,-1,.3),m,30+k%3,.25); pena(b+V3(0,.09,0),V3(S(a)*.7,.55,-1),.42,.075,V3(S(a)*.5,1,.4),m,34+k%3,.1)
    E(c+V3(0,.04,.09),(.155,.15,.12),'ouro'); C(c+V3(0,-.1,.08),c+V3(0,-.1,.12),.09,.1,'turq',10); C(c+V3(0,-.13,.14),c+V3(0,-.17,.3),.03,.034,'ouro',6); E(c+V3(0,-.18,.31),(.05,.035,.06),'ouro'); E(c+V3(0,-.215,.32),(.018,.01,.018),'ver')
    for z,r,m in((1.42,.25,'ouro'),(1.385,.275,'turq'),(1.35,.295,'azul'),(1.315,.3,'ouro')): E(q.g(0,-.02,z),(r*1.05,r*.74,.032),m)
    E(q.g(0,-.23,1.27),(.075,.03,.05),'turq'); [pena(q.g(0,-.235,1.27),V3(s,0,.35),.24,.05,V3(0,-1,0),'ouro',37) for s in(-1,1)]
    cinto(q,'ouro','turq',1.0,.84); faixa_([q.g(0,-.24,.82),V3(0,-.28,.55),V3(0,-.3,.22)],.11,'azul'); faixa_([q.g(0,-.25,.82),V3(0,-.29,.55),V3(0,-.31,.24)],.05,'ouro',g=71)
    for s in(-1,1): faixa_([q.g(s*.17,-.17,.82),V3(s*.24,-.2,.6),V3(s*.27,-.22,.38)],.09,'turq',g=72); w=.09*S(f*TAU+s); faixa_([q.el[(s+1)//2],q.el[(s+1)//2]+V3(s*.08,.2,-.15),q.el[(s+1)//2]+V3(s*.12+w,.42,-.2),q.el[(s+1)//2]+V3(s*.1+w*2,.62,-.34)],.05,'faixa',(1,0,0),73)
    for i in(0,1): C(q.h[i].lerp(q.el[i],.15),q.h[i].lerp(q.el[i],.5),.085,.095,'ouro',9); C(q.h[i].lerp(q.el[i],.28),q.h[i].lerp(q.el[i],.38),.1,.1,'turq',9); C(q.pe[i][0]+V3(0,0,.08),q.pe[i][0]+V3(0,0,.17),.1,.1,'ouro',9)
    d=q.dv(q.p['wd']); t=cabo(q.h[0],d,.72,.62,.028,'ouro'); s=V3(1,0,0) if abs(d.x)<.8 else V3(0,1,0); [C(q.h[0]+d*u,q.h[0]+d*(u+.07),.036,.036,'azul',7) for u in(-.6,-.42,-.24,.2,.38)]; P=[t]+[t+d*(.2+.17*S(a))+s*(.17-.17*Co(a)) for a in(-.4,.5,1.4,2.3,3.1,3.7)]; [C(P[k],P[k+1],.036,.034,'azul' if k%2 else 'ouro',7) for k in range(6)]; E(t+d*.2+s*.17,(.06,)*3,'olho')
    ab=q.p['ab']
    for k in range(6): a=k*TAU/6+f*TAU/6*(1 if mo=='corre' else 2); r=.72+.1*S(k*2)+.12*ab; z=.95+.22*S(k*2.4)+.35*ab; o=V3(S(a)*r,Co(a)*r,z); lasca(o-V3(0,0,.1),o+V3(.05*S(a),0,.16+.1*ab),.055,'vidro',4)
def mare(f,mo):
    e=dict(bate=(.5,.9,.1,0),mag=(.2,.55,.9,1,.1,0)).get(mo,(0,)); e=e[min(len(e)-1,int(f*(len(e)-.01)))]; av=-.22 if mo=='bate' and f>.5 else 0; z=.52+.03*S(f*TAU*2)*(mo=='corre')+.12*e*(mo=='mag'); b=V3(0,av,z)
    eli(b,(.7,.5,.26),'casco'); eli(b+V3(0,.04,.12),(.58,.42,.26),'casco'); eli(b+V3(0,-.3,-.02),(.42,.2,.15),'claro')
    def pin(p,n,tg): tg=tg.astype('<U8').copy(); k=(tg=='casco'); s_=np.sin(p[:,0]*13)*np.sin(p[:,1]*13); tg[k&(s_>.6)]='claro'; tg[k&(s_<-.35)]='casco2'; tg[k&(p[:,2]<b.z-.1)]='claro'; return tg
    funde(pin,.06,.028); [C(b+V3(S(a)*.68,Co(a)*.48,.0),b+V3(S(a)*.86,Co(a)*.62,.06),.07,.004,'ponta',6) for a in[k*TAU/14 for k in range(14)] if Co(a)>-.6]
    for s in(-1,1): p=b+V3(s*.14,-.42,.12); t=p+V3(s*.04,-.05,.22); C(p,t,.04,.034,'casco2',7); E(t,(.065,.06,.065),'casco2'); E(t+V3(0,-.045,.01),(.045,.035,.045),'olho')
    [C(b+V3(k*.07,-.47,-.04),b+V3(k*.06,-.52,-.18),.032,.004,'osso',5) for k in(-2,-1,0,1,2)]
    for x,y,h,m in((-.3,.05,.42,'cor1'),(-.42,.22,.3,'cor2'),(.36,.18,.4,'cor3'),(.44,-.02,.26,'cor1'),(-.12,.3,.3,'cor3'),(.2,.34,.28,'cor2')):
        o=b+V3(x,y,.3)
        for k in range(5): a=k*1.3+x*9; d=V3(S(a)*.55,Co(a)*.4,1).normalized(); q=o+d*h*.6; C(o,q,.05,.036,m,6); C(q,q+V3(S(a+1)*.4,Co(a+1)*.3,1).normalized()*h*.5,.036,.026,m,6); E(q+V3(S(a+1)*.4,Co(a+1)*.3,1).normalized()*h*.5,(.036,)*3,m)
    sw=.05*S(f*TAU)
    for k in range(4): C(b+V3(-.26+k*.17,.36,.12),b+V3(-.3+k*.19,.52,.44),.04,.03,'mad',6)
    C(b+V3(-.36,.47,.3),b+V3(.36,.47,.32),.034,.034,'mad',6)
    for s in(-1,1):   # cascos dos navios
        o=b+V3(s*.36,.08,.34); pr=V3(s*.5,-.05,.24); V=[o+V3(-s*.16,-.12,.0),o+V3(-s*.16,.12,.0),o+V3(-s*.2,-.16,.17),o+V3(-s*.2,.16,.17),o+pr+V3(0,0,.05),o+V3(s*.16,-.15,.17),o+V3(s*.16,.15,.17),o+V3(s*.2,0,-.02)]; poli(V,[(0,2,5,7),(7,5,4),(1,7,6,3),(7,4,6),(0,1,3,2)],'mad',62+s); poli(V,[(2,3,6,4,5)],'casco2',64+s); C(o+V3(0,0,.1),o+V3(s*.04,.02,.6),.026,.018,'mad',6); poli([o+V3(-.16,0,.55),o+V3(.18,0,.55),o+V3(.16,-.05+sw,.3),o+V3(.04,-.05+sw,.36),o+V3(-.06,-.05+sw,.26),o+V3(-.17,-.04+sw,.34)],[(0,1,2,3,4,5)],'vela',66+s)
    for i in range(3):
        for s in(-1,1): ph=(f+i*.33+(.5 if s>0 else 0))%1; mv=mo=='corre'; o=b+V3(s*.5,(i-.6)*.24,-.05); pf=V3(s*(.98+.05*i),(i-.6)*.42+(-.13*Co(ph*TAU) if mv else 0)+av*.4,max(0,S(ph*TAU))*.15 if mv else 0); k=o.lerp(pf,.5)+V3(s*.05,0,.36); C(o,k,.075,.062,'garra',8); E(k,(.07,)*3,'claro'); C(k,pf,.058,.008,'casco2',7)
    for s,g_ in((-1,1.6),(1,1.35)):
        o=b+V3(s*.5,-.28,.02); k=b+V3(s*.86,-.46,.12+.4*e); h=b+V3(s*(.62-.1*e),-.82+(-.3 if av and s<0 else 0)+.3*e,.12+1.0*e); C(o,k,.1,.085,'garra',8); E(k,(.11,)*3,'claro'); C(k,h,.09,.1,'garra',8)
        d=(V3(-s*.35,-1,.1+.9*e)).normalized(); u=V3(1,0,0); u=(u-d*u.dot(d)).normalized(); ab=.10+.2*(e>.4)+.03*S(f*TAU)
        eli(h+d*.12*g_,(.17*g_,.19*g_,.14*g_),'garra')
        for z,L_ in((s,1.0),(-s,.8)):   # z=s: dedo de fora, grande; o outro é o polegar
            P=[h+d*.1*g_+u*z*.05*g_,h+d*(.26*L_)*g_+u*z*(.17+ab*.5)*g_,h+d*(.46*L_)*g_+u*z*(.17+ab*.6)*g_,h+d*(.62*L_)*g_+u*z*(.06+ab*.45)*g_]; rr=(.12,.115,.085,.012)
            cap(P[0],P[1],rr[0]*g_,rr[1]*g_,'garra'); cap(P[1],P[2],rr[1]*g_,rr[2]*g_,'garra'); cap(P[2],P[3],rr[2]*g_*.96,rr[3]*g_,'ponta'); [C(P[1].lerp(P[2],k/2)-u*z*.07*g_,P[1].lerp(P[2],k/2)-u*z*.16*g_,.034*g_,.004,'ponta',5) for k in range(3)]
        funde(lambda p,n,tg:np.where((tg=='garra')&(np.sin(p[:,0]*21)*np.sin(p[:,1]*21+p[:,2]*17)>.72),'casco2',tg),.04,.024); [C(h+d*(.0+.08*k)*g_+V3(0,0,.12*g_),h+d*(.0+.08*k)*g_+V3(s*.05*(k-1),0,.24*g_),.04,.02,'cor1',5) for k in range(3)]
def esporo(f,mo):
    q=hum(f,mo,PUN,.8,0,0,.6,'talo','raiz',pz=.95); c=q.c+V3(0,0,.02); eli(c,(.1,.11,.13),'talo'); cap(q.n+V3(0,0,-.05),c,.055,.05,'talo'); [eli(q.g(s*.08,-.11,1.5),(.08,.07,.08),'talo') for s in(-1,1)]; funde(lambda p,n,tg:np.where((tg=='talo')&(np.sin(p[:,0]*34+np.sin(p[:,2]*12)*2)>.8)&(p[:,2]<c.z-.18),'talo2',tg)); ab=q.p['ab']; dz=q.qd
    for i,(z0,z1,r0,r1) in enumerate(((1.12,.78,.17,.4),(.86,.44,.3,.56),(.54,.05,.42,.74))):   # três babados com lamelas por baixo
        saia(dz,z0,z1,r0,r1,'talo','talo2',f+i*.2,18,80+4*i,0,.92)
        for k in range(18): a=(k+.5)*TAU/18; pena(dz+V3(S(a)*(r0*.35+r1*.65),Co(a)*(r0*.35+r1*.65)*.92,(z0*.3+z1*.7)+.02),V3(S(a)*.7,Co(a)*.7,-1),.2+.05*(k%2),.08,V3(S(a),Co(a),.5),'lamela',92+k%2,.1) if k%3 else 0
    olhos(c,.042,-.105,.02,.022); E(c+V3(0,-.108,-.055),(.026,.014,.01),'boca'); [tufo(c+V3(s*.09,.0,.0),V3(s*.7,.3,-.7),.3,.04,'lamela',34,.1) for s in(-1,1)]
    h=c+V3(0,.2,.17); R_=.6+.06*ab; H_=.34+.04*ab; n=26; an=9; V=[]; fa={}; inc=lambda x,y,z:h+V3(x,y*Co(.62)+z*S(.62),z*Co(.62)-y*S(.62))   # chapéu inclinado para trás: o rosto aparece
    for j in range(an):
        a=j/(an-1)*1.75; r=R_*S(min(a,1.57)); zz=H_*Co(a)
        for k in range(n): t=k*TAU/n; V.append(inc(S(t)*r*(1+.04*S(t*5)),Co(t)*r*.95*(1+.04*S(t*5)),zz+.03*S(t*4+1)*(j/an)))
    for j in range(an-1):
        for k in range(n): fa.setdefault('chapeu2' if j>=an-3 else 'chapeu',[]).append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
    [poli(V,F_,m,100+i) for i,(m,F_) in enumerate(fa.items())]
    for t,a,r in((0,.0,.12),(.6,.62,.1),(1.9,.7,.085),(3.0,.66,.12),(4.1,.72,.08),(5.2,.62,.1),(.1,1.15,.08),(1.2,1.2,.09),(2.4,1.18,.07),(3.6,1.18,.09),(4.7,1.2,.08),(5.7,1.16,.065)): rr=R_*S(a); E(inc(S(t)*rr,Co(t)*rr*.95,H_*Co(a)),(r,r,r*.62),'mancha',(-Co(t)*a*.8-.62,S(t)*a*.8,0))
    for k in range(30): t=k*TAU/30; poli([inc(S(t)*.1,Co(t)*.1,-.06),inc(S(t)*R_*.95,Co(t)*R_*.9,-.05),inc(S(t+.1)*R_*.88,Co(t+.1)*R_*.84,-.13),inc(S(t+.05)*.12,Co(t+.05)*.12,-.16)],[(0,1,2,3)],'lamela',90+k%2)
    for i,s in enumerate((-1,1)):   # braços de raiz com garras compridas
        d=(q.h[i]-q.el[i]).normalized(); fio([q.sh[i]+V3(0,-.05,.05),q.el[i]+V3(s*.05,.04,.06),q.h[i]+V3(0,0,.06)],.03,'raiz2',5); C(q.el[i],q.h[i],.06,.09,'raiz',7); [C(q.el[i],q.el[i]+V3(s*(.1+.05*k),.12,.12-.12*k),.03,.004,'raiz2',5) for k in range(3)]
        for k in range(4): a=(k-1.5)*.45; m1=q.h[i]+d*.13+V3(S(a)*.15,-.03,.06*Co(a)+.03); m2=m1+d*.11+V3(S(a)*.08,-.05,-.04); m3=m2+V3(S(a)*.03,-.05,-.17); C(q.h[i],m1,.036,.03,'osso',6); C(m1,m2,.03,.026,'osso',6); C(m2,m3,.026,.003,'osso',6)
    for k,(a,h_) in enumerate(((.8,.2),(2.6,.16),(4.6,.22),(5.5,.13))): p=V3(S(a)*.78,Co(a)*.7,.0); C(p,p+V3(0,0,h_),.03,.026,'talo',6); E(p+V3(0,0,h_),(.09,.09,.055),'chapeu')
def guardia(f,mo):
    q=hum(f,mo,PUN,.82,0,.82,.8,'pele','pele','pano','cris'); c=q.c; eli(c,(.105,.115,.13),'pele'); cap(q.n+V3(0,0,-.05),c,.06,.055,'pele'); [eli(q.g(s*.085,-.11,1.35),(.09,.08,.085),'pano') for s in(-1,1)]; funde(lambda p,n,tg:np.where((tg=='pele')&(np.sin(p[:,0]*19+p[:,2]*12)*np.sin(p[:,1]*15+p[:,2]*9)>.62),'claro',tg)); olhos(c,.045,-.108,.015,.024)
    E(q.g(0,-.17,1.26),(.06,.04,.075),'luz'); [lasca(q.g(S(a)*.05,-.15,1.26+Co(a)*.06),q.g(S(a)*.17,-.17,1.26+Co(a)*.17),.026,'ouro',4) for a in[k*TAU/6 for k in range(6)]]
    [lasca(q.g(s*.05,-.17,1.27),q.g(s*.17,-.13,1.46),.06,'cris',5) for s in(-1,1)]; cinto(q,'ouro','luz',.86,.88)
    for k in range(12): a=k*TAU/12; w=.03*S(f*TAU+k); lasca(q.g(S(a)*.16,Co(a)*.14,.9),q.qd+V3(S(a)*.34+w,Co(a)*.32,.42+.08*(k%2)),.085,('cris2','claro')[k%2],4)
    saia(q.qd,.9,.04,.16,.5,'cris','pano',f,16,80,0,.9); [lasca(q.qd+V3(S(a)*.3,Co(a)*.28,.55),q.qd+V3(S(a)*.5,Co(a)*.46,.06),.075,('ciano','cris2','claro','cris')[k%4],4) for k,a in enumerate((j+.5)*TAU/12 for j in range(12))]
    for i,s in enumerate((-1,1)): [lasca(q.sh[i]+V3(s*.02,0,.02),q.sh[i]+V3(s*(.16+.07*k),.03*k,.26-.13*k),.06,('cris2','ciano','cris')[k],4) for k in range(3)]; C(q.h[i].lerp(q.el[i],.15),q.h[i].lerp(q.el[i],.6),.066,.08,'ouro',8); C(q.pe[i][0]+V3(0,0,.05),q.pe[i][1],.085,.1,'cris',7); lasca(q.pe[i][1]+V3(0,-.06,-.02),q.pe[i][1]+V3(0,-.12,.16),.05,'cris2',4)
    [lasca(c+V3(S(a)*.09,.02,.08+Co(a)*.02),c+V3(S(a)*.2,.05,.22+.17*Co(a)),.034,('cris2','claro')[k%2],4) for k,a in enumerate((-1.2,-.8,-.4,0,.4,.8,1.2))]
    for k in range(7): a=(k-3)*.36; w=.04*S(f*TAU+k*.7); lasca(c+V3(S(a)*.08,.07,.03),c+V3(S(a)*.22+w,.3,-.42-.06*(k%2)),.055,('cris2','claro')[k%2],4)
    ab=q.p['ab']; fl=S(f*TAU)*.1*(mo=='corre')
    for s in(-1,1):   # asas de lascas soltas
        o=q.g(s*.12,.17,1.36)
        for k in range(8): a=1.25-.27*k+fl+.32*ab; L_=(.86,1.0,1.05,.98,.84,.68,.52,.4)[k]*(1+.1*ab); d=V3(s*Co(a),.22,S(a)); lasca(o+d*(.16+.05*ab),o+d*(.16+.05*ab+L_),.085-.004*k,('ciano','cris','cris2','claro')[k%4],4)
        for k in range(5): a=1.0-.35*k+fl+.32*ab; d=V3(s*Co(a),.14,S(a)); lasca(o+d*.1,o+d*.46,.06,('ouro','claro')[k%2],4)
    if mo in('mag','bate'): [lasca(q.h[i]-V3(0,0,.08),q.h[i]+V3(0,-.04,.2+.16*ab),.06,'ciano',4) for i in(0,1)]
def vorgath(f,mo):
    q=hum(f,mo,CAJ,.98,0,0,.62,'manto2','osso2',pz=.8); c=q.c+V3(0,-.02,.03); cabeca_osso(c,e=1.08); cap(q.n+V3(0,0,-.06),c,.045,.04,'osso2'); funde(None); [E(c+V3(s*.052,-.115,.015),(.042,.03,.042),'pano') for s in(-1,1)]; olhos(c,.052,-.14,.015,.024); E(c+V3(0,-.15,-.05),(.014,.02,.024),'pano'); [C(c+V3(k*.022,-.15,-.09),c+V3(k*.022,-.152,-.135),.01,.009,'osso',4) for k in(-2,-1,0,1,2)]
    for k in range(4): z=1.36-.085*k; [fio([q.g(0,.05,z+.02),q.g(s*.17,.0,z+.02),q.g(s*.15,-.15,z-.03),q.g(s*.03,-.19,z-.04)],.02,'osso',5) for s in(-1,1)]
    C(q.g(0,-.19,1.4),q.g(0,-.19,1.08),.024,.02,'osso2',6); saia(q.qd,1.02,.06,.22,.52,'manto','manto2',f,20,80,.0,.86); [faixa_([V3(S(a)*.44,Co(a)*.4,.32),V3(S(a)*.5,Co(a)*.45,.12),V3(S(a)*.55+.04*S(f*TAU+k),Co(a)*.5,-.02)],.07,'manto2' if k%2 else 'manto',(S(a),Co(a),0),96+k%2) for k,a in enumerate(j*TAU/12 for j in range(12))]
    cinto(q,'ouro','fogo',1.02,.98); [faixa_([q.g(s*.11,-.2,.96),V3(s*.15,-.36,.55),V3(s*.17,-.45,.16)],.05,'ouro',g=71) for s in(-1,1)]; faixa_([q.g(0,-.22,.96),V3(0,-.38,.55),V3(0,-.47,.12)],.09,'pano')
    # gola alta e ombros de caveira
    for k in range(9): a=(k-4)*.36; pena(q.g(S(a)*.2,.1*Co(a)+.04,1.42),V3(S(a)*.7,.45,1),.4,.1,V3(S(a)*.4,-1,.2),'manto' if k%2 else 'manto2',30+k%2,-.1)
    for i,s in enumerate((-1,1)): o=q.sh[i]+V3(s*.04,-.01,.06); E(o,(.14,.14,.11),'osso'); [E(o+V3(s*.03+z*.05,-.125,.0),(.03,.02,.032),'pano') for z in(-1,1)]; [C(o+V3(s*.05,y,.06),o+V3(s*.2,y*1.6,.27),.035,.003,'osso2',6) for y in(-.07,.04,.12)]; d=(q.h[i]-q.el[i]).normalized(); C(q.el[i]-d*.1,q.h[i]-d*.1,.09,.18,'manto2',11); [C(q.h[i],q.h[i]+d*.1+V3(z*.045,0,-.03),.022,.008,'osso',5) for z in(-1,0,1)]
    E(c+V3(0,.09,.02),(.17,.13,.2),'manto2'); [pena(c+V3(S(a)*.13,.07,Co(a)*.14+.03),V3(S(a)*.6,-1,Co(a)*.2),.2,.075,V3(S(a),0,Co(a)),'manto' if k%2 else 'manto2',32+k%2,.2) for k,a in enumerate((j-4)*.42 for j in range(9))]; [tufo(c+V3(s*(.09+.02*k),-.08,-.03),V3(s*.25,-.25,-1),.36-.05*k,.034,'cab',34+k,.0) for s in(-1,1) for k in(0,1)]
    C(c+V3(0,.02,.1),c+V3(0,.02,.15),.145,.15,'osso2',12); [C(c+V3(S(a)*.12,.02+Co(a)*.12,.13),c+V3(S(a)*.2,.02+Co(a)*.18,.3+(.13 if k%2==0 else 0)),.032,.003,'osso',6) for k,a in enumerate(j*TAU/9+math.pi for j in range(9))]; chama(c+V3(0,.03,.14),.3,.1,'fogo','fogo2',f)
    d=q.dv(q.p['wd']); h=q.h[0]; t=h+d*.72; w=lambda u:V3(.035*S(u*9),.02*Co(u*9),0)
    for k in range(13): u=-.88+k*.125; p=h+d*u+w(u); E(p,(.05,.05,.045),'osso' if k%2 else 'osso2'); [C(p,p+V3(z*.1,.02,.03),.02,.004,'osso2',4) for z in(-1,1)]
    fio([h+d*(-.88+k*.125)+w(-.88+k*.125) for k in range(13)],.026,'osso2',5); E(t+d*.08,(.1,.11,.1),'osso'); [E(t+d*.08+V3(z*.042,-.095,.005),(.028,.02,.03),'olho') for z in(-1,1)]; [C(t+d*.1+V3(z*.08,0,.03),t+d*.2+V3(z*.24,0,.14),.035,.003,'osso2',6) for z in(-1,1)]; chama(t+d*.16,.3+.06*q.p['ab'],.09,'fogo','fogo2',f)
    if mo in('mag','bate'): chama(q.h[1]+V3(0,-.02,.05),.2+.24*q.p['ab'],.08,'fogo','fogo2',f+.4)
def draconato(f,mo,J,larg,perna,pe,br=1.05,alt=1):   # corpo de dragão em pé: focinho, chifres e cauda
    q=hum(f,mo,J,larg,0,alt,br,'pele','pele',perna,pe); c=q.c+V3(0,-.03,.04); ra=[q.g(0,.14,.8)]
    for k in range(5): ra.append(ra[-1]+V3(.09*S(f*TAU-k*.8),.18,-.15+.05*k))
    [cap(ra[k],ra[k+1],.115-.02*k,.095-.02*k,'pele') for k in range(5)]; q.ra=ra; q.c=c
    cap(q.n+V3(0,.02,-.1),c,.1,.09,'pele'); eli(c,(.125,.14,.125),'pele'); cap(c+V3(0,-.08,-.02),c+V3(0,-.27,-.07),.09,.062,'pele'); cap(c+V3(0,-.06,-.09),c+V3(0,-.22,-.13),.06,.042,'claro'); return q
def rosto_drac(q,ch,n=3):
    c=q.c; olhos(c,.075,-.12,.04,.028); [E(c+V3(s*.075,-.1,.078),(.05,.07,.02),'pele',(.3,s*.3,0)) for s in(-1,1)]; [C(c+V3(s*.04,-.27,-.09),c+V3(s*.04,-.275,-.15),.014,.002,'dente',5) for s in(-1,1)]; [E(c+V3(s*.03,-.325,-.045),(.012,)*3,'chifre') for s in(-1,1)]
    for s in(-1,1): P=[c+V3(s*.08,.05,.08),c+V3(s*.16,.2,.15),c+V3(s*.21,.35,.2),c+V3(s*.2,.47,.3)][:n+1]; [C(P[k],P[k+1],.05-.014*k,.036-.0115*k,ch,8) for k in range(n)]; [C(c+V3(s*.11,.03+.05*k,.0-.04*k),c+V3(s*.22,.13+.06*k,.02-.05*k),.024,.003,ch,5) for k in range(3)]
    [C(q.ra[k]+V3(0,0,.07),q.ra[k]+V3(0,.07,.2-.02*k),.04,.004,ch,5) for k in range(1,5)]
def escam(p,n,tg): tg=tg.astype('<U8').copy(); e=tg=='pele'; tg[e&(n[:,1]<-.45)&(np.abs(p[:,0])<.13)&(p[:,2]<1.45)&(p[:,1]<0)]='claro'; return tg
def maelor(f,mo):
    q=draconato(f,mo,ESC,1.25,'ferro','ferro2',1.2,1.15); funde(escam); rosto_drac(q,'chifre',2); c=q.c
    for z,r,m in((1.37,.3,'ferro2'),(1.24,.285,'ferro'),(1.11,.26,'ferro2')): E(q.g(0,-.03,z),(r*1.12,r*.84,.09),m)
    E(q.g(0,-.27,1.3),(.07,.03,.09),'ouro'); E(q.g(0,-.295,1.3),(.035,.02,.05),'gema'); ombreira(q,'ferro2','ferro',.2,2); [C(q.sh[i]+V3(s*.04,0,.13),q.sh[i]+V3(s*.2,0,.13),.05,.05,'ouro',8) for i,s in enumerate((-1,1))]; cinto(q,'ouro','gema',1.24,.86); E(c+V3(0,.03,.08),(.14,.15,.08),'ferro'); C(c+V3(0,-.13,.1),c+V3(0,.1,.2),.03,.03,'ouro',6)
    for k in range(10): a=k*TAU/10; pena(q.g(S(a)*.26,Co(a)*.21,.84),V3(S(a)*.32,Co(a)*.32,-1),.4,.115,V3(S(a),Co(a),.2),'pano' if k%2 else 'ferro',40+k%2)
    for i in(0,1): C(q.h[i].lerp(q.el[i],.12),q.h[i].lerp(q.el[i],.6),.105,.13,'ferro',9); E(q.pe[i][1]+V3(0,-.06,0),(.1,.07,.11),'ouro')
    bx=.05*S(f*TAU); poli([q.g(-.3,.27,1.44),q.g(.3,.27,1.44),V3(-.42,.52+bx,.85),V3(.42,.52+bx,.85),V3(-.44,.62+bx,.46),V3(.44,.62+bx,.46)],[(0,1,3,2),(2,3,5,4)],'capa',75)
    # escudo-torre e maça
    n=q.dv(q.p['wl']); o=q.h[1]+n*.12; s=n.cross(V3(0,0,1)).normalized(); u=s.cross(n).normalized(); u=u if u.z>0 else -u
    for m,k,dn in(('ouro',1.0,.0),('ferro2',.9,.035),('ferro',.78,.06)):
        pf=[(-.36,.46),(0,.56),(.36,.46),(.4,0),(.26,-.44),(0,-.66),(-.26,-.44),(-.4,0)]; V=[o+(s*x+u*y)*k+n*dn for x,y in pf]+[o+n*(dn+.07)]; poli(V,[(i,(i+1)%8,8) for i in range(8)]+([tuple(range(7,-1,-1))] if dn==0 else []),m,45)
    b=o+n*.13; E(b,(.11,.11,.11),'gema'); [C(b+(s*S(a)+u*Co(a))*.08,b+(s*S(a)+u*Co(a))*.27+n*.03,.04,.004,'ouro',5) for a in(0,.785*2,3.14,-1.57)]
    E(q.h[0],(.1,.1,.09),'pele')
def syrith(f,mo):
    q=draconato(f,mo,CAJ,.86,'manto','manto2',.82,0); [eli(q.g(s*.085,-.11,1.35),(.09,.08,.085),'pele') for s in(-1,1)]; funde(escam); rosto_drac(q,'chifre',3); c=q.c; saia(q.qd,.96,.05,.18,.48,'manto','manto2',f,20,80,.42,.9); [E(q.g(s*.085,-.17,1.35),(.09,.045,.075),'ouro') for s in(-1,1)]; gola(q,'ouro',.15); cinto(q,'ouro','gema',.86,.95); [cap(q.g(s*.1,0,.86),V3(s*.13,-.1,.45),.1,.08,'pele') or cap(V3(s*.13,-.1,.45),V3(s*.13,-.04,.08),.075,.055,'pele') for s in(-1,1)]; funde(escam)
    for i,s in enumerate((-1,1)): d=(q.h[i]-q.el[i]).normalized(); C(q.el[i],q.h[i]-d*.05,.085,.17,'manto2',12); C(q.h[i]-d*.07,q.h[i]-d*.03,.175,.175,'ouro',12); [pena(q.sh[i],V3(s,.3*k,.5-.4*k),.27,.07,V3(0,0,1),('ouro','manto2')[k%2],36+k) for k in range(3)]
    fl=.3+.12*S(f*TAU)+.5*q.p['ab']
    for s in(-1,1):   # asas pequenas
        o=q.g(s*.1,.16,1.36); e=o+V3(s*.36,.2,.3+.3*fl); T_=[o+V3(s*.72,.34,.18+.55*fl),o+V3(s*.66,.42,-.22+.3*fl),o+V3(s*.4,.4,-.42),o+V3(s*.06,.2,-.3)]; C(o,e,.036,.03,'pele',6); [C(e,t,.022,.006,'pele',5) for t in T_[:3]]; poli([e]+T_+[o],[(0,1,2),(0,2,3),(0,3,4,5)],'manto2',46); C(e,e+V3(s*.02,-.04,.13),.022,.003,'chifre',5)
    d=q.dv(q.p['wd']); t=cabo(q.h[0],d,.9,.7,.028,'pau'); s=V3(1,0,0) if abs(d.x)<.8 else V3(0,1,0); [fio([t-d*.06,t+s*z*.13+d*.05,t+s*z*.17+d*.22,t+s*z*.06+d*.38],.028,'ouro') for z in(-1,1)]; r=.1+.03*q.p['ab']; C(t+d*.02,t+d*.2,.01,r,'fogo',5); C(t+d*.2,t+d*.5,r,.004,'fogo',5); lasca(t+d*.12-V3(0,r*.7,0),t+d*.4-V3(0,r*.4,0),r*.45,'gema',4); [E(t+d*.17+V3(S(a)*.2,Co(a)*.2,.05*S(a*2)),(.026,)*3,'gema') for a in[k*TAU/4+f*TAU for k in range(4)]]
    if mo in('mag','bate'): E(q.h[1]+V3(0,-.05,.1),(.07+.06*q.p['ab'],)*3,'fogo'); [E(q.h[1]+V3(S(a)*.17,Co(a)*.17-.05,.1),(.024,)*3,'gema') for a in[k*TAU/3-f*TAU for k in range(3)]]
def ignarok(f,mo):
    q=draconato(f,mo,LAM,1.16,'ferro','pele',1.15,1.05); [eli(q.g(s*.12,-.13,1.33),(.13,.09,.1),'pele') for s in(-1,1)]; funde(escam); rosto_drac(q,'chifre',3); c=q.c
    ombreira(q,'ferro','couro',.17,1); [fio([q.g(a*.28,-.13,1.45),q.g(0,-.26,1.2),q.g(-a*.24,-.18,.94)],.045,'pano',5) for a in(-1,1)]; E(q.g(0,-.27,1.2),(.085,.04,.085),'ouro'); E(q.g(0,-.31,1.2),(.045,.02,.045),'lava2'); cinto(q,'pano','ouro',1.26,.86)
    for k in range(9): a=k*TAU/9; pena(q.g(S(a)*.26,Co(a)*.21,.84),V3(S(a)*.32,Co(a)*.32,-1),.36,.12,V3(S(a),Co(a),.2),'pano' if k%2 else 'ferro',40+k%2)
    for i in(0,1): C(q.h[i].lerp(q.el[i],.12),q.h[i].lerp(q.el[i],.55),.11,.135,'ferro',9); C(q.h[i].lerp(q.el[i],.3),q.h[i].lerp(q.el[i],.38),.14,.14,'ouro',9); E(q.pe[i][1]+V3(0,-.06,0),(.1,.07,.12),'ouro')
    for i,k in((0,'wd'),(1,'wl')):
        d=q.dv(q.p[k]); n=V3(1,0,0).cross(d); n=n.normalized() if n.length>.3 else V3(0,0,1).cross(d).normalized(); r=d.cross(n).normalized(); h=q.h[i]; C(h-d*.16,h+d*.1,.034,.034,'pano',7); C(h+d*.1-n*.14,h+d*.1+n*.14,.04,.04,'ouro',7); V=[]
        for u,wn,wp in((.1,.06,.06),(.32,.05,.11),(.54,.0,.165),(.74,-.08,.2),(.95,-.22,.23)): V+=[h+d*u-n*wn,h+d*u+n*(wp+wn)/2*.4+r*.028,h+d*u+n*wp,h+d*u+n*(wp+wn)/2*.4-r*.028]
        F=[]; [F.extend([(4*j+a,4*j+(a+1)%4,4*j+4+(a+1)%4,4*j+4+a) for a in range(4)]) for j in range(4)]; poli(V,F,'ferro2',47+i); fio([h+d*u+n*w for u,w in((.14,.06),(.32,.11),(.54,.165),(.74,.2),(.93,.225))],.024,'lava',5); fio([h+d*u+n*w for u,w in((.18,.02),(.42,.04),(.7,.12))],.034,'lava2',4)
exec(open('chefes_racas.txt').read())   # chefes das dungeons das raças
ECL=[]
def dragao(f,mo,nyx=0):
    i6=min(5,int(f*5.99)); i4=min(3,int(f*3.99)); er=(.25,.6,.95,1,.15,.05)[i6] if mo=='mag' else 0; mord=(.3,.55,-.3,-.18)[i4] if mo=='bate' else 0; H,L,W=.3 if MORTO else .62,.6,.25; bz=.02*S(f*TAU*2)*(mo=='corre'); c=lambda x,y,z:V3(x,y,z+bz+er*max(0,-y)*.55); mv='corre' if mo=='corre' else 'para'
    tronco(c,H,L,W,1.25,1.02); PE=pernas(f,mv,c,H,L,W,'garra0',(.15,.115,.085,.085),(.18,.12,.085,.085),.8,('pelo','pelo')); p=c(0,-L*.85,H+.18); N=[p]
    alvo=[(-.18,.24),(-.2,.26),(-.2,.16),(-.2,.02)] if not er and not mord else [(-.12+.1*er+(-.18 if mord<0 else .08),.26+.06*er-(.12 if mord<0 else 0)),(-.1+.02*er-(.18 if mord<0 else 0),.28+.05*er-(.2 if mord<0 else 0)),(-.2-(.08 if mord<0 else 0),.2-(.2 if mord<0 else 0)),(-.22,.06+.05*er)]
    if MORTO: alvo=[(-.22,.0),(-.23,-.1),(-.23,-.1),(-.22,-.05)]
    if mo=='mag' and i6>=4: alvo=[(-.3,.14),(-.3,.08),(-.28,-.02),(-.24,-.06)]
    for y,z in alvo: N.append(N[-1]+V3(.03*S(f*TAU+len(N))*(mo=='corre'),y,z))
    rn=(.2,.165,.14,.125,.12); [cap(N[k],N[k+1],rn[k],rn[k+1],'pelo') for k in range(4)]; h=N[4]; ab=.12 if mo!='corre' else .03
    eli(h,(.15,.17,.13),'pelo'); cap(h+V3(0,-.1,-.0),h+V3(0,-.4,-.05),.105,.07,'foc'); eli(h+V3(0,-.4,-.02),(.075,.06,.05),'foc'); cap(h+V3(0,-.04,-.08),h+V3(0,-.34,-.13-ab),.07,.045,'claro')
    cau=[c(0,L,H+.06)]; sw=lambda k:.11*S(f*TAU-k*.7)
    for k,(y,z) in enumerate(((.23,-.06),(.23,-.13),(.22,-.12),(.2,-.05),(.18,.02),(.16,.07))): cau.append(cau[-1]+V3(sw(k)+.05*k*(1 if nyx else -1)*.6,y,z))
    [cap(cau[k],cau[k+1],.19-.029*k,.161-.029*k,'pelo') for k in range(6)]
    def pin(p,n,tg):
        tg=tg.astype('<U8').copy(); e=tg=='pelo'; tg[e&(n[:,2]<-.35)&(p[:,2]>.35)&(np.abs(p[:,0])<.16)]='claro'; tg[e&(p[:,1]<-L*.7)&(n[:,1]<-.35)&(np.abs(p[:,0])<.11)&(p[:,2]>H-.05)]='claro'
        s_=np.sin(p[:,0]*27)*np.sin(p[:,1]*27+p[:,2]*20); tg[(tg=='pelo')&(s_>.72)&(p[:,2]>.5)]='ouro' if nyx else 'foc'; return tg
    funde(pin,.05,.03)
    olhos(h,.115,-.09,.05,.036); [E(h+V3(s*.1,-.08,.095),(.06,.09,.025),'pelo',(.35,s*.3,0)) for s in(-1,1)]; [C(h+V3(s*x,y,-.07),h+V3(s*x,y-.01,-.15),.018,.002,'dente',5) for s in(-1,1) for x,y in((.06,-.4),(.075,-.3),(.08,-.2))]
    # chifres
    for s in(-1,1):
        if nyx: P=[h+V3(s*.1,.05,.09),h+V3(s*.22,.2,.2),h+V3(s*.3,.3,.4),h+V3(s*.24,.24,.62)]; [C(P[k],P[k+1],.06-.016*k,.044-.0135*k,'chifre',8) for k in range(3)]; P=[h+V3(s*.13,.06,.0),h+V3(s*.3,.18,.02),h+V3(s*.36,.1,-.12)]; [C(P[k],P[k+1],.04-.016*k,.024-.02*k,'chifre',7) for k in range(2)]
        else:   # raio em zigue-zague
            P=[h+V3(s*.09,.05,.1),h+V3(s*.2,.18,.26),h+V3(s*.15,.2,.33),h+V3(s*.3,.34,.52),h+V3(s*.25,.36,.58),h+V3(s*.37,.46,.78)]; [C(P[k],P[k+1],.052-.007*k,.05-.0095*k,'chifre',6) for k in range(5)]; [tufo(h+V3(s*.12,.05,-.02-.05*k),V3(s*.8,.7,-.1-.3*k),.24,.045,'crina',12+k) for k in range(3)]
    esp=N[::-1][1:]+[c(0,-L*.5,H+W*1.25),c(0,-L*.15,H+W*1.05),c(0,L*.2,H+W*1.05),c(0,L*.6,H+W*1.1)]+cau[1:6]
    for k,p in enumerate(esp): r=rn[3-k] if k<4 else (.0 if k<8 else .16-.029*(k-8)); a=.22-.008*k; (C(p+V3(0,.02,r),p+V3(0,.12,r+a),.055,.004,'chifre',5) if nyx else tufo(p+V3(0,0,r),V3(0,.7,1),a*1.25,.075,'crina' if k%2 else 'ouro',14+k%2))
    if nyx: t=cau[6]; [C(t,t+V3(s*.22,.16,.06),.04,.004,'chifre',6) for s in(-1,1)]; C(t,t+V3(0,.3,.03),.05,.004,'chifre',6)
    else: t=cau[6]; [pena(t,V3(a,1,.2),.36,.075,V3(0,0,1),'crina' if k%2 else 'raio',16+k) for k,a in enumerate((-.6,-.2,.2,.6))]
    for p,t,tr,sg,j in PE: eli_=None; E(p+V3(0,-.05,0),(.11,.14,.07),'pelo'); [C(p+V3(k*.07,-.13,.01),p+V3(k*.085,-.24,-.03),.034,.004,'garra',5) for k in(-1,0,1)]
    # placas douradas no peito / disco do eclipse
    for k in range(4): E(c(0,-L*.95-.0,H+.22-.12*k),(.15-.02*k,.05,.05),'ouro' if not nyx else 'claro')
    if nyx and not MORTO:
        i0=len(VIV); o=c(0,.12,H+1.28+.03*S(f*TAU)); R0=.33+.08*er; [C(o+V3(S(a)*R0,0,Co(a)*R0),o+V3(S(a+.28)*R0,0,Co(a+.28)*R0),.045,.045,'raio',6) for a in[k*TAU/24 for k in range(24)]]; C(o+V3(0,.02,0),o+V3(0,-.02,0),R0*.98,R0*.98,'preto',24); [C(o+V3(S(a)*R0*1.08,0,Co(a)*R0*1.08),o+V3(S(a)*R0*(1.36+.12*(k%2)),0,Co(a)*R0*(1.36+.12*(k%2))),.045,.003,'raio',5) for k,a in enumerate(j*TAU/12+f*TAU/12 for j in range(12))]
    ECL[:]=[(o,x) for x in VIV[i0:]] if nyx and not MORTO else []   # a coroa do eclipse vira sempre para a câmera
    fa=f if mo=='corre' else (.12 if mo=='bate' else .2); fa=.25 if er>.4 else fa
    if MORTO: fa=.555
    for s in(-1,1): asa_voo(c,c(s*W*.7,-L*.3,H+W*.8),s,fa*.0+(.08+.1*S(f*TAU) if mo=='corre' else fa),'couro',1.62 if nyx else 1.6)
    if er>.4 or (mo=='mag' and i6==4): bo=h+V3(0,-.44,-.1); E(bo+V3(0,-.06,0),(.09+.06*er,)*3,'boca' if nyx else 'raio'); [C(bo,bo+V3(S(a)*.26,-.1-.12*Co(a*3),Co(a)*.24),.026,.004,'boca' if nyx else 'raio',4) for a in[k*TAU/6+f*9 for k in range(6)]]
    if not nyx:
        for k in range(4): a=k*1.57+f*TAU; b=c(S(a)*.5,Co(a)*.5,H+.35); fio([b,b+V3(.09,.04,.13),b+V3(-.02,0,.2),b+V3(.1,.05,.36)],.016,'raio',4)
def tirano(f,mo): dragao(f,mo,0)
def nyxaros(f,mo): dragao(f,mo,1)
exec(open('chefes_gelo.txt').read().split('#---MODELOS')[1])   # chefes de Morgélia
exec(open('mobs_gelo.txt').read().split('#---MODELOS')[1]); exec(GELO2_[1]); exec(GELO3_[1]); exec(GELO4_[1]); exec(GELO5_[1]); exec(VH3_[1]); exec(GELO6_[1])
ESCA=dict(perjuro=1.42,eclipsada=1.38,regente=1.38,quebracla=1.44,grosk=1.42,aracna=1.35,najtess=1.32,morvane=1.38,ignaroth=1.42,inverno=1.4,sahrek=1.36,mare=1.3,esporo=1.3,guardia=1.36,vorgath=1.4,tirano=1.42,nyxaros=1.55,maelor=1.28,syrith=1.32,ignarok=1.4)
ESCA.update(GELO); BICHO=NOME in('aracna','mare','tirano','nyxaros','vyrmira','morsa','lobop','mamute','urgoth')+BICHO2
if __name__=='__main__':
    R.scale=(.8 if NOME=='elyra' and 'npc' in _a[2:] else ESCA[NOME],)*3; FN=globals()[NOME]
    FR=[((i+.25)/6,'corre') for i in range(6)]+[(i/3,'bate') for i in range(4)]+[(0.,'cai')]+[(i/5,'mag') for i in range(6)]
    FU=[FR[1],FR[7],FR[8],FR[10],FR[12],FR[13],FR[14],FR[15]] if T else FR; DS=(0,1,2,4) if T else range(8)
    if 'p' in _a[2:]: FU=[FR[1],FR[7],FR[8],FR[14]]; DS=(0,1)
    if 'cai' in _a[2:]: FU=[FR[10]]
    if 'h3' in _a[2:]: FU=FR[11:]
    if 'mob' in _a[2:]: FR=FR[:11]; FU=FR
    NPC_='npc' in _a[2:]; IDLE='idle' in _a[2:]
    if IDLE: FR=[(i/4,'para') for i in range(4)]; FU=FR; DS=(0,1,2) if T else range(8)
    if NPC_: FR=[(i/4,'pose') for i in range(4)]+[(i/8,'corre') for i in range(8)]; FU=FR if not T else [FR[0],FR[5],FR[7]]
    cels={}
    for q in FU:
        [bpy.data.objects.remove(o) for o in VIV]; VIV.clear(); PR.clear(); MORTO=q[1]=='cai'; FN(q[0],'corre' if q[1]=='cai' and BICHO else 'para' if q[1]=='cai' else q[1]); solta()
        if IDLE: respira(VIV,FR.index(q),.02)
        if q[1]=='cai':   # tombado
            mx=Matrix.Translation((0,0,.32 if NOME!='verme' else .16))@Matrix.Rotation(math.radians(165),4,'Y')@Matrix.Translation((0,0,-.55 if NOME!='verme' else -.3)) if NOME in('aracna','mare','fiandeira','carangelo','verme','corvorei') else Matrix.Translation((0,0,.3))@Matrix.Rotation(math.radians(-88),4,'Y')@Matrix.Translation((0,0,-.4)) if NOME in('morsa','lobop','mamute','urgoth','cervov','ursop','dentecego','lanterneiro','lanternao','filhote','caoret','serpeo','couraca','ovado','cavalosem','mastim') else Matrix.Translation((.3 if NOME=='guardia' else .45,0,.2))@Matrix.Rotation(math.radians(-82),4,'Y') if not BICHO else Matrix()
            if NOME=='guardia': mx=Matrix.Translation((.25,0,.2))@Matrix.Scale(.88,4)@Matrix.Rotation(math.radians(-82),4,'Y')
            bpy.context.view_layer.update(); m0=[(o,o.matrix_local.copy()) for o in VIV]; [setattr(o,'matrix_local',mx@m) for o,m in m0]
        bpy.context.view_layer.update(); em=[(o,x,x.matrix_local.copy()) for o,x in ECL]
        for d in DS:
            for o,x,m in em: x.matrix_local=Matrix.Translation(o)@Matrix.Rotation(math.radians(-45*d),4,'Z')@Matrix.Translation(-o)@m
            R.rotation_euler=(0,0,math.radians(45*d)); bpy.context.view_layer.update(); cels[d,q]=leve(sc,PX,CORES,BR,ss=SS,idm=idm,tmp=f'/tmp/c_{NOME}.png')
    if IDLE and not T:
        I_=Image.new('RGBA',(PX*4,PX*8)); [I_.paste(Image.fromarray(cels[d,q]),(i*PX,d*PX)) for i,q in enumerate(FR) for d in range(8)]; I_.save(('' if 'mob' in _a[2:] else 'ch_')+NOME+'_i.png')
    elif 'cai' in _a[2:]:
        I_=Image.open(f'ch_{NOME}.png'); [I_.paste(Image.fromarray(cels[d,FR[10]]),(10*PX,d*PX)) for d in range(8)]; I_.save(f'ch_{NOME}.png')
    elif 'h3' in _a[2:]:
        I_=Image.open(f'ch_{NOME}_h.png'); [I_.paste(Image.fromarray(cels[d,FR[k+11]]),(k*PX,d*PX)) for d in range(8) for k in range(6)]; I_.save(f'ch_{NOME}_h.png')
    elif T or 'p' in _a[2:]:
        W_=Image.new('RGBA',(PX*len(FU),PX*len(DS)),(96,100,112,255)); [W_.alpha_composite(Image.fromarray(cels[d,q]),(i*PX,j*PX)) for i,q in enumerate(FU) for j,d in enumerate(DS)]; W_.save(f'/tmp/ch_{NOME}.png')
    else:
        import fcntl
        if not BICHO or NOME in('cervov','caoret','couraca','cavalosem','mastim'): [cels.__setitem__((d,k),cels[o,k]) for k in FR if k[1]=='cai' for d,o in((6,7),(2,3),(5,7))[:3 if NOME in('cavalosem','mastim') else 2]]   # morto de lado parecia em pé: usa a diagonal
        if NOME in('lanterneiro','lanternao','filhote','ovado'): [cels.__setitem__((d,k),cels[o,k][:,::-1].copy()) for k in FR if k[1]=='cai' for d,o in((6,2),(5,3),(7,1))]
        def folha(fs,n): I_=Image.new('RGBA',(PX*len(fs),PX*8)); [I_.paste(Image.fromarray(cels[d,q]),(i*PX,d*PX)) for i,q in enumerate(fs) for d in range(8)]; I_.save(n)
        MB_='mob' in _a[2:] or NPC_; PF='' if MB_ else 'ch_'; folha(FR if NPC_ else FR[:11],f'{PF}{NOME}.png'); MB_ or folha(FR[11:],f'ch_{NOME}_h.png'); pe=round(PX/2+Z0*PP*Co(math.radians(40)))
        with open('/tmp/cores.lock','w') as lk:
            fcntl.flock(lk,2); J=json.load(open('cores.json'))
            for n,q in(((NOME,12 if NPC_ else 11),) if MB_ else ((f'ch_{NOME}',11),(f'ch_{NOME}_h',6))): J[n]={k:list(v) for k,v in CR.items()}; J['_cel'][n]=[PX,q,pe]
            json.dump(J,open('cores.json','w'))
        corta={d for d in range(8) for q in FR if (cels[d,q][[0,-1]][...,3].any() or cels[d,q][:,[0,-1]][...,3].any())}; print('cortado nas direções',sorted(corta)) if corta else 0
    print('OK',NOME,flush=True)
