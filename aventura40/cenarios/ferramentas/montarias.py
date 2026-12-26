"""As 61 montarias do dono, cada uma com modelo próprio (corpo, arreio, armadura e enfeites da arte dela).
python3 montarias.py <chave> [t]    chave = a do item sem 'redea_' (lista em VAR). t = prova rápida em /tmp/mt_<chave>.png
Saídas em mts/: mt_<chave>.png (11 colunas: 8 de corrida + 3 parado respirando; 8 direções) e mt_<chave>_f.png (3 direções, o que fica na frente do cavaleiro). mts/<chave>.json guarda [célula, colunas, pé] e a altura da sela.
Reaproveita o começo do montaria.py (volumes fundidos, pelagem, penas). Frente = -y."""
import sys,json,os
KEY=sys.argv[1]; T='t' in sys.argv[2:]; sys.argv=['montaria.py','cavalo']+(['t'] if T else [])
_s=open('montaria.py').read(); _j=_s.index("# ---- bichos"); _h=_s[:_j]
exec(_h.replace("PX=240 if VOO else 200 if BA in('varano','galhado') else 150","PX=216").replace("Z0=.6 if VOO else .6 if BA=='galhado' else .5","Z0=.66").replace("K0=1.2;","K0=1.24;").replace("SS=3 if VOO else 4","SS=3"))
OURO=(240,184,62); PRATA=(188,194,216); FERRO=(120,122,140); COURO=(118,72,50); OSSO=(236,224,190)
BASE=dict(olho=(30,22,28),dente=(250,240,216),focinho=(56,50,64),garra=(72,64,72),sela=COURO,metal=OURO)
def v_(e_,**k): return e_,k
VAR=dict(
 castanho=v_('cavalo',pelo=(230,156,66),claro=(250,220,160),crina=(248,226,176),pata=(214,138,60),casco=(118,116,136)),
 alazao=v_('cavalo',pelo=(186,78,46),claro=(222,122,80),crina=(92,50,42),pata=(160,64,42),casco=(118,116,136),manta=(120,72,50),arm='manta'),
 negro=v_('cavalo',pelo=(74,66,84),claro=(108,98,124),crina=(46,42,62),pata=(62,56,72),casco=(120,120,142),manta=(54,68,116),metal=PRATA,gema=(120,170,230),sela=(80,68,90),arm='manta',peit=1),
 branco=v_('cavalo',pelo=(236,234,246),claro=(252,250,255),crina=(200,214,240),pata=(222,222,238),casco=(122,122,146),manta=(200,36,60),gema=(230,40,70),sela=(168,36,52),arm='manta',peit=2,borla=1),
 real_branco=v_('cavalo',pelo=(240,232,222),claro=(252,246,238),crina=(238,204,132),pata=(230,218,204),casco=(66,60,72),manta=(44,74,190),aco=(196,202,218),couro=(110,66,48),arm='humano',franja=1),
 real_negro=v_('cavalo',pelo=(80,74,84),claro=(112,104,114),crina=(60,54,64),pata=(72,66,76),casco=(50,46,56),manta=(44,74,190),aco=(196,202,218),couro=(110,66,48),arm='humano',franja=1),
 real_ruivo=v_('cavalo',pelo=(190,102,66),claro=(222,140,98),crina=(170,86,54),pata=(180,94,60),casco=(66,60,72),manta=(44,74,190),aco=(196,202,218),couro=(98,56,44),arm='humano',franja=1),
 real_dourado=v_('cavalo',pelo=(240,184,100),claro=(252,224,170),crina=(250,230,186),pata=(244,214,160),casco=(66,60,72),manta=(44,74,190),aco=(196,202,218),couro=(110,66,48),arm='humano',franja=1),
 gor_negro=v_('cavalo',pelo=(74,72,86),claro=(104,102,118),crina=(58,58,74),pata=(66,64,78),casco=(124,124,138),manta=(210,62,40),aco=(158,156,168),couro=(124,80,58),osso=OSSO,arm='orc',franja=1),
 gor_claro=v_('cavalo',pelo=(236,222,196),claro=(250,240,218),crina=(238,194,120),pata=(240,226,196),casco=(124,124,138),manta=(210,62,40),aco=(158,156,168),couro=(124,80,58),osso=OSSO,arm='orc',franja=1),
 gor_rubro=v_('cavalo',pelo=(176,72,46),claro=(210,104,70),crina=(150,60,44),pata=(166,64,44),casco=(124,124,138),manta=(216,52,40),aco=(158,156,168),couro=(112,76,60),osso=OSSO,arm='orc',franja=1),
 gor_dourado=v_('cavalo',pelo=(236,168,62),claro=(250,206,120),crina=(246,226,184),pata=(244,216,160),casco=(124,124,138),manta=(210,62,40),aco=(158,156,168),couro=(124,80,58),osso=OSSO,arm='orc',franja=1),
 corcel_ouro=v_('cavalo',pelo=(70,64,74),claro=(96,90,100),crina=(48,44,56),pata=(178,28,46),casco=(226,164,50),manta=(200,30,50),aco=(246,190,64),couro=(98,62,54),brilho=(255,150,40),arm='ouro'),
 morto_roxo=v_('cavalo',pelo=(70,58,84),claro=(94,80,108),crina=(34,104,122),pata=OSSO,casco=(150,136,134),manta=(134,74,176),aco=(160,154,184),couro=(96,64,58),osso=OSSO,brilho=(70,220,250),chifre=(124,116,122),arm='morto',franja=1),
 morto_verde=v_('cavalo',pelo=(64,66,66),claro=(88,92,86),crina=(44,110,62),pata=OSSO,casco=(150,136,134),manta=(116,138,62),aco=(116,122,118),couro=(96,64,58),osso=OSSO,brilho=(150,246,50),chifre=(124,116,122),arm='morto',franja=1),
 morto_azul=v_('cavalo',pelo=(58,62,88),claro=(84,90,118),crina=(168,196,232),pata=OSSO,casco=(150,136,134),manta=(48,98,196),aco=(166,176,212),couro=(96,64,58),osso=OSSO,brilho=(60,206,250),chifre=(124,116,122),arm='morto',franja=1),
 morto_rubro=v_('cavalo',pelo=(66,52,60),claro=(92,72,80),crina=(156,30,48),pata=OSSO,casco=(150,136,134),manta=(170,32,52),aco=(236,180,72),couro=(96,64,58),osso=OSSO,brilho=(255,50,60),chifre=(124,116,122),arm='morto',franja=1),
 tigre_cinza=v_('tigre',pelo=(166,158,164),claro=(238,230,222),crina=(68,64,80),pata=(186,178,182),olho=(255,196,60),manta=(136,78,48)),
 tigre_dourado=v_('tigre',pelo=(244,160,42),claro=(250,230,190),crina=(78,46,38),pata=(246,176,70),olho=(255,214,60),manta=(150,74,50),metal=(170,104,64)),
 tigre_negro=v_('tigre',pelo=(66,62,74),claro=(176,170,180),crina=(132,128,150),pata=(78,74,88),olho=(255,196,60),manta=(74,72,96),metal=PRATA,sela=(72,66,84),gema=(200,210,240)),
 tigre_neve=v_('tigre',pelo=(238,238,248),claro=(252,250,250),crina=(54,120,210),pata=(232,232,244),olho=(255,200,60),manta=(178,32,44),gema=(230,40,60),borla=1),
 leao_cinza=v_('leao',pelo=(182,174,176),claro=(212,206,208),crina=(212,206,210),crina2=(140,134,142),pata=(198,190,192),olho=(220,170,70),manta=(120,78,56),metal=(206,150,84),gema=(60,130,230)),
 leao_dourado=v_('leao',pelo=(232,176,96),claro=(250,220,166),crina=(186,88,44),crina2=(134,58,36),pata=(240,192,120),olho=(255,206,70),manta=(58,108,66),metal=(214,150,74),gema=(50,200,100)),
 leao_negro=v_('leao',pelo=(78,74,90),claro=(108,102,122),crina=(72,68,108),crina2=(48,44,72),pata=(88,84,100),olho=(255,200,60),manta=(104,58,164),metal=PRATA,gema=(170,80,240),sela=(74,60,84)),
 leao_branco=v_('leao',pelo=(238,232,236),claro=(252,248,248),crina=(252,238,204),crina2=(222,190,130),pata=(236,228,232),olho=(255,196,60),manta=(180,32,46),metal=OURO,gema=(230,40,60),borla=1),
 lobo_cinzento=v_('lobo',pelo=(136,136,154),claro=(222,214,212),crina=(94,94,114),pata=(204,196,198),olho=(255,206,60),manta=(48,96,196),osso=OSSO),
 lobo_ruivo=v_('lobo',pelo=(184,84,52),claro=(246,212,164),crina=(136,56,40),pata=(238,194,142),olho=(255,206,60),manta=(48,96,196),osso=OSSO),
 lobo_negro=v_('lobo',pelo=(74,70,84),claro=(146,140,152),crina=(48,46,58),pata=(98,94,108),olho=(255,206,60),manta=(48,96,196),osso=OSSO),
 lobo_neve=v_('lobo',pelo=(232,232,244),claro=(252,252,255),crina=(184,190,212),pata=(236,236,246),olho=(255,206,60),manta=(48,96,196),manta2=(206,44,48),osso=OSSO,aco=(132,134,150),arm=1),
 lobo_saber=v_('raposa',pelo=(70,196,236),claro=(238,244,255),crina=(26,104,186),pata=(44,132,206),olho=(255,255,255),focinho=(44,46,60),metal=PRATA,sela=(74,190,226),papel=(236,206,150),couro=(130,134,160),brilho=(190,246,255)),
 raposa_verde=v_('raposa',pelo=(86,184,54),claro=(244,236,228),crina=(20,98,76),pata=(26,112,88),olho=(230,250,255),focinho=(96,62,52),metal=OURO,sela=(24,104,74),lista=(206,250,150),couro=(112,66,48),gema=(150,226,255)),
 urso_polar=v_('urso',pelo=(224,228,242),claro=(246,248,255),crina=(190,196,220),pata=(214,220,238),olho=(40,30,36),aco=(86,86,104),metal=(170,172,190),couro=(140,84,50),manta=(104,104,82)),
 urso_pardo=v_('urso',pelo=(164,96,58),claro=(200,132,86),crina=(128,72,46),pata=(176,106,64),olho=(255,196,70),aco=(180,116,62),metal=(226,168,84),couro=(112,68,50),manta=(52,104,70),pano=1),
 urso_negro=v_('urso',pelo=(82,80,94),claro=(114,112,128),crina=(58,56,70),pata=(72,70,84),olho=(255,196,70),aco=(150,150,166),metal=(200,200,214),couro=(94,66,66),manta=(172,28,46),gema=(230,40,60),pano=1),
 urso_glacial=v_('urso',pelo=(176,208,242),claro=(222,238,255),crina=(134,172,220),pata=(166,198,236),olho=(90,220,255),aco=(236,180,62),metal=(250,206,96),couro=(116,74,56),manta=(40,54,130),gema=(50,110,240),pano=1,borla=1),
 varano_areia=v_('varano',pelo=(220,192,152),claro=(244,222,186),crina=(40,196,184),lista=(182,150,114),pata=(212,182,142),crista=(236,222,190),olho=(255,206,40),manta=(44,92,206),osso=OSSO),
 varano_folha=v_('varano',pelo=(128,156,62),claro=(236,214,160),crina=(240,122,36),lista=(94,122,46),pata=(120,148,58),crista=(246,206,150),olho=(255,206,40),manta=(150,86,52),osso=OSSO),
 varano_rubro=v_('varano',pelo=(204,50,74),claro=(242,206,152),crina=(248,204,44),lista=(160,34,60),pata=(196,46,70),crista=(250,232,170),olho=(255,206,40),manta=(66,64,78),aco=(196,200,216),osso=OSSO,esp=1),
 varano_safira=v_('varano',pelo=(54,116,220),claro=(224,220,222),crina=(248,200,48),lista=(36,82,176),pata=(60,122,226),crista=(250,232,170),olho=(255,206,40),manta=(42,52,150),aco=(242,188,64),osso=OSSO,arm=1,borla=1),
 raptor_roxo=v_('raptor',pelo=(146,84,190),claro=(242,222,190),crina=(74,70,90),lista=(178,120,216),pata=(130,72,168),olho=(255,206,40),manta=(180,56,42),aco=(92,92,108),osso=OSSO),
 raptor_rubro=v_('raptor',pelo=(244,112,44),claro=(248,222,184),crina=(74,70,90),lista=(206,54,54),pata=(206,54,62),olho=(255,206,40),manta=(140,80,52),aco=(92,92,108),osso=OSSO),
 raptor_mar=v_('raptor',pelo=(72,196,192),claro=(246,226,192),crina=(74,70,90),lista=(228,86,74),pata=(56,166,166),olho=(255,206,40),manta=(180,56,42),aco=(92,92,108),osso=OSSO,colar=1),
 raptor_selva=v_('raptor',pelo=(116,176,60),claro=(246,226,186),crina=(74,70,90),lista=(214,52,48),pata=(92,150,52),olho=(255,206,40),manta=(130,76,50),aco=(240,186,64),osso=OSSO,colar=1,penas=1,pena1=(200,36,52),pena2=(248,242,230),pena3=(30,130,140)),
 ave_marfim=v_('ave',pelo=(240,226,196),claro=(252,244,226),crina=(250,240,216),pata=(230,170,72),bico=(238,184,76),asa=(214,192,154),membr=(248,236,210),olho=(255,200,40),sela=(170,34,46),manta=(178,40,48)),
 ave_rubra=v_('ave',pelo=(226,56,46),claro=(246,96,72),crina=(250,206,70),pata=(230,170,72),bico=(238,184,76),asa=(196,38,42),membr=(250,204,72),olho=(255,200,40),sela=(158,98,62)),
 ave_turquesa=v_('ave',pelo=(34,174,204),claro=(90,210,226),crina=(250,206,84),pata=(230,170,72),bico=(238,184,76),asa=(20,126,162),membr=(250,204,82),olho=(255,200,40),sela=(130,72,50)),
 ave_violeta=v_('ave',pelo=(154,70,200),claro=(186,112,226),crina=(236,234,246),pata=(230,170,72),bico=(238,184,76),asa=(112,44,162),membr=(238,234,246),olho=(255,200,40),sela=(242,226,190),manta=(246,240,230),gema=(150,60,240),borla=1),
 cervo_musgo=v_('cervo',pelo=(190,116,62),claro=(248,224,178),crina=(240,212,164),pata=(228,170,108),casco=(70,62,72),chifre=(226,194,144),brilho=(60,210,80),manta=(64,116,58),gema=(60,210,80)),
 cervo_aurora=v_('cervo',pelo=(220,94,56),claro=(252,222,196),crina=(246,206,176),pata=(240,152,104),casco=(70,62,72),chifre=(232,196,148),brilho=(250,150,186),manta=(134,34,60),gema=(250,150,190)),
 cervo_brasa=v_('cervo',pelo=(78,76,90),claro=(120,118,134),crina=(94,92,108),pata=(70,68,82),casco=(56,52,64),chifre=(222,190,144),brilho=(255,120,24),manta=(74,82,108),metal=PRATA,gema=(255,120,24)),
 cervo_lua=v_('cervo',pelo=(236,236,246),claro=(252,252,255),crina=(218,222,240),pata=(228,230,244),casco=(74,72,90),chifre=(222,222,236),brilho=(70,170,250),manta=(40,56,146),metal=PRATA,gema=(70,170,250),borla=1),
 cervo_crepusculo=v_('cervomago',pelo=(204,188,240),claro=(232,222,252),crina=(40,82,150),folha=(28,54,112),pata=(134,54,214),casco=(82,40,126),chifre=(58,52,92),brilho=(60,200,255),manta=(74,34,130),metal=(140,124,146),couro=(120,70,52),flor=(190,150,250),papel=(236,206,150),olho=(255,206,50),fogo=(190,40,255)),
 cervo_selvagem=v_('cervomago',pelo=(110,146,104),claro=(200,214,170),crina=(110,190,50),folha=(46,122,46),pata=(128,206,46),casco=(74,64,62),chifre=(36,80,50),brilho=(180,255,60),manta=(36,92,58),metal=OURO,couro=(120,70,52),flor=(252,248,230),papel=(236,206,150),olho=(255,220,60),fogo=(255,206,40)),
 aranha_zebra=v_('aranha',pelo=(236,230,234),claro=(250,246,248),crina=(62,58,70),abd=(76,70,84),lista=(255,150,50),sela=(168,118,74),metal=(240,184,62),papel=(240,220,176),pau=(142,104,72),brilho=(170,70,240)),
 aranha_ruiva=v_('aranha',pelo=(204,110,62),claro=(244,216,180),crina=(92,56,48),abd=(136,66,42),lista=(255,200,60),sela=(50,104,62),metal=(240,184,62),papel=(240,220,176),pau=(132,84,56),brilho=(60,220,80)),
 aranha_violeta=v_('aranha',pelo=(142,92,220),claro=(140,132,160),crina=(60,54,74),abd=(66,58,82),lista=(190,90,255),sela=(86,64,122),metal=PRATA,papel=(240,220,176),pau=(120,114,128),brilho=(70,200,250)),
 aranha_real=v_('aranha',pelo=(248,202,120),claro=(170,196,246),crina=(44,72,170),abd=(40,64,150),lista=(255,200,60),sela=(170,32,48),metal=(240,184,62),papel=(240,220,176),pau=(236,176,60),brilho=(240,50,60),borla=1),
 vassoura_palha=v_('vassoura',pelo=(238,200,120),claro=(250,226,164),crina=(200,152,84),pau=(130,82,58),sela=(196,36,50),manta=(44,62,110),metal=(240,184,62),aco=(86,86,100),brilho=(170,240,50),couro=(140,86,58),faixa=(240,226,204)),
 vassoura_mata=v_('vassoura',pelo=(200,122,68),claro=(226,156,100),crina=(158,86,48),pau=(130,82,58),sela=(34,100,64),manta=(40,82,56),metal=(212,140,84),aco=(86,86,100),brilho=(255,190,40),couro=(140,86,58),faixa=(240,226,204)),
 vassoura_noite=v_('vassoura',pelo=(118,96,154),claro=(150,130,190),crina=(80,64,112),pau=(82,72,90),sela=(130,48,170),manta=(66,52,108),metal=PRATA,aco=(86,86,100),brilho=(200,80,255),couro=(110,84,96),faixa=(232,224,232)),
 vassoura_asa=v_('vassoura',pelo=(250,240,214),claro=(255,252,240),crina=(236,192,96),pau=(140,86,58),sela=(36,70,180),manta=(38,50,120),metal=(246,190,64),aco=(230,176,60),brilho=(70,170,255),couro=(140,86,58),faixa=(240,226,204),asas=1))
ESP,CV=VAR[KEY]; CR={**BASE,**{k:v for k,v in CV.items() if isinstance(v,tuple)}}; FL=lambda k: CV.get(k) if not isinstance(CV.get(k),tuple) else None
M.clear(); [M.setdefault(n,mat('m'+n,c)) for n,c in CR.items()]; CORES=list(CR.values()); NM=list(CR); BRS=('olho','brilho') if ESP!='cavalo' or 'brilho' in CR else (); BR=tuple(i for i,k in enumerate(CR) if k in BRS); TEM=lambda k:k in CR
S_=np.sin; NS=1
AS=[0]   # altura da sela (z do assento)
# ---------- peças de arreio
def passo(f,mo): return (.035*S(f*TAU*2+.6)+.01,.09*S(f*TAU+.5)) if mo=='corre' else (.011*S(f*TAU),0)
def anda(f,mo): return .05*S(f*TAU*2) if mo=='corre' else 0
def cau(c,y,z,f,mo,pts,rs,t,am=.05):
    P=[c(0,y,z)]
    for k,(a,b) in enumerate(pts): P.append(P[-1]+V3((am if mo=='corre' else am*.7)*S(f*TAU-k*.8),a,b))
    for k in range(len(pts)): cap(P[k],P[k+1],rs[k],rs[k+1],t if isinstance(t,str) else t[k])
    return P
ESCU=((-.72,.72),(0,1),(.72,.72),(.86,.12),(0,-1.12),(-.86,.12)); LOS=((0,1),(.62,.1),(0,-1),(-.62,.1)); HEX=((-.7,.62),(0,.95),(.7,.62),(.7,-.5),(0,-.95),(-.7,-.5)); PONTA=((-.9,1),(.9,1),(.8,-.2),(0,-1),(-.8,-.2))
def placa(p,n,up,w,h,m,mb,f_=ESCU,e=.03,b=.76,g=100):   # placa com borda grossa: miolo m, moldura mb
    p,n=Vector(p),Vector(n).normalized(); up=Vector(up); up=(up-n*up.dot(n)).normalized(); s=up.cross(n); Q=lambda k,q:p+s*f_[k][0]*w*q+up*f_[k][1]*h*q; N_=len(f_)
    A_=[Q(k,b)+n*e*1.1 for k in range(N_)]; B_=[Q(k,1)+n*e*.75 for k in range(N_)]; D_=[Q(k,1)-n*e*.6 for k in range(N_)]
    poli(A_+[p+n*e*1.7],[(k,(k+1)%N_,N_) for k in range(N_)],m,g); poli(A_+B_+D_,[(k,(k+1)%N_,N_+(k+1)%N_,N_+k) for k in range(N_)]+[(N_+k,N_+(k+1)%N_,2*N_+(k+1)%N_,2*N_+k) for k in range(N_)],mb,g+1)
def borla(p,m='metal',k=1.0): p=Vector(p); E(p,(.02*k,.02*k,.018*k),m); C(p-V3(0,0,.012*k),p-V3(0,0,.085*k),.012*k,.03*k,m,7)
def gema(p,n,r,m='gema',mb='metal'): p,n=Vector(p),Vector(n).normalized(); C(p-n*.012,p+n*.012,r*1.45,r*1.35,mb,9); E(p+n*.02,(r,r,r*1.2),m)
def saiote(c,x,y0,y1,z0,z1,m,mb,n,f,mo,abre=.05,rasgo=0,g=120,bz=.055):   # pano dos dois lados, em tiras de ponta, balançando
    for s in(-1,1):
        for k in range(n):
            a,b=y0+(y1-y0)*k/n,y0+(y1-y0)*(k+1)/n; o=(.05 if mo=='corre' else .012)*S(f*TAU*(2 if mo=='corre' else 1)-k*.9); zz=z1+(rasgo*((k*37%11)/11-.3) if rasgo else 0); xb=x+abre; mi=(a+b)/2+(.05 if mo=='corre' else 0)
            t0,t1=c(s*x,a,z0),c(s*x,b,z0); u0,u1=c(s*(xb+o),a+(.03 if mo=='corre' else 0),zz+bz),c(s*(xb+o),b+(.03 if mo=='corre' else 0),zz+bz)
            poli([t0,t1,u1,u0],[(0,1,2,3)],m,g+k%2); w0,w1=c(s*(xb+o+.006),a+(.03 if mo=='corre' else 0),zz),c(s*(xb+o+.006),b+(.03 if mo=='corre' else 0),zz); pt=c(s*(xb+o+.006),mi,zz-.06); poli([u0,u1,w1,pt,w0],[(0,1,2,3,4)],mb if not rasgo else m,g+2+k%2)
def assento(c,H,W,y=-.03,alt=.0,m='sela',mb='metal',estribo=True,arco=1.0):   # sela de arção alto, com estribo
    z=H+W+alt; AS[0]=z; E(c(0,y,z+.012),(W*.78,.15,.05),m); E(c(0,y-.15,z+.065),(W*.5,.034,.07*arco),m); E(c(0,y+.15,z+.065),(W*.68,.036,.085*arco),m)
    C(c(-W*.42,y-.158,z+.11),c(W*.42,y-.158,z+.11),.016,.016,mb,6); C(c(-W*.55,y+.158,z+.125),c(W*.55,y+.158,z+.125),.018,.018,mb,6); E(c(0,y-.165,z+.135),(.026,.026,.032),mb)
    for s in(-1,1):
        E(c(s*W*1.0,y-.01,z-.1),(.03,.105,.1),m)
        if estribo: fio([c(s*W*1.16,y-.03,z-.14),c(s*W*1.32,y-.03,z-.3)],.012,m,5); a=c(s*W*1.33,y-.03,z-.31); fio([a,a+V3(0,-.045,-.07),a+V3(0,.045,-.07),a],.011,mb,5)
def capa_(c,H,W,y0,y1,zb,m='manta',mb='metal',e=.03): o=c(0,0,0); a,b,z=y0+o.y,y1+o.y,H-zb+o.z; return [(mb,e*.8,caixa(a,b,z)),(m,e*1.15,caixa(a+.032,b-.032,z+.035))]
def cinta(c,y,W,H,m='sela',e=.018): o=c(0,0,0); return [(m,e,caixa(y-.022+o.y,y+.022+o.y,H-W*1.0+o.z))]   # para na barriga: sem piso pintava as patas
def redea(s,n0,c,H,W,k0=.055,m='sela',dy=.05): [fio([s+V3(k*k0,dy,.02),s.lerp(n0,.6)+V3(k*.16,-.06,-.03),n0+V3(k*.18,.03,.06),c(k*W*.5,-.16,H+W+.05)],.0105,m,5) for k in(-1,1)]; [E(s+V3(k*(k0+.004),dy+.005,.02),(.019,)*3,'metal') for k in(-1,1)]
def alforje(c,x,y,z,k=1.0,m='sela',mb='metal'):
    for s in(-1,1): E(c(s*x,y,z),(.05*k,.092*k,.09*k),m); E(c(s*(x+.018),y,z+.035*k),(.045*k,.098*k,.05*k),m); E(c(s*(x+.055*k),y,z-.005),(.014,.02,.024),mb)
def rolos(c,y,z,m='papel',n=3,L_=.15):
    for (dy,dz) in ((0,0),(.075,0),(.037,.065))[:n]: C(c(-L_,y+dy,z+dz),c(L_,y+dy,z+dz),.037,.037,m,8); [E(c(k*L_,y+dy,z+dz),(.008,.02,.02),'sela') for k in(-1,1)]
def tufos_perna(q,m,l=.085,r=.034,n=8,u=.42,ab=.5): [tufo(p.lerp(t,u)+V3(S(a)*.03,Co(a)*.03,.03),V3(S(a)*ab,Co(a)*ab,-1),l,r,m,k%2,0) for p,t,tr,sg,j in q for k,a in enumerate(i*TAU/n for i in range(n))]
def flor(p,n,m='flor',r=.034):
    n=Vector(n).normalized(); u=n.cross(V3(0,0,1)); u=u.normalized() if u.length>.01 else V3(1,0,0); w=u.cross(n); [E(Vector(p)+(u*S(a)+w*Co(a))*r*.8+n*.01,(r*.55,)*3,m) for a in(i*TAU/5 for i in range(5))]; E(Vector(p)+n*.028,(r*.38,)*3,'metal')
def osso_(a,b,r=.018): C(a,b,r,r,'osso',6); [E(Vector(q)+V3(0,d,0),(r*1.5,)*3,'osso') for q in(a,b) for d in(-r,r)]
# ---------- espécies
def cavalo(f,mo):
    a_=FL('arm'); pes=a_ in('humano','orc','ouro','morto'); H,L,W=.57,.44,(.185 if pes else .175); b,pi=passo(f,mo); c=lambda x,y,z:V3(x,y,z+b-y*pi*.35); morto=a_=='morto'
    tronco(c,H,L,W,1.06,1.1); g_=1.0 if not morto else .74; q=pernas(f,mo,c,H,L,W,'casco',(.115*g_,.072*g_,.045*g_,.044),(.142*g_,.085*g_,.05*g_,.046),tag=('pelo','pata'))
    n0=c(0,-L*.74,H+.11); n1=c(0,-L*.74-.2,H+.46+b*.5+pi*.2); cap(n0,n1,.17 if not morto else .13,.095 if not morto else .07,'pelo'); tc='pelo' if not morto else 'osso'
    if morto:
        cap(n1+V3(0,.02,.0),n1+V3(0,-.1,-.05),.085,.07,tc); s=n1+V3(0,-.29,-.2); cap(n1+V3(0,-.1,-.05),s,.062,.036,tc); eli(n1+V3(0,-.05,-.1),(.05,.07,.05),tc)
    else:
        cap(n1,n1+V3(0,-.1,-.06),.098,.088,tc); s=n1+V3(0,-.27,-.2); cap(n1+V3(0,-.1,-.06),s,.086,.058,tc); eli(s+V3(0,-.008,-.0),(.062,.056,.056),'focinho' if not TEM('aco') or KEY.startswith('real') else tc); eli(n1+V3(0,-.06,-.1),(.058,.09,.08),tc)
    CP=[]; tr_=a_=='humano'
    if a_=='manta': CP+=capa_(c,H,W,-.23,.25,.05)
    if a_=='humano': CP+=capa_(c,H,W,-.24,.5,.0)
    if a_=='orc': CP+=capa_(c,H,W,-.17,.17,.12,'couro','couro')
    if a_=='ouro': CP+=[('manta',.028,caixa(-L*1.05+c(0,0,0).y,L*1.12,H-.06+b)),('couro',.02,anel(n1.lerp(n0,.45),(0,.62,.78),.02,.2)),('couro',.02,anel(n1.lerp(n0,.75),(0,.62,.78),.02,.22))]
    if a_=='morto': CP+=capa_(c,H,W,-.2,.2,-.06,'couro','couro')
    if not a_: CP+=capa_(c,H,W,-.17,.17,.02,'sela','sela',.02)+cinta(c,.02,W,H)
    if a_!='ouro': CP+=[('sela' if not TEM('couro') else 'couro',.016,anel(n1+V3(0,-.2,-.145),(0,.8,.6),.014,.13)),('sela' if not TEM('couro') else 'couro',.016,anel(n1+V3(0,-.03,-.0),(0,.55,-.8),.014,.18))]
    if not pes: CP+=[('metal' if FL('peit')==2 else 'sela',.026 if FL('peit')==2 else .02,anel(c(0,-L*.74,H-.0),(0,.75,.66),.04 if FL('peit')==2 else .022,.36))]
    rc=mo=='corre'
    P=cau(c,L*1.02,H+W*.5,f,mo,((.13,.05),(.17,-.03),(.17,-.1),(.13,-.12)) if rc else ((.11,.04),(.1,-.12),(.05,-.2),(.0,-.18)),(.045,.07,.085,.07,.012) if not tr_ else (.05,.06,.062,.05,.03),'crina')
    if tr_: cap(P[-1],P[-1]+(V3(0,.1,-.08) if rc else V3(0,.03,-.13)),.06,.012,'crina')
    funde(pinta_base(None,H,False),capas=CP)
    if not tr_: [tufo(P[k]+V3(S(a)*.03,0,Co(a)*.03),(P[k+1]-P[k]).normalized()+V3(S(a)*.35,0,Co(a)*.35),.2,.045,'crina',k%2,.12) for k in(1,2,3) for a in(.4,2.5,4.6)]
    else: [E(P[k].lerp(P[k+1],u)+V3(.025*(1 if (k*2+int(u*2))%2 else -1),0,0),(.052,.05,.05),'crina') for k in(1,2,3) for u in(0,.5)]; C(P[-1]-V3(0,0,.01),P[-1]+V3(0,.01,.02),.05,.05,'metal',8)
    if FL('franja'): tufos_perna(q,'claro' if not morto else 'pelo',.12,.045,9,.5,.6)
    else: tufos_perna(q,'claro',.07,.028,7,.45,.42)
    if morto: [E(j,(.05,.055,.05),'osso') for p,t,tr,sg,j in q]; [E(t,(.042,.046,.04),'osso') for p,t,tr,sg,j in q]
    # cabeça
    if not (a_=='ouro'): olhos(n1,.078 if not morto else .066,-.085,.0,.024 if not morto else .03,'olho' if not morto else 'brilho')
    if morto: [E(n1+V3(k*.062,-.08,.0),(.018,.042,.04),'pelo') for k in(-1,1)]; [E(s+V3(k*.024,-.03,.005),(.014,.016,.02),'pelo') for k in(-1,1)]; [C(s+V3(k*.03,.0+j*.03,-.028),s+V3(k*.03,.0+j*.03,-.06),.011,.006,'dente',5) for k in(-1,1) for j in range(4)]
    else: [C(n1+V3(k*.045,.02,.07),n1+V3(k*.062,.0,.2),.038,.005,'pelo',7) for k in(-1,1)]; [E(s+V3(k*.036,-.045,.012),(.012,.01,.014),'olho') for k in(-1,1)]
    # crina
    if a_ in(None,'manta'):
        for k in range(15): u=k/14; a=n1.lerp(n0,u)+V3(0,.085+.03*u,.06*(1-u)+.04); sg=1 if k%3 else -1; tufo(a,V3(sg*.62,.55+(.55 if rc else .1),-.12+.1*S(f*TAU+k)),.27,.058,'crina',k%2,.5)
        [tufo(n1+V3(x,-.02,.09),V3(x*3,-1,-.15),.15,.034,'crina',3,.45) for x in(-.03,.0,.03)]
    if morto:
        for k in range(12): u=k/11; a=n1.lerp(n0,u)+V3(0,.05+.03*u,.03); sg=1 if k%2 else -1; tufo(a,V3(sg*.75,.25+(.45 if rc else 0),-.6),.27,.05,'crina',k%2,.4)
        for k in range(6): u=k/5; a=n1.lerp(n0,u)+V3(0,.1+.05*u,.08*(1-u)+.05); E(a,(.03,.045,.035),'osso'); C(a,a+V3(0,.05,.06),.024,.006,'osso',5)
        for k in(-1,1):
            A0=n1+V3(k*.04,-.04,.07); pts=[A0,A0+V3(k*.03,.03,.1),A0+V3(k*.05,.1,.19),A0+V3(k*.06,.2,.26),A0+V3(k*.055,.29,.38)]; rr=(.036,.032,.026,.018,.004); [C(pts[i],pts[i+1],rr[i],rr[i+1],'chifre',7) for i in range(4)]; [E(pts[i].lerp(pts[i+1],v),(rr[i]*1.25,rr[i]*1.25,.012),'chifre') for i in range(3) for v in(.2,.7)]
    red=lambda: redea(s,n0,c,H,W,.062 if not morto else .045,'sela' if not TEM('couro') else 'couro')
    red(); assento(c,H,W,m='sela' if not TEM('couro') else 'couro',mb='metal' if a_!='orc' else 'aco',alt=.02)
    if a_=='manta':
        for sg in(-1,1): [E(c(sg*(W*1.13+.045),-.12+j*.12,H+.03),(.012,.03,.03),'metal') for j in range(3)]
        if FL('peit'): gema(n0+V3(0,-.215,-.12),(0,-1,.1),.03 if FL('peit')==1 else .042); [fio([n0+V3(k*.0,-.2,-.1),n0+V3(k*.17,-.04,.0)],.02 if FL('peit')==1 else .03,'metal',6) for k in(-1,1)]
        if FL('peit')==2: [placa(n0+V3(k*.12,-.15,-.05),(k*.7,-1,.1),(0,0,1),.07,.1,'metal','metal',LOS,.03,g=104) for k in(-1,1)]; [gema(n1+V3(k*.09,-.05,.03),(k,0,0),.02) for k in(-1,1)]
        if FL('borla'): [borla(c(sg*(W*1.13+.05),y,H-.08)) for sg in(-1,1) for y in(-.2,-.06,.09,.22)]; [borla(n0+V3(k*.1,-.17,-.18)) for k in(-1,1)]; saiote(c,W*1.18,.2,.44,H+.1,H-.1,'manta','metal',2,f,mo,.03)
    if a_=='humano':
        saiote(c,W*1.2,.2,.5,H+.06,H-.1,'manta','metal',2,f,mo,.03); saiote(c,W*1.22,-.02,.12,H-.02,H-.24,'manta','metal',1,f,mo,.05)
        for sg in(-1,1): placa(c(sg*(W*1.3),.3,H+.05),(sg,0,.18),(0,0,1),.13,.17,'manta','metal',HEX,.035,.72); [E(c(sg*(W*1.3+.055),.3+dy,H+.06+dz),e_,'metal') for dy,dz,e_ in((0,.03,(.014,.018,.06)),(0,-.04,(.014,.03,.02)),(-.032,.015,(.012,.018,.03)),(.032,.015,(.012,.018,.03)))]; [borla(c(sg*(W*1.34),.22+j*.08,H-.13)) for j in range(3)]
        for k in range(4): u=.12+k*.27; o=n1.lerp(n0,u)+V3(0,.075+.045*u,.05); placa(o,(0,.62,1),(0,-1,.6),.1+.035*u,.085,'aco','metal',PONTA,.035,.62,106+2*(k%2)); [placa(o+V3(sg*(.09+.03*u),-.04,-.05),(sg,.2,.5),(0,-1,.6),.06,.08,'aco','metal',PONTA,.028,.6,110+2*(k%2)) for sg in(-1,1)]
        placa(n1+V3(0,-.13,.045),(0,-.62,1),(0,.9,.6),.075,.13,'metal','metal',PONTA,.03,.7); [placa(n1+V3(k*.085,-.08,-.01),(k,-.1,.2),(0,.6,.5),.055,.075,'metal','metal',LOS,.02,.6,114) for k in(-1,1)]; olhos(n1,.105,-.09,.0,.02)
        [E(n1+V3(.09,-.0+.012*(j%2),-.06-j*.045),(.022,.022,.028),'claro' if KEY!='real_negro' else 'crina') for j in range(5)]
        for a in(-1.15,-.6,0,.6,1.15): d=V3(S(a),-Co(a),0); placa(n0+V3(d.x*.2,d.y*.2+.02,-.05),d+V3(0,0,.2),(0,0,1),.075,.085,'manta','metal',HEX,.03,.62,116+2*(int(a*10)%2)); borla(n0+V3(d.x*.22,d.y*.22+.02,-.15))
        placa(c(0,.42,H+W+.02),(0,.35,1),(0,1,0),.13,.12,'aco','metal',HEX,.035,.7)
    if a_=='orc':
        for sg in(-1,1): placa(c(sg*(W*1.3),.33,H+.02),(sg,.1,.15),(0,0,1),.13,.2,'manta','aco',ESCU,.04,.74); C(c(sg*(W*1.3+.05),.33,H+.04),c(sg*(W*1.3+.17),.33,H+.07),.032,.004,'osso',7); placa(c(sg*(W*1.3),-.27,H+.05),(sg,-.15,.15),(0,0,1),.12,.17,'manta','aco',ESCU,.04,.74); [E(c(sg*(W*1.3+.06),-.27+dy,H+.05+dz),(.014,.016,.016),'aco') for dy,dz in((-.05,.07),(.05,.07),(0,-.08))]; C(c(sg*.1,.36,H+W+.05),c(sg*.17,.66,H+W+.22),.045,.004,'osso',7); C(c(sg*.05,.36,H+W+.04),c(sg*.07,.6,H+W+.14),.035,.004,'osso',7)
        for k in range(3): u=.1+k*.36; o=n1.lerp(n0,u)+V3(0,.08+.05*u,.05); placa(o,(0,.62,1),(0,-1,.6),.13+.03*u,.12,'manta','aco',PONTA,.045,.66,106+2*(k%2)); [placa(o+V3(sg*(.1+.03*u),-.05,-.07),(sg,.2,.4),(0,-1,.4),.08,.1,'manta','aco',PONTA,.03,.6,110+2*(k%2)) for sg in(-1,1)]
        placa(n1+V3(0,-.12,.05),(0,-.6,1),(0,.9,.6),.08,.12,'manta','aco',PONTA,.03,.62); C(n1+V3(0,-.14,.06),n1+V3(0,-.24,.25),.036,.004,'crina',7); [C(n1+V3(k*.09,-.0,-.06),n1+V3(k*.13,-.24,-.24),.034,.012,'aco',6) for k in(-1,1)]; [C(n1+V3(k*.1,.0,.0),n1+V3(k*.19,-.02,.06),.034,.004,'osso',7) for k in(-1,1)]
        for p,t,tr,sg,j in q: [C(t.lerp(j,u),t.lerp(j,u+.17),.062,.066,'couro',9) for u in(.12,.38)]
        placa(n0+V3(0,-.19,-.12),(0,-1,.1),(0,0,1),.12,.13,'couro','aco',PONTA,.03,.66); [E(c(sg*(W*1.18),-.04,H-.1),(.02,.13,.15),'couro') for sg in(-1,1)]
    if a_=='ouro':
        saiote(c,W*1.18,-L*1.05,L*1.1,H+.08,H-.27,'manta','aco',7,f,mo,.08)
        for sg in(-1,1): placa(c(sg*(W*1.32),-.27,H+.07),(sg,-.25,.15),(0,0,1),.15,.21,'aco','metal',ESCU,.05,.74); fio([c(sg*(W*1.34),-.12,H-.03),c(sg*(W*1.34),.46,H-.03)],.026,'couro',6); placa(c(sg*(W*1.4),.14,H-.03),(sg,0,0),(0,1,0),.045,.09,'aco','aco',LOS,.03,.6)
        placa(n0+V3(0,-.2,-.12),(0,-1,.1),(0,0,1),.16,.2,'aco','metal',ESCU,.05,.72); [placa(c(0,.24+k*.13,H+W+.035-k*.02),(0,.3,1),(0,1,0),.16,.1,'aco','metal',HEX,.035,.7,106+2*(k%2)) for k in range(3)]
        for k in range(5): u=k/4*.98; o=n1.lerp(n0,u)+V3(0,.07+.06*u,.05); placa(o,(0,.62,1),(0,-1,.6),.12+.04*u,.09,'aco','metal',PONTA,.045,.66,106+2*(k%2)); [placa(o+V3(sg*(.1+.03*u),-.05,-.06),(sg,.2,.4),(0,-1,.4),.07,.09,'aco','metal',PONTA,.03,.6,110+2*(k%2)) for sg in(-1,1)]; (k<4) and C(o+V3(0,.0,.03),o+V3(0,.13-.03*k,.24-.03*k),.036,.003,'aco',5)
        placa(n1+V3(0,-.13,.05),(0,-.62,1),(0,.9,.6),.1,.15,'aco','metal',PONTA,.04,.7); [placa(n1+V3(k*.098,-.09,-.01),(k,-.1,.2),(0,.6,.5),.08,.11,'aco','metal',HEX,.028,.7,114) for k in(-1,1)]; [E(n1+V3(k*.128,-.095,.0),(.016,.036,.026),'brilho') for k in(-1,1)]; C(n1+V3(0,-.09,.08),n1+V3(0,-.26,.42),.05,.004,'aco',4); C(n1+V3(0,-.18,.0),n1+V3(0,-.34,.15),.03,.003,'aco',4)
        [poli([n1+V3(k*.1,-.02,-.05),n1+V3(k*.1,-.16,-.12),n1+V3(k*.12,-.14,-.24),n1+V3(k*.12,-.08,-.19),n1+V3(k*.12,-.03,-.2)],[(0,1,2,3,4)],'manta',130) for k in(-1,1)]
        for p,t,tr,sg,j in q: C(p+V3(0,.01,.06),p+V3(0,-.03,-.03),.055,.085,'aco',9); C(t+V3(0,.0,.02),p+V3(0,.01,.05),.054,.064,'aco',8)
    if morto:
        saiote(c,W*1.16,-L*.95,L*1.02,H+.1,H-.17,'manta','manta',7,f,mo,.06,.2)
        for sg in(-1,1):
            placa(c(sg*(W*1.3),-.0,H+.03),(sg,0,.15),(0,0,1),.14,.2,'manta','aco',ESCU,.04,.74); o=c(sg*(W*1.3+.075),-.0,H+.04); E(o,(.035,.042,.045),'osso'); E(o+V3(0,0,-.05),(.026,.024,.03),'osso'); [E(o+V3(sg*.03,d,.0),(.01,.012,.012),'brilho') for d in(-.018,.018)]; [C(o+V3(0,d*.03,.03),o+V3(sg*.03,d*.12,.13),.022,.003,'osso',6) for d in(-1,1)]
            [placa(c(sg*(W*.95),.34+.08*k,H+W*.7-.07*k),(sg*.8,.2,.7),(0,.6,.6),.1,.1,'manta','aco',LOS,.035,.62,106+2*(k%2)) for k in range(2)]; placa(n0+V3(sg*.15,-.1,-.1),(sg,-.9,.1),(0,0,1),.12,.16,'manta','aco',ESCU,.035,.72); gema(n0+V3(sg*.2,-.155,-.08),(sg,-.9,.1),.045,'brilho','metal')
            [C(c(sg*W*1.02,.17+.05*k,H+.1),c(sg*W*1.05,.15+.05*k,H-.12),.016,.012,'osso',5) for k in range(3)]
def felino_(f,mo,H,L,W,peito=1.14,gar=1.05,rf=(.12,.088,.072,.07),rt=(.14,.09,.066,.068),tag=('pelo','pata')):
    b,pi=passo(f,mo); c=lambda x,y,z:V3(x,y,z+b-y*pi*.35); tronco(c,H,L,W,peito,gar); return b,pi,c,pernas(f,mo,c,H,L,W,'pata',rf,rt,tag=tag)
def dedos(q,m,r=.03): [E(p+V3(k*.04,-.085,.012),(r,r*1.2,r*.9),m) for p,t,tr,sg,j in q for k in(-1,0,1)]
def tigre(f,mo):
    H,L,W=.5,.48,.185; b,pi,c,q=felino_(f,mo,H,L,W,1.2); n0=c(0,-L*.72,H+.1); n1=c(0,-L*.72-.24,H+.22+pi*.2); cap(n0,n1,.185,.14,'pelo'); eli(n1,(.15,.14,.13),'pelo'); eli(n1+V3(0,-.13,-.045),(.08,.085,.062),'claro'); eli(n1+V3(0,-.1,-.1),(.062,.08,.042),'claro'); [eli(n1+V3(k*.095,-.02,-.055),(.06,.075,.07),'claro') for k in(-1,1)]; eli(n0+V3(0,-.13,-.1),(.11,.09,.13),'claro')
    li=('crina',lambda p:(S_(p[:,1]*43+S_(p[:,2]*16)*1.3+np.abs(p[:,0])*9)>.5)&(p[:,2]>.1)); P=cau(c,L*1.0,H+W*.4,f,mo,((.13,.02),(.13,.08),(.08,.13),(-.02,.12),(-.08,.04)),(.052,.05,.048,.048,.046,.03),('pelo','crina','pelo','crina','pelo'))
    CP=capa_(c,H,W,-.22,.25,.03)+[('sela' if KEY!='tigre_neve' else 'metal',.024,anel(n0+V3(0,-.03,.0),(0,.9,-.45),.026,.3))]; funde(pinta_base(li,H),capas=CP); olhos(n1,.066,-.125,.03,.026); E(n1+V3(0,-.215,-.015),(.032,.02,.022),'focinho'); [E(n1+V3(k*.1,.02,.12),(.05,.03,.055),'pelo') for k in(-1,1)]; [E(n1+V3(k*.1,-.008,.12),(.03,.012,.035),'claro') for k in(-1,1)]
    [C(n1+V3(k*.05,-.185,-.055),n1+V3(k*.056,-.165,-.24),.026,.004,'dente',7) for k in(-1,1)]; [tufo(n1+V3(k*.11,-.01,-.03-j*.04),V3(k*.8,.3,-.6),.14,.038,'claro',j%2) for k in(-1,1) for j in range(3)]; [tufo(n1+V3(x,.05,.11),V3(x*2,1,.5),.14,.035,'pelo' if j%2 else 'crina',4+j%2,.2) for j,x in enumerate((-.07,-.03,.01,.05,.08))]; dedos(q,'claro')
    fio([n1+V3(-.13,-.06,.0),n1+V3(-.075,-.15,.0),n1+V3(0,-.175,.035),n1+V3(.075,-.15,.0),n1+V3(.13,-.06,.0)],.013,'sela' if KEY!='tigre_neve' else 'metal',5); redea(n1+V3(0,-.12,-.02),n0,c,H,W,.1,'sela' if KEY!='tigre_neve' else 'metal'); assento(c,H,W,alt=.02)
    if TEM('gema'): gema(n0+V3(0,-.235,-.13),(0,-1,.05),.036)
    else: E(n0+V3(0,-.23,-.12),(.04,.02,.04),'metal')
    if KEY=='tigre_neve': [placa(n0+V3(k*.13,-.16,-.06),(k*.8,-1,.1),(0,0,1),.07,.09,'metal','metal',LOS,.03,g=104) for k in(-1,1)]
    if FL('borla'): [borla(c(sg*(W*1.14+.05),y,H-.06)) for sg in(-1,1) for y in(-.2,.0,.23)]
    [E(c(sg*(W*1.13+.045),y,H+.07),(.012,.035,.035),'metal') for sg in(-1,1) for y in(-.13,.15)]
def leao(f,mo):
    H,L,W=.54,.47,.185; b,pi,c,q=felino_(f,mo,H,L,W,1.2,1.0,(.12,.084,.07,.07),(.135,.084,.062,.066)); n0=c(0,-L*.7,H+.13); n1=c(0,-L*.7-.24,H+.34+pi*.2); cap(n0,n1,.2,.15,'crina2'); eli(n1+V3(0,-.07,0),(.13,.13,.13),'pelo'); eli(n1+V3(0,-.2,-.045),(.078,.09,.062),'claro'); eli(n1+V3(0,-.17,-.1),(.056,.07,.042),'claro')
    P=cau(c,L*1.0,H+W*.35,f,mo,((.12,-.06),(.08,-.15),(.05,-.15),(.05,-.05)) if mo!='corre' else ((.15,.02),(.15,-.03),(.14,-.04),(.1,.02)),(.04,.032,.028,.026,.03),'pelo'); funde(pinta_base(None,H),capas=capa_(c,H,W,-.2,.25,.02)+cinta(c,.02,W,H))
    [tufo(P[-1]+V3(S(a)*.02,0,Co(a)*.02),(P[-1]-P[-2]).normalized()+V3(S(a)*.4,0,Co(a)*.4),.18,.05,'crina2',k%2+8,.2) for k,a in enumerate(i*TAU/6 for i in range(6))]; C(P[-1]-(P[-1]-P[-2])*.25,P[-1],.036,.036,'metal',7)
    olhos(n1,.07,-.185,.035,.024); E(n1+V3(0,-.29,-.02),(.038,.02,.026),'focinho'); dedos(q,'claro')
    vw=.05*S(f*TAU*2) if mo=='corre' else .01*S(f*TAU)
    for r_,(u,l,n,r,ms) in enumerate(((.02,.15,14,.13,('crina','crina2')),(.22,.2,15,.15,('crina2','crina')),(.48,.23,16,.17,('crina','crina2')),(.78,.24,16,.185,('crina2','crina')),(1.05,.24,15,.195,('crina','crina2')))):
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.3; d=V3(S(a),0,Co(a)); fr=-.55 if r_==0 else 0; tufo(o+V3(d.x*r,0,d.z*r),V3(d.x*.8,.72+fr+vw*3,d.z*.8-.5),l*(1.25 if d.z<-.4 else 1),.06,ms[k%2],r_*2+k%2+20,.2)
    [tufo(n0+V3(x,-.2,-.06),V3(x*1.5,-.35,-1),.3-abs(x)*.5,.06,'crina' if j%2 else 'crina2',40+j%2,.1) for j,x in enumerate((-.14,-.09,-.045,0,.045,.09,.14))]
    [E(n1+V3(k*.12,-.06,.12),(.045,.03,.05),'pelo') for k in(-1,1)]
    o=n1+V3(0,-.16,.115); fio([n1+V3(k_*.14,-.07,.07) if abs(k_)==1 else o+V3(k_*.12,0,0) for k_ in(-1,-.5,0,.5,1)],.024,'metal',6); [C(n1+V3(k*.09,-.11,.11),n1+V3(k*.13,.02,.22),.026,.003,'metal',5) for k in(-1,1)]; C(o,o+V3(0,.04,.13),.03,.003,'metal',5); gema(o+V3(0,-.02,.0),(0,-1,.4),.028)
    assento(c,H,W,alt=.02,arco=1.25); [fio([c(sg*W*.9,-.12,H+W*.6),n0+V3(sg*.2,-.05,.0),n0+V3(sg*.1,-.24,-.12)],.013,'sela',5) for sg in(-1,1)]
    for sg in(-1,1): gema(c(sg*(W*1.13+.05),.03,H-.0),(sg,0,0),.034); C(c(sg*(W*1.13+.045),.03,H-.05),c(sg*(W*1.13+.045),.03,H-.12),.02,.004,'metal',5)
    if FL('borla'): [borla(c(sg*(W*1.14+.05),y,H-.05)) for sg in(-1,1) for y in(-.17,.13,.24)]
def lobo(f,mo):
    H,L,W=.51,.45,.18; b,pi,c,q=felino_(f,mo,H,L,W,1.22,1.0); n0=c(0,-L*.72,H+.12); n1=c(0,-L*.72-.25,H+.28+pi*.2); cap(n0,n1,.19,.135,'pelo'); eli(n1,(.13,.13,.115),'pelo'); s=n1+V3(0,-.27,-.07); cap(n1+V3(0,-.09,-.02),s,.078,.05,'claro'); cap(n1+V3(0,-.07,-.09),s+V3(0,.05,-.075),.048,.034,'claro')
    P=cau(c,L*1.0,H+W*.4,f,mo,((.12,.09),(.14,.02),(.12,-.1),(.06,-.15)) if mo!='corre' else ((.14,.06),(.16,.02),(.15,-.03),(.12,-.05)),(.06,.095,.1,.075,.015),('pelo','pelo','pelo','claro')); funde(pinta_base(None,H),capas=capa_(c,H,W,-.2,.26,.05)+cinta(c,-.08,W,H))
    olhos(n1,.088,-.105,.035,.025); E(s+V3(0,-.045,.022),(.032,.024,.026),'focinho'); [C(s+V3(k*.032,.02,-.015),s+V3(k*.034,.015,-.085),.016,.002,'dente',6) for k in(-1,1)]; [C(s+V3(k*.04,.07,-.07),s+V3(k*.055,.06,.015),.016,.002,'dente',6) for k in(-1,1)]; [C(s+V3(k*.048,.05+.03*i,-.03),s+V3(k*.05,.05+.03*i,-.06),.01,.002,'dente',5) for k in(-1,1) for i in range(3)]
    [C(n1+V3(k*.07,.03,.08),n1+V3(k*.12,.0,.3),.058,.005,'pelo',7) for k in(-1,1)]; [C(n1+V3(k*.072,.005,.09),n1+V3(k*.118,-.02,.25),.034,.004,'claro',6) for k in(-1,1)]; [C(n1+V3(k*.02,-.09,.075),n1+V3(k*.1,-.075,.07),.02,.012,'crina',6) for k in(-1,1)]
    for r_,(u,l,n,m) in enumerate(((.12,.17,12,('crina','pelo')),(.4,.21,14,('pelo','crina')),(.7,.23,15,('crina','pelo')),(1.0,.23,14,('pelo','crina')))):
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.3; d=V3(S(a),0,Co(a)); ba_=d.z<-.3; tufo(o+d*(.11+.07*u),d*.75+V3(0,.95 if not ba_ else .25,-.4 if ba_ else 0),l,.058,'claro' if ba_ else m[k%2],r_*2+k%2,.12)
    [tufo(P[j]+V3(S(a)*.06,.0,Co(a)*.06),(P[j+1]-P[j]).normalized()+V3(S(a)*.5,0,Co(a)*.5),.2,.05,('pelo','crina','claro')[(k+j)%3],k%2+10,.1) for j in(1,2,3) for k,a in enumerate(i*TAU/7 for i in range(7))]; tufos_perna([(p,j,t,s_,j) for p,t,t_,s_,j in q],'pelo',.13,.04,6,.75); dedos(q,'claro')
    redea(s+V3(0,.12,0),n0,c,H,W,.075); fio([s+V3(-.07,.13,-.02),s+V3(0,.09,.06),s+V3(.07,.13,-.02)],.014,'sela',5); assento(c,H,W,alt=.02); alforje(c,W+.075,.24,H+.0,1.1); [fio([n0+V3(k*.19,.03,.02),n0+V3(0,-.23,-.12)],.02,'sela',6) for k in(-1,1)]; E(n0+V3(0,-.245,-.12),(.036,.018,.036),'aco' if TEM('aco') else 'metal')
    for sg in(-1,1): osso_(c(sg*(W+.06),-.17,H+.12),c(sg*(W+.075),-.16,H-.04)); osso_(c(sg*(W+.055),-.12,H+.12),c(sg*(W+.08),-.11,H-.01),.015); osso_(c(sg*.1,.27,H+W+.05),c(sg*.17,.33,H+W-.03))
    if FL('arm'):
        for sg in(-1,1): [placa(c(sg*(W*1.48),-.24,H+.13-.085*k),(sg,-.1,.35-.1*k),(0,0,1),.14-.01*k,.075,'aco','sela',HEX,.045,.86,106+2*(k%2)) for k in range(3)]
        placa(n0+V3(0,-.225,-.13),(0,-1,.1),(0,0,1),.13,.12,'aco','sela',ESCU,.04,.86); C(n0+V3(0,-.24,-.13),n0+V3(0,-.33,-.12),.05,.004,'aco',4); saiote(c,W*1.18,-.06,.3,H-.0,H-.14,'manta2','metal',3,f,mo,.03)
def raposa(f,mo):
    vd=KEY=='raposa_verde'; H,L,W=.53,.43,.155; b,pi,c,q=felino_(f,mo,H,L,W,1.14,1.02,(.105,.066,.046,.052),(.13,.072,.046,.052),tag=('pelo','pata')); n0=c(0,-L*.72,H+.11); n1=c(0,-L*.72-.19,H+.36+pi*.2); cap(n0,n1,.15,.11,'claro'); eli(n1,(.135,.125,.112),'pelo'); s=n1+V3(0,-.25,-.075); cap(n1+V3(0,-.08,-.025),s,.07,.03,'pelo'); eli(n1+V3(0,-.1,-.085),(.056,.1,.034),'claro'); [eli(n1+V3(k*.095,-.03,-.05),(.055,.07,.055),'claro') for k in(-1,1)]
    P=cau(c,L*1.0,H+W*.4,f,mo,((.12,.02),(.16,-.02),(.17,-.0),(.13,.09),(.06,.12)) if mo!='corre' else ((.13,.04),(.17,.02),(.17,.0),(.15,.03),(.11,.05)),(.05,.1,.14,.135,.09,.015),('pelo','claro','claro','claro','claro'))
    def pt_(p,n,t): t=pinta_base(None,H)(p,n,t); t=np.where((t=='pata')&(p[:,2]<.13),'claro',t); return np.where((t=='pelo')&vd&(p[:,1]>-.28)&(p[:,2]>H-.06)&(S_(p[:,1]*62+S_(p[:,2]*30)*2)*S_(p[:,2]*58+p[:,1]*20)>.55),'lista',t) if vd else t
    funde(pt_,capas=[('sela' if vd else 'couro',.018,caixa(.06+c(0,0,0).y,.105,H-W+c(0,0,0).z))]); olhos(n1,.062,-.1,.02,.032); E(s+V3(0,-.024,.012),(.028,.024,.024),'focinho')
    for k in(-1,1):
        A0=n1+V3(k*.08,.02,.07); B0=A0+V3(k*.09,.05,.17); C(A0,B0,.066,.05,'crina',8); C(B0,B0+V3(k*.05,.05,.13),.05,.012,'crina',8); C(A0+V3(k*-.005,-.03,.02),B0+V3(k*.02,-.012,.05),.042,.01,'claro',6)
        if vd and k>0: C(B0+V3(k*.05,.05,.13),B0+V3(k*.02,-.02,.17),.022,.004,'crina',6)
    for r_,(u,l,n) in enumerate(((.12,.17,11),(.42,.23,13),(.75,.26,14),(1.05,.25,13))):
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.3; d=V3(S(a),0,Co(a)); tufo(o+d*(.085+.06*u),V3(d.x*.8,.8 if d.z>-.2 else .05,d.z*.8-.25),l*(1.2 if d.z<-.3 else 1),.054,'claro',r_*2+k%2,.2)
    [tufo(n0+V3(x,-.17,-.06),V3(x*1.5,-.3,-1),.27-abs(x)*.5,.055,'claro',40+j%2,.1) for j,x in enumerate((-.12,-.07,-.025,.025,.07,.12))]
    for j,(o,r,n) in enumerate(((P[1],.08,8),(P[2],.12,10),(P[3],.125,10),(P[4],.09,8))): dr=(P[j+2]-P[j+1]).normalized(); [tufo(o+V3(S(a)*r,0,Co(a)*r),dr*1.2+V3(S(a)*.6,0,Co(a)*.6),.2,.056,'claro',j*2+k%2+8,.05) for k,a in enumerate(i*TAU/n+j for i in range(n))]
    dedos(q,'claro',.026); redea(s+V3(0,.1,.0),n0,c,H,W,.055,'couro'); fio([s+V3(-.055,.1,-.01),s+V3(0,.07,.055),s+V3(.055,.1,-.01)],.013,'couro',5); assento(c,H,W,alt=.015,arco=1.2,estribo=False)
    for sg in(-1,1): placa(c(sg*(W*1.1),-.0,H+.09),(sg,0,.4),(0,0,1),.13,.07,'couro' if vd else 'metal','metal',PONTA,.03,.66)
    if vd: gema(n0+V3(0,-.23,-.1),(0,-1,.05),.036); [placa(n0+V3(k*.1,-.17,-.06),(k*.8,-1,.1),(k*.5,0,1),.05,.09,'couro','metal',LOS,.03,g=104) for k in(-1,1)]; [C(c(sg*(W*1.14+.02),.02,H-.0),c(sg*(W*1.14+.03),.02,H-.13),.05,.012,'couro',5) for sg in(-1,1)]; [pena(n1+V3(k*.03,-.05,.115),V3(k*.2,-1,-.3),.13,.018,V3(0,-.4,1),'claro',44,0) for k in(-1,1)]
    else: [(C(c(sg*(W+.055),.03,H-.02-.07*j),c(sg*(W+.055),.24,H-.02-.07*j),.036,.036,'papel',8),[C(c(sg*(W+.056),.09+.08*i,H-.02-.07*j),c(sg*(W+.056),.11+.08*i,H-.02-.07*j),.041,.041,'couro',8) for i in(0,1)]) for sg in(-1,1) for j in(0,1)]
def urso(f,mo):
    H,L,W=.52,.47,.225; b,pi,c,q=felino_(f,mo,H,L,W,1.16,1.06,(.15,.115,.092,.088),(.165,.115,.088,.088)); eli(c(0,-L*.45,H+W*.75),(W*.8,.22,.12),'pelo'); n0=c(0,-L*.72,H+.08); n1=c(0,-L*.72-.3,H+.13+pi*.25); cap(n0,n1,.22,.15,'pelo'); eli(n1,(.155,.15,.135),'pelo'); s=n1+V3(0,-.24,-.05); cap(n1+V3(0,-.1,-.02),s,.092,.064,'pelo'); cap(n1+V3(0,-.08,-.1),s+V3(0,.06,-.09),.055,.038,'pelo'); cap(c(0,L*1.0,H+.06),c(0,L*1.18,H+.03),.06,.045,'pelo')
    CP=[('couro',.022,anel(n0+V3(0,.05,-.02),(0,.92,-.4),.03,.4))]+cinta(c,.12,W,H,'couro',.022); CP=(capa_(c,H,W,-.02,.4,-.02)+CP) if FL('pano') else CP; funde(pinta_base(None,H,False),capas=CP)
    olhos(n1,.098,-.13,.045,.025); [C(n1+V3(k*.05,-.15,.085),n1+V3(k*.13,-.1,.085),.024,.014,'crina',6) for k in(-1,1)]; E(s+V3(0,-.055,.022),(.046,.03,.036),'focinho'); [C(s+V3(k*.036,.0,-.02),s+V3(k*.038,-.005,-.085),.017,.002,'dente',6) for k in(-1,1)]; [C(s+V3(k*.036,.05,-.09),s+V3(k*.045,.045,-.02),.015,.002,'dente',6) for k in(-1,1)]; E(s+V3(0,.03,-.05),(.042,.05,.018),'manta' if FL('pano') and KEY=='urso_negro' else 'focinho'); [E(n1+V3(k*.13,.01,.13),(.058,.035,.06),'pelo') for k in(-1,1)]; [E(n1+V3(k*.133,-.02,.13),(.034,.014,.036),'crina') for k in(-1,1)]
    for r_,(u,l,n) in enumerate(((.38,.17,12),(.68,.2,14),(.98,.21,14))):
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.3; d=V3(S(a),0,Co(a)); tufo(o+d*(.14+.07*u),V3(d.x*.6,.95 if d.z>-.3 else .3,d.z*.6-.3),l,.062,('pelo','claro','crina')[(k+r_)%3],r_*2+k%2,.2)
    tufos_perna([(p,j,tr,sg,j) for p,t,tr,sg,j in q if not tr],'pelo',.13,.045,7,.7); [E(p+V3(k*.055,-.1,.01),(.034,.04,.03),'pata') for p,t,tr,sg,j in q for k in(-1,0,1)]; [C(p+V3(k*.055,-.135,.005),p+V3(k*.058,-.2,-.03),.018,.003,'garra',5) for p,t,tr,sg,j in q for k in(-1,0,1)]
    assento(c,H,W,alt=.03,m='couro',arco=1.1,estribo=False); C(c(-W*.7,-.24,H+W*1.1),c(W*.7,-.24,H+W*1.1),.03,.03,'aco',7); [C(c(k*W*.4,-.23,H+W*1.1),c(k*W*.35,-.2,H+W*1.1+.15),.022,.022,'aco',6) for k in(-1,1)]; C(c(-W*.36,-.2,H+W*1.1+.15),c(W*.36,-.2,H+W*1.1+.15),.024,.024,'aco',7)
    alforje(c,W+.09,.18,H+.04,1.25,'couro'); alforje(c,W+.07,.38,H+.0,1.05,'couro'); C(c(-W*.95,.36,H+W+.05),c(W*.95,.36,H+W+.05),.075,.075,'manta',10); [C(c(k*W*.5-.02,.36,H+W+.05),c(k*W*.5+.02,.36,H+W+.05),.082,.082,'couro',10) for k in(-1,1)]; [E(c(k*W*.96,.36,H+W+.05),(.012,.045,.045),'couro') for k in(-1,1)]
    for p,t,tr,sg,j in q:
        if tr: placa(j.lerp(c(sg*W*.7,L*.6,H),.4)+V3(sg*.19,.0,-.02),(sg,.05,.1),(0,-.1,1),.15,.16,'aco','metal',HEX,.035,.74); E(j+V3(sg*.14,.0,-.03),(.04,.078,.078),'metal'); E(j+V3(sg*.17,.0,-.03),(.024,.045,.045),'aco' if not TEM('gema') else 'gema')
        else: [C(t.lerp(j,u),t.lerp(j,u+.2),.106,.112,'couro',10) for u in(.02,.32)]; E(t.lerp(j,.25)+V3(sg*.11,0,0),(.014,.03,.03),'metal' if not TEM('gema') else 'gema')
    if FL('pano'): saiote(c,W*1.18,-.02,.26,H+.02,H-.13,'manta','metal',1 if not FL('borla') else 2,f,mo,.02)
    if FL('borla'): [borla(c(sg*(W*1.18+.03),y,H-.13)) for sg in(-1,1) for y in(.0,.12,.24)]
    if TEM('gema'): gema(c(0,-.24,H+W*1.1+.03),(0,-1,.6),.035)
def varano(f,mo):
    H,L,W=.5,.46,.2; b,pi,c,q=felino_(f,mo,H,L,W,1.12,1.08,(.13,.095,.074,.072),(.15,.1,.074,.074),tag=('pelo','pata')); n0=c(0,-L*.72,H+.09); n1=c(0,-L*.72-.24,H+.33+pi*.2); cap(n0,n1,.16,.105,'pelo'); eli(n1+V3(0,-.02,.0),(.112,.125,.09),'pelo'); s=n1+V3(0,-.25,-.045); cap(n1+V3(0,-.08,-.01),s,.085,.056,'pelo'); cap(n1+V3(0,-.05,-.075),s+V3(0,.02,-.045),.06,.044,'claro'); cap(n0+V3(0,-.1,-.05),n1+V3(0,-.07,-.05),.12,.07,'claro')
    P=cau(c,L*.98,H+W*.2,f,mo,((.18,-.05),(.2,-.03),(.18,.06),(.13,.13),(.05,.16),(-.06,.12)) if mo!='corre' else ((.2,.02),(.22,.02),(.2,.05),(.17,.08),(.12,.1),(.05,.1)),(.17,.135,.105,.08,.058,.036,.01),'pelo'); esc=('lista',lambda p:(S_(p[:,1]*70+S_(p[:,2]*52)*1.6)*S_(p[:,2]*66+np.abs(p[:,0])*40)>.42)); funde(pinta_base(esc,H),capas=capa_(c,H,W,-.19,.2,.06)+cinta(c,-.05,W,H)+[('sela',.022,anel(n0+V3(0,-.02,.0),(0,.9,-.45),.026,.3))])
    olhos(n1,.082,-.075,.035,.024); [C(n1+V3(k*.05,-.12,.07),n1+V3(k*.1,-.02,.07),.022,.014,'lista',6) for k in(-1,1)]; [E(s+V3(k*.03,-.04,.03),(.01,.012,.01),'olho' if 0 else 'garra') for k in(-1,1)]; [C(s+V3(k*(.045+.008*i),.0+i*.045,-.012),s+V3(k*(.047+.008*i),-.005+i*.045,-.06),.013,.002,'dente',5) for k in(-1,1) for i in range(4)]
    [C(p+V3(k*.05,-.1,.02),p+V3(k*.056,-.21,-.03),.027,.003,'osso',6) for p,t,tr,sg,j in q for k in(-1,0,1)]
    def leque(o,R_,a0,a1,n,d,r0=.03,g=60):   # membrana com nervuras de osso
        o=Vector(o); d=Vector(d).normalized(); PT=[]
        for i in range(n): a=a0+(a1-a0)*i/(n-1); u=V3(S(a),0,Co(a)); PT.append((o+u*r0,o+(u+d*.55).normalized()*R_*(1-.12*(i%2)-.25*abs(i/(n-1)-.5))))
        for i in range(n-1): (p0,e0),(p1,e1)=PT[i],PT[i+1]; m_=(e0+e1)/2; m_=m_.lerp((p0+p1)/2,.12); poli([p0,e0,m_,e1,p1],[(0,1,2,3,4)],'crina',g+i%2)
        [C(p,e+(e-p).normalized()*.03,.013,.004,'crista',5) for p,e in PT]
    leque(n1+V3(0,.07,-.0),.36,-2.35,2.35,13,(0,1,.1),.09)
    for sd in(0,):   # vela das costas, atrás da sela
        Z=[(.24+.075*i,(.1,.2,.26,.27,.23,.16,.08)[i]) for i in range(7)]; B_=[c(0,y,H+W*.75-(y-.2)*.16) for y,h in Z]; T_=[b_+V3(0,.08,h) for b_,(y,h) in zip(B_,Z)]
        for i in range(6): m_=((T_[i]+T_[i+1])/2).lerp((B_[i]+B_[i+1])/2,.14); poli([B_[i],T_[i],m_,T_[i+1],B_[i+1]],[(0,1,2,3,4)],'crina',70+i%2); poli([B_[i]+V3(.02,0,0),T_[i]+V3(.012,0,0),m_+V3(.012,0,0),T_[i+1]+V3(.012,0,0),B_[i+1]+V3(.02,0,0)],[(0,1,2,3,4)],'crina',72+i%2)
        [C(b_,t_+V3(0,.01,.02),.014,.004,'crista',5) for b_,t_ in zip(B_,T_)]
    redea(n1+V3(0,-.1,-.02),n0,c,H,W,.1); fio([n1+V3(-.1,-.09,-.06),n1+V3(-.075,-.11,.085),n1+V3(.075,-.11,.085),n1+V3(.1,-.09,-.06)],.013,'sela',5); assento(c,H,W,alt=.02); alforje(c,W+.08,.2,H+.0,1.05)
    E(n0+V3(0,-.2,-.11),(.036,.018,.036),'metal'); [osso_(c(sg*(W+.055),-.17,H+.13),c(sg*(W+.075),-.16,H-.03)) for sg in(-1,1)]; [osso_(c(sg*(W+.05),-.12,H+.13),c(sg*(W+.075),-.11,H+.01),.015) for sg in(-1,1)]
    if FL('esp'): [C(c(sg*(W*1.13+.03),-.15+.08*k,H-.05),c(sg*(W*1.13+.05),-.15+.08*k,H-.15),.022,.003,'aco',4) for sg in(-1,1) for k in range(5)]
    if FL('arm'):
        for sg in(-1,1): [placa(c(sg*(W*1.14),-.3,H+.1-.09*k),(sg,-.25,.4-.1*k),(0,0,1),.13,.08,'aco','metal',HEX,.045,.76,106+2*(k%2)) for k in range(2)]
        placa(n0+V3(0,-.2,-.1),(0,-1,.1),(0,0,1),.16,.17,'aco','metal',ESCU,.045,.76); E(n0+V3(0,-.26,-.08),(.045,.03,.05),'metal'); [borla(c(sg*(W*1.13+.045),-.17+.065*k,H-.09)) for sg in(-1,1) for k in range(6)]
def bipede(f,mo,c,H,W,abre,l1,l2,rs,ps,amp=.3,alt=.22,y0=.04):
    o=[]
    for s in(-1,1):
        ph=(f+(0 if s<0 else .5))%1; y=Co(ph*TAU)*amp if mo=='corre' else .1*s; al=max(0,S(ph*TAU))*alt if mo=='corre' else 0; q=c(s*abre,y0,H-.06); p=V3(s*(abre+.01),y-.02+y0*.5,.045+al); t=p+V3(0,.1+al*.5,l2); j=ik(q,t,l1,l1,-1); cap(q,j,rs[0],rs[1],ps[0]); cap(j,t,rs[1]*.85,rs[2],ps[1]); cap(t,p,rs[2],rs[3],ps[1]); o.append((p,t,s,j))
    return o
def raptor(f,mo):
    H,W=.66,.175; b=anda(f,mo)+(0 if mo=='corre' else .01*S(f*TAU)); in_=.06 if mo=='corre' else 0; c=lambda x,y,z:V3(x,y,z+b+y*in_); eli(c(0,-.06,H),(W*1.02,.27,W*1.05),'pelo'); eli(c(0,.12,H+.0),(W*1.0,.24,W*1.0),'pelo'); eli(c(0,-.22,H+.02),(W*.86,.17,W*.95),'pelo'); eli(c(0,-.12,H-.06),(W*.8,.26,W*.8),'claro')
    n0=c(0,-.26,H+.08); n1=c(0,-.42,H+.4+.02*S(f*TAU*2)); cap(n0,n1,.14,.1,'pelo'); cap(n0+V3(0,-.05,-.03),n1+V3(0,-.05,-.05),.11,.07,'claro'); eli(n1+V3(0,-.03,.03),(.1,.12,.088),'pelo'); s=n1+V3(0,-.27,.0); cap(n1+V3(0,-.08,.02),s,.084,.062,'pelo'); cap(n1+V3(0,-.05,-.055),s+V3(0,.03,-.075),.056,.042,'claro')
    P=cau(c,.26,H+.04,f,mo,((.18,.0),(.18,.05),(.15,.1),(.1,.14),(.04,.14)) if mo!='corre' else ((.2,.03),(.2,.03),(.18,.05),(.16,.07),(.12,.07)),(.14,.108,.08,.055,.034,.008),'pelo'); q=bipede(f,mo,c,H,W,.13,.25,.2,(.135,.08,.052,.05),('pelo','pata'))
    for s_ in(-1,1): a=c(s_*.13,-.27,H-.0); e=a+V3(s_*.05,-.05,-.13); h=e+V3(0,-.12,.0+.02*S(f*TAU*2)); cap(a,e,.062,.044,'pelo'); cap(e,h,.042,.034,'pata'); [C(h+V3(k*.022,-.02,-.01),h+V3(k*.028,-.05,-.085),.018,.003,'garra',5) for k in(-1,0,1)]
    li=('lista',lambda p:(p[:,2]>H+.02)&(S_(p[:,1]*38+np.abs(p[:,0])*14)>.35)&((p[:,1]>.28)|(p[:,1]<-.24))); funde(pinta_base(li,H),capas=[('sela',.022,caixa(.02,.065,H-W+c(0,0,0).z)),('sela',.022,anel(n0+V3(0,.02,.0),(0,.85,-.5),.028,.28))]+capa_(c,H,W,-.19,.17,-.06,'manta','aco',.035)+[('metal' if FL('penas') else 'aco',.03,anel(P[2],(P[3]-P[1]),.04,.2))])
    for p,t,s_,j in q: [C(p+V3(k*.055,-.06,.01),p+V3(k*.08,-.17,-.0),.04,.032,'pata',6) for k in(-1,0,1)]; [C(p+V3(k*.08,-.165,.015),p+V3(k*.085,-.25,-.035),.032,.003,'garra',6) for k in(-1,0,1)]
    olhos(n1,.088,-.08,.05,.026); [C(s+V3(k*(.05+.006*i),-.02+i*.042,-.02),s+V3(k*(.052+.006*i),-.022+i*.042,-.068),.013,.002,'dente',5) for k in(-1,1) for i in range(5)]; [E(s+V3(k*.03,-.045,.035),(.011,.012,.01),'garra') for k in(-1,1)]
    placa(n1+V3(0,-.1,.105),(0,-.35,1),(0,1,0),.11,.1,'aco','aco',HEX,.03,.7); C(n1+V3(0,-.12,.12),n1+V3(0,-.17,.32),.05,.004,'osso',7); [C(n1+V3(k*.1,-.1,.1),n1+V3(k*.16,-.12,.13),.026,.004,'aco',5) for k in(-1,1)]
    [C(n1.lerp(n0,u)+V3(0,.08+.05*u,.04),n1.lerp(n0,u)+V3(0,.2+.05*u,.13),.036,.004,'crina',5) for u in(-.1,.15,.4,.65,.9)]
    assento(c,H,W,y=-.02,alt=.025,m='manta',mb='aco',estribo=False); [C(c(k*W*.6,y,H+W+.05),c(k*W*1.0,y+(.05 if y>0 else -.04),H+W+.22),.036,.003,'osso',6) for k in(-1,1) for y in(.18,-.19)]; [C(P[2]+V3(S(a)*.09,0,Co(a)*.09),P[2]+V3(S(a)*.2,.0,Co(a)*.2),.028,.003,'metal' if FL('penas') else 'aco',5) for a in(-1.6,-.6,.4,1.4)]
    redea(n1+V3(0,-.1,.01),n0,c,H,W,.095); fio([n1+V3(-.09,-.1,-.08),n1+V3(-.095,-.1,.02),n1+V3(-.07,-.1,.1)],.014,'sela',5); fio([n1+V3(.09,-.1,-.08),n1+V3(.095,-.1,.02),n1+V3(.07,-.1,.1)],.014,'sela',5)
    for sg in(-1,1): [C(c(sg*(W+.045),.08+.05*k,H-.02),c(sg*(W+.06),.08+.05*k,H-.14+.02*k),.022,.003,'osso',6) for k in range(3)]; E(c(sg*(W+.04),-.2,H+.06),(.024,.045,.045),'aco')
    if FL('colar'): [C(n0+V3(S(a)*.15,-Co(a)*.14,.02),n0+V3(S(a)*.17,-Co(a)*.17,-.09),.02,.003,'osso',6) for a in(-1.2,-.7,-.2,.3,.8,1.3)]
    if FL('penas'):
        for sg in(-1,1): [pena(c(sg*(W+.03),.14+.03*k,H+.1-.03*k),V3(sg*.25,.55,-1),.26-.02*k,.038,V3(sg,0,.2),('pena1','pena2')[k%2],50+k%2,.05) for k in range(6)]
        [pena(c(.02,.2,H+W+.08),V3(S(a)*.9,.45,Co(a)),.32,.044,V3(0,-1,.3),('pena1','pena2','pena3')[k%3],54+k%2,.1) for k,a in enumerate((-1.1,-.75,-.4,0,.4,.75,1.1))]
def ave(f,mo):
    H,W=.68,.18; b=.045*S(f*TAU*2) if mo=='corre' else .01*S(f*TAU); c=lambda x,y,z:V3(x,y,z+b); eli(c(0,.02,H),(W*1.08,.33,W*1.16),'pelo'); eli(c(0,-.18,H+.03),(W*.92,.18,W*1.02),'pelo'); cap(c(0,.2,H+.04),c(0,.38,H+.12),.11,.05,'pelo')
    n0=c(0,-.27,H+.1); a1=c(0,-.42,H+.24); a2=c(0,-.4,H+.48); n1=c(0,-.47,H+.62); cap(n0,a1,.13,.092,'pelo'); cap(a1,a2,.09,.066,'pelo'); cap(a2,n1,.066,.07,'pelo'); eli(n1+V3(0,-.03,.005),(.08,.105,.076),'pelo')
    q=bipede(f,mo,c,H,W,.105,.25,.22,(.12,.066,.036,.034),('pelo','pata'),.3,.22,.05)
    CP=[('metal',.025,caixa(-.2,.21,H+.0+b)),('manta',.036,caixa(-.165,.175,H+.04+b))] if TEM('manta') else [('sela',.02,caixa(-.15,.16,H+.05+b))]
    funde(None,capas=CP+[('sela' if KEY!='ave_violeta' else 'metal',.018,anel(n0+V3(0,.02,-.02),(0,.75,-.65),.024,.24))])
    for p,t,s,j in q: [C(p+V3(k*.03,-.02,0),p+V3(k*.09,-.15+.02*abs(k),-.015),.034,.026,'pata',6) for k in(-1,0,1)]; [C(p+V3(k*.09,-.145+.02*abs(k),-.01),p+V3(k*.1,-.21+.02*abs(k),-.035),.026,.003,'garra',5) for k in(-1,0,1)]; C(p,p+V3(0,.1,-.02),.028,.004,'garra',5); [C(t.lerp(j,u),t.lerp(j,u+.05),.045,.045,'pata',8) for u in(.0,.18,.36)]; [pena(j.lerp(t,.0)+V3(S(a)*.05,Co(a)*.05,.06),V3(S(a)*.35,Co(a)*.35,-1),.17,.04,V3(S(a),Co(a),0),'pelo' if k%2 else 'claro',30+k%2,0) for k,a in enumerate(i*TAU/8 for i in range(8))]
    s=n1+V3(0,-.11,.0); C(s+V3(0,.03,0),s+V3(0,-.12,-.01),.062,.042,'bico',9); C(s+V3(0,-.11,-.008),s+V3(0,-.2,-.11),.042,.004,'bico',8); C(s+V3(0,.02,-.04),s+V3(0,-.09,-.06),.036,.012,'bico',7); olhos(n1,.07,-.06,.022,.024); [E(n1+V3(k*.072,-.03,-.012),(.016,.032,.03),'metal') for k in(-1,1)]
    for r_ in range(4):
        u=r_/3; o=n1.lerp(a2,u*.0)
        for k in range(5): a=-.9+k*.45; pena(n1+V3(S(a)*.05,.02+.045*r_,.06-.02*r_),V3(S(a)*.75,1,.55-.35*r_-.12*abs(a)+.15*S(f*TAU+r_)),.3-.03*abs(a)-.02*r_,.04,V3(S(a),-.3,1),'crina',(r_+k)%2,.28)
    for (o0,o1,r0,r1,n,l) in ((a2,n1,.066,.07,8,.12),(a1,a2,.09,.066,10,.14),(n0,a1,.13,.092,12,.17)): [pena(o0.lerp(o1,v)+V3(S(a)*(r0+(r1-r0)*v),-Co(a)*(r0+(r1-r0)*v),0),V3(S(a)*.35,-Co(a)*.35,-1),l,.042,V3(S(a),-Co(a),.2),'claro' if (k+int(v*4))%3==0 else 'pelo',34+k%2,0) for v in(.25,.75) for k,a in enumerate(i*TAU/n for i in range(n))]
    for s_ in(-1,1): asa_fechada(lambda x,y,z:c(x,y+.02,z-.05),H,.42,W,s_,'pena',.95,abre=.1,cor=('asa','membr','pelo'))
    for r_,(n,l,zz,an) in enumerate(((7,.5,.95,1.0),(8,.6,.55,1.2),(7,.62,.12,1.1),(6,.55,-.25,.8))):   # cauda de galo: plumas em arco
        for k in range(n): a=-an+2*an*k/(n-1); sw=.08*S(f*TAU*2+k*.5) if mo=='corre' else .03*S(f*TAU+k); o=c(S(a)*.05,.34,H+.12-.03*r_); pena(o,V3(S(a)*.55+sw,1,zz+sw),l*(1-.12*abs(a)),.055,V3(0,-.5,1),('crina','membr','asa','crina')[(k+r_)%4],12+(k+r_)%2,.42)
    red=n1+V3(0,-.05,-.03); redea(red,n0,c,H,W,.075); assento(c,H,W,.0,.03)
    if TEM('gema'): gema(n0+V3(0,-.19,-.05),(0,-1,.1),.036)
    if FL('borla'): [borla(c(sg*(W*1.14+.05),y,H-.02)) for sg in(-1,1) for y in(-.17,.0,.17)]
    [E(c(sg*(W*1.12+.05),y,H+.09),(.012,.035,.025),'metal') for sg in(-1,1) for y in(-.1,.1)] if TEM('manta') else 0
def cabeca_cervo(c,n0,n1):
    eli(n1+V3(0,-.03,0),(.088,.105,.086),'pelo'); s=n1+V3(0,-.26,-.1); cap(n1+V3(0,-.08,-.03),s,.074,.048,'pelo'); eli(s+V3(0,-.014,.004),(.05,.042,.044),'focinho'); cap(n1+V3(0,-.05,-.07),s+V3(0,.05,-.022),.05,.035,'claro'); return s
def cervo(f,mo):
    H,L,W=.65,.42,.16; b,pi=passo(f,mo); c=lambda x,y,z:V3(x,y,z+b-y*pi*.35); tronco(c,H,L,W,1.12,1.06); q=pernas(f,mo,c,H,L,W,'casco',(.108,.06,.036,.036),(.13,.07,.038,.037)); n0=c(0,-L*.74,H+.11); n1=c(0,-L*.74-.18,H+.48+b*.4+pi*.15); cap(n0,n1,.155,.088,'pelo'); s=cabeca_cervo(c,n0,n1); cap(c(0,L*.95,H+W*.5),c(0,L*1.24,H+W*.75+(.06 if mo=='corre' else -.12)),.062,.025,'claro')
    funde(pinta_base(('claro',lambda p:(p[:,1]>L*.88)&(p[:,2]>H-.12)),H),capas=capa_(c,H,W,-.22,.24,.06)+cinta(c,.0,W,H)+[('sela',.015,anel(n1+V3(0,-.2,-.085),(0,.9,.4),.013,.12)),('sela',.015,anel(n1+V3(0,-.03,0),(0,.6,-.8),.013,.15))]); olhos(n1,.078,-.09,.015,.023)
    for k in(-1,1): pena(n1+V3(k*.07,.02,.045),V3(k*1,.35,.3),.21,.05,V3(0,-1,.4),'pelo',0,.05); pena(n1+V3(k*.08,.006,.043),V3(k*1,.35,.28),.15,.028,V3(0,-1,.4),'claro',1,.05)
    for k in(-1,1):   # galhada da arte: haste comprida para trás, com pontas viradas para cima; a ponta é cristal
        PP_=[V3(k*.04,.0,.08),V3(k*.12,.12,.15),V3(k*.2,.28,.19),V3(k*.26,.44,.22),V3(k*.28,.56,.32)]; PP_=[n1+p for p in PP_]; R_=(.034,.032,.028,.024,.018)
        for j in range(4): C(PP_[j],PP_[j+1],R_[j],R_[j+1],'chifre',7); E(PP_[j+1],(R_[j+1],)*3,'chifre')
        for o,d,r in((PP_[0],(.02,-.12,.2),.024),(PP_[1],(.05,-.04,.28),.025),(PP_[1].lerp(PP_[2],.5),(.06,.02,.29),.024),(PP_[2],(.06,.05,.28),.023),(PP_[3],(.05,.02,.27),.021),(PP_[4],(.0,.06,.2),.018),(PP_[2],(.13,.05,-.03),.018),(PP_[3],(.12,.08,.02),.016)):
            d=V3(k*d[0],d[1],d[2]); m=o+d*.55+V3(0,.02,0); C(o,m,r,r*.82,'chifre',6); C(m,o+d+V3(0,-.03,0),r*.95,.003,'brilho',6)
    for r_,(u,l,n) in enumerate(((.25,.18,11),(.55,.23,13),(.85,.27,14))):
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.3; d=V3(S(a),-Co(a),0); tufo(o+V3(d.x*(.08+.075*u),d.y*(.085+.08*u),.0),V3(d.x*.5,d.y*.45,-1),l*(1.25 if d.y<-.5 else 1),.052,'claro' if d.y<-.35 or k%3==0 else 'crina',r_*2+k%2,.0)
    tufos_perna(q,'claro',.08,.03,7,.42); redea(s,n0,c,H,W,.05); assento(c,H,W,alt=.02); gema(n0+V3(0,-.24,-.13),(0,-1,.05),.034); [fio([n0+V3(k*.16,-.05,.0),n0+V3(0,-.225,-.12)],.022,'metal',6) for k in(-1,1)]; placa(n1+V3(0,-.1,.075),(0,-.6,1),(0,.9,.6),.04,.06,'metal','metal',LOS,.02,.6); E(n1+V3(0,-.105,.1),(.02,.02,.016),'gema')
    for sg in(-1,1): [E(c(sg*(W*1.13+.045),y,H+.03),(.012,.04,.03),'metal') for y in(-.13,.14)]; flor(c(sg*(W*1.05),.34,H+.09),(sg,0,.3),'metal',.05)
    if FL('borla'): saiote(c,W*1.17,-.2,.24,H-.02,H-.12,'manta','metal',4,f,mo,.02); [borla(c(sg*(W*1.17+.03),y,H-.12)) for sg in(-1,1) for y in(-.2,.24)]
def cervomago(f,mo):
    vd=KEY=='cervo_selvagem'; H,L,W=.65,.44,.185; b,pi=passo(f,mo); c=lambda x,y,z:V3(x,y,z+b-y*pi*.35); tronco(c,H,L,W,1.18,1.08); q=pernas(f,mo,c,H,L,W,'casco',(.13,.08,.056,.058),(.155,.09,.056,.058)); n0=c(0,-L*.74,H+.12); n1=c(0,-L*.74-.2,H+.47+b*.4+pi*.15); cap(n0,n1,.175,.1,'pelo'); s=cabeca_cervo(c,n0,n1); cap(c(0,L*.95,H+W*.5),c(0,L*1.26,H+W*.7+(.06 if mo=='corre' else -.02)),.07,.04,'claro' if not vd else 'crina')
    funde(pinta_base(None,H),capas=capa_(c,H,W,-.2,.2,.05)+cinta(c,.02,W,H,'couro')+[('couro',.016,anel(n1+V3(0,-.2,-.085),(0,.9,.4),.014,.13)),('couro',.016,anel(n1+V3(0,-.03,0),(0,.6,-.8),.014,.17))]); olhos(n1,.082,-.09,.02,.027); vt=.06*S(f*TAU*2) if mo=='corre' else .015*S(f*TAU)
    for k in(-1,1): pena(n1+V3(k*.075,.02,.05),V3(k*1,.35,.35),.23,.055,V3(0,-1,.4),'pelo',0,.05); pena(n1+V3(k*.085,.006,.048),V3(k*1,.35,.33),.16,.03,V3(0,-1,.4),'claro',1,.05)
    for k in(-1,1):   # chifres em lâmina larga, três garras viradas para trás e duas na frente, com veios de luz
        O=n1+V3(k*.05,-.0,.07); A1=O+V3(k*.08,.05,.14); A2=O+V3(k*.17,.12,.26); C(O,A1,.05,.056,'chifre',7); C(A1,A2,.056,.05,'chifre',7)
        for (o,d1,d2,r) in((A2,(.04,.03,.17),(.04,.2,.22),.056),(A1.lerp(A2,.6),(.06,.13,.1),(.03,.24,.1),.052),(A1,(.05,.15,.03),(.02,.2,.02),.044),(A1.lerp(A2,.2),(.06,-.12,.1),(.0,-.05,.2),.04),(O,(.03,-.13,.04),(.0,-.1,.14),.03)):
            m=o+V3(k*d1[0],d1[1],d1[2]); e=m+V3(k*d2[0],d2[1],d2[2]); C(o,m,r,r*.9,'chifre',6); C(m,e,r*.9,.004,'chifre',6); C(o.lerp(m,.3)+V3(k*r*.8,0,0),m.lerp(e,.35)+V3(k*r*.7,0,0),.014,.006,'brilho',5)
    for r_,(u,l,n) in enumerate(((-.05,.15,9),(.18,.19,12),(.42,.22,14),(.68,.24,15),(.95,.24,15))):   # juba de folhas
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.35; d=V3(S(a),-Co(a),0); r=.095+.1*max(u,0); m=('folha','crina')[(k+r_)%2] if not(d.y<-.55 and r_>2 and not vd) else 'claro'; pena(o+V3(d.x*r,d.y*r,.02),V3(d.x*.7,d.y*.6+.2+vt,-.75),l,.062,V3(d.x,d.y,.5),m,20+(r_*2+k)%4,.12)
    [flor(n1.lerp(n0,u)+V3(k*(.13+.09*u),-.02+dy,.03),(k,-.2,.3)) for k in(-1,1) for u,dy in((.25,.0),(.55,-.06),(.6,.08),(.95,.0))]
    for a0,a1 in zip((-1.5,-1.0,-.5,0,.5,1.0),(-1.0,-.5,0,.5,1.0,1.5)): R_=lambda a:n0+V3(S(a)*.24,-Co(a)*.25+.03,-.02-.12*Co(a)); C(R_(a0),R_(a1),.03,.03,'chifre' if not vd else 'couro',7); pena(R_(a0),V3(S(a0),-1,-.6),.12,.036,V3(0,-1,.4),'folha',26,.1)
    g_=n0+V3(0,-.26,-.16); C(g_,g_+V3(0,-.02,0),.082,.08,'metal' if vd else 'chifre',10); E(g_+V3(0,-.03,0),(.06,.035,.06),'brilho'); [E(n0+V3(k*.21,-.1,-.05),(.034,)*3,'brilho') for k in(-1,1)]
    tufos_perna(q,'pata',.12,.04,8,.5); [tufo(c(0,L*1.22,H+W*.68)+V3(S(a)*.03,0,Co(a)*.03),V3(S(a)*.5,1,Co(a)*.5+.2),.18,.05,'brilho' if (k%2 and not vd) else 'crina',30+k%2,.1) for k,a in enumerate(i*TAU/6 for i in range(6))]
    redea(s,n0,c,H,W,.055,'couro'); assento(c,H,W,alt=.02,m='manta' if not vd else 'couro',arco=1.45); rolos(c,.24,H+W+.03,'papel',3,.14)
    for sg in(-1,1): placa(c(sg*(W*1.18),-.0,H+.08),(sg,0,.2),(0,0,1),.14,.12,'manta','metal',PONTA,.03,.78); [C(c(sg*(W*1.18+.03),-.13+.065*k,H-.02),c(sg*(W*1.18+.035),-.13+.065*k,H-.09),.014,.014,'papel',5) for k in range(5)] if not vd else [flor(c(sg*(W*1.12),.34+.03*k,H+.1-.14*k),(sg,0,.3)) for k in(0,1)]; placa(c(sg*W*.85,.3,H+W*.55),(sg*.7,.3,.9),(0,1,.2),.07,.13,'metal','metal',LOS,.025,.6,104) if not vd else [pena(c(sg*(W*1.08),.36,H+.12-.09*k),V3(sg*.6,.5,-.6),.15,.045,V3(sg,0,.5),'crina',28+k%2,.1) for k in range(4)]
def aranha(f,mo):
    H,W=.47,.2; b=.02*S(f*TAU*2) if mo=='corre' else .012*S(f*TAU); c=lambda x,y,z:V3(x,y,z+b); eli(c(0,.3,H+.1),(.29,.31,.25),'abd'); eli(c(0,-.12,H+.02),(.21,.24,.17),'pelo'); n1=c(0,-.36,H+.04); eli(n1,(.2,.17,.17),'claro' if KEY!='aranha_violeta' else 'abd'); [eli(n1+V3(k*.075,-.12,-.14),(.075,.07,.11),'claro') for k in(-1,1)]
    Q=[]
    for i in range(4):
        for s in(-1,1):
            an=(-.85,-.28,.3,.9)[i]; ph=(f+(.5 if (i+(s>0))%2 else 0))%1; dy=Co(ph*TAU)*.12 if mo=='corre' else 0; al=max(0,S(ph*TAU))*.12 if mo=='corre' else 0; R0_=.68; q=c(s*.15,-.12+an*.16,H); p=V3(s*R0_*Co(an*.95),-.1+S(an)*R0_*1.0+dy,.05+al); m=(q+p)/2; j=V3(q.x+(p.x-q.x)*.5,q.y+(p.y-q.y)*.45,H+.2+b+al*.4)
            NS_=3; [cap(q.lerp(j,k/NS_),q.lerp(j,(k+1)/NS_),.066,.068,('crina','pelo','crina')[k]) for k in range(NS_)]; [cap(j.lerp(p,k/5),j.lerp(p,(k+1)/5),.07-.005*k,.065-.005*k,('pelo','crina','pelo','crina','pelo')[k]) for k in range(5)]; Q.append((q,j,p,s))
    funde(None,h=.024); 
    for q,j,p,s in Q:
        [C(p+V3(k*.025,-.02,.0),p+V3(k*.03,-.075,-.045),.034,.012,'garra',6) for k in(-1,1)]
        for u in(.15,.4,.65,.88):
            o=j.lerp(p,u); [tufo(o+V3(S(a)*.05,Co(a)*.05,.02),V3(S(a)*.7,Co(a)*.7,-.8),.09,.032,('pelo','crina','pelo','crina')[int(u*4.2)%4] if u<.8 else 'pelo',k%2+2*int(u*4),0) for k,a in enumerate(i*TAU/5 for i in range(5))]
    [tufo(c(0,.3,H+.1)+V3(S(a)*Co(e)*.26,Co(a)*Co(e)*.28,S(e)*.22),V3(S(a)*Co(e),Co(a)*Co(e)+.3,S(e)-.5),.13,.045,'abd' if (k+int(e*5))%3 else 'pelo',40+k%2,.1) for e in(-.1,.4,.85) for k,a in enumerate(i*TAU/12+e for i in range(12))]
    [tufo(n1+V3(S(a)*.17,.03,Co(a)*.14),V3(S(a)*.8,.5,Co(a)*.8),.1,.04,'claro' if KEY!='aranha_violeta' else 'abd',44+k%2,.1) for k,a in enumerate(i*TAU/12 for i in range(12))]; [tufo(n1+V3(k*.08+x,-.16,-.14),V3(x*3,-.3,-1),.15,.035,'claro',46,.0) for k in(-1,1) for x in(-.035,0,.035)]
    [(E(n1+V3(x,y,z),(r,r,r),'olho'),E(n1+V3(x-r*.3,y-r*.85,z+r*.35),(r*.28,)*3,'dente')) for x,y,z,r in((-.055,-.155,.01,.048),(.055,-.155,.01,.048),(-.13,-.115,.02,.032),(.13,-.115,.02,.032),(-.17,-.05,.05,.026),(.17,-.05,.05,.026),(-.16,-.02,.1,.02),(.16,-.02,.1,.02))]
    [pena(n1+V3(x*.8,-.1+abs(x)*.25,.135-abs(x)*.2),V3(x*2.2,.25,1),.12,.024,V3(x,-1,.6),'lista',48,.1) for x in(-.13,-.08,-.027,.027,.08,.13)]
    z=H+.22; AS[0]=z+.02; E(c(0,-.03,z-.0),(.15,.17,.055),'sela'); E(c(0,-.19,z+.06),(.09,.035,.07),'sela'); E(c(0,.13,z+.08),(.14,.04,.09),'sela'); C(c(-.09,-.2,z+.12),c(.09,-.2,z+.12),.016,.016,'metal',6); E(c(0,.33,H+.38),(.19,.15,.12),'sela'); E(c(0,.31,H+.43),(.2,.13,.09),'sela'); [C(c(-.2,y,H+.36),c(.2,y,H+.36),.014,.014,'metal',5) for y in(.21,.46)]; E(c(0,.18,H+.42),(.04,.015,.03),'metal')
    [(C(c(sg*.16,.3+.075*k-.03*(k==2),H+.36+(.07 if k==2 else 0)),c(sg*.3,.3+.075*k-.03*(k==2),H+.36+(.07 if k==2 else 0)),.042,.042,'papel',8),E(c(sg*.3,.3+.075*k-.03*(k==2),H+.36+(.07 if k==2 else 0)),(.008,.022,.022),'pau')) for sg in(-1,1) for k in range(3)]
    a,e=c(.27,.62,H+.12),c(.27,-.34,H+.36); C(a,e,.02,.02,'pau',6); d=(e-a).normalized(); [C(e+V3(k*.02,0,0),e+d*.08+V3(k*.05,0,.02),.018,.008,'metal',5) for k in(-1,1)]; C(e+d*.04,e+d*.11,.03,.062,'brilho',6); C(e+d*.11,e+d*.22,.062,.006,'brilho',6)
    [fio([c(sg*.1,-.17,z+.02),c(sg*.2,-.13,H+.1),c(sg*.17,-.1,H-.08)],.022,'sela',6) for sg in(-1,1)]
    if FL('borla'): [placa(c(sg*.26,.3,H+.22),(sg,.1,.7),(0,.1,1),.16,.12,'sela','metal',PONTA,.03,.8) for sg in(-1,1)]; [borla(c(sg*.33,y,H+.12),k=1.2) for sg in(-1,1) for y in(.18,.42)]
def vassoura(f,mo):
    b=.045*S(f*TAU) if mo=='corre' else .035*S(f*TAU); t_=-.05 if mo=='corre' else 0; z0=.62; c=lambda x,y,z:V3(x,y,z+b-y*t_); w=lambda k:(.04 if mo=='corre' else .015)*S(f*TAU*(2 if mo=='corre' else 1)+k)
    C(c(0,.35,z0),c(0,-.3,z0+.02),.05,.046,'pau',8); C(c(0,-.3,z0+.02),c(0,-.62,z0-.0),.046,.04,'pau',8); C(c(0,-.62,z0-.0),c(0,-.8,z0+.03),.04,.042,'pau',8); fio([c(0,-.8,z0+.03),c(0,-.88,z0+.1),c(0,-.87,z0+.18),c(0,-.8,z0+.22),c(0,-.75,z0+.18)],.045,'pau',8); [E(c(0,y,z),(.05,.05,.05),'pau') for y,z in((-.88,z0+.1),(-.87,z0+.18),(-.8,z0+.22),(-.8,z0+.03))]; [C(c(0,y,z0+.02),c(0,y+.035,z0+.02),.056,.056,'faixa',8) for y in(-.36,-.41,-.46,-.8)]
    for r_,(n,l,r,m) in enumerate(((16,.62,.1,('pelo','crina')),(14,.54,.075,('claro','pelo')),(10,.6,.04,('claro','crina')))): [tufo(c(S(a)*r*.7,.36+.03*r_,z0+Co(a)*r*.7),V3(S(a)*.24+w(k),1,Co(a)*.24+.02+w(k+2)),l*(1-.15*(k%3)*.5),.062,m[k%2],r_*2+k%2,.03) for k,a in enumerate(i*TAU/n+r_ for i in range(n))]
    C(c(0,.25,z0),c(0,.42,z0),.1,.13,'manta',10); [C(c(0,y,z0),c(0,y+.025,z0),r,r,'metal',10) for y,r in((.24,.108),(.41,.138))]; [C(c(S(a)*.12,.41,z0+Co(a)*.12),c(S(a)*.19,.5,z0+Co(a)*.19),.032,.003,'metal',5) for a in(-1.2,-.6,0,.6,1.2)]
    z=z0+.09; AS[0]=z+.02; E(c(0,-.02,z-.0),(.12,.2,.055),'sela'); E(c(0,.17,z+.05),(.12,.05,.1),'sela'); E(c(0,-.2,z+.03),(.09,.05,.07),'sela'); C(c(-.09,-.23,z+.1),c(.09,-.23,z+.1),.02,.02,'metal',6); C(c(-.12,.2,z+.14),c(.12,.2,z+.14),.022,.022,'metal',6)
    for sg in(-1,1): fio([c(sg*.1,-.24,z+.04),c(sg*.125,-.1,z-.07),c(sg*.13,.05,z-.07),c(sg*.12,.2,z+.08)],.022,'metal',6); E(c(sg*.13,.14,z-.09),(.03,.05,.05),'metal'); E(c(sg*.155,.14,z-.09),(.014,.03,.03),'brilho'); poli([c(sg*.13,.09,z-.12),c(sg*.13,.19,z-.12),c(sg*(.14+w(1)),.19+w(2),z-.27),c(sg*(.14+w(1)),.14+w(2),z-.36),c(sg*(.14+w(1)),.09+w(2),z-.27)],[(0,1,2,3,4)],'sela' if not FL('asas') else 'manta',80); fio([c(sg*.12,-.04,z-.06),c(sg*.13,-.04,z-.2)],.014,'couro',5); fio([c(sg*.13,-.04,z-.2),c(sg*.13,-.08,z-.26),c(sg*.13,.0,z-.26),c(sg*.13,-.04,z-.2)],.011,'aco',5)
    o=c(0,-.74,z0-.05); sw=V3(w(0)*.7,.05 if mo=='corre' else 0,0); fio([o,o+sw*.5-V3(0,0,.05)],.01,'metal',5); L0=o+sw-V3(0,0,.06); C(L0,L0-V3(0,0,.045),.02,.066,'aco',6); C(L0-V3(0,0,.05),L0-V3(0,0,.17),.05,.04,'brilho',6); [C(L0+V3(S(a)*.052,Co(a)*.052,-.045),L0+V3(S(a)*.04,Co(a)*.04,-.18),.009,.009,'aco',4) for a in(i*TAU/6 for i in range(6))]; C(L0-V3(0,0,.17),L0-V3(0,0,.2),.056,.04,'aco',6)
    if FL('asas'): [pena(c(sg*.1,.2,z+.0+.03*k),V3(sg*(.55-.06*k),.75,.35+.22*k),.34-.02*k,.05,V3(sg*.3,-.8,.6),'metal',84+k%2,.12) for sg in(-1,1) for k in range(5)]
    if KEY=='vassoura_noite': [E(c(sg*.135,.33,z0+.03),(.012,.036,.036),'metal') for sg in(-1,1)]
# ---------- fogo e luz em volta (só nas lendárias e nos chifres de cristal)
def aura(cel,cor,fr,fonte=None):
    a=cel[...,3]>0; h,w=a.shape; o=cel.copy(); src=a if fonte is None else fonte; rng=np.random.default_rng(7); base=rng.random((h,w)); al=np.zeros((h,w))
    for y,x in zip(*np.where(src)):
        k=(np.sin(x*.9+fr*1.6)+np.sin(x*.37-fr*1.1))*.5; alt=3+int(3*max(0,k)*base[(y//3)%h,(x//2)%w]*1.6)
        for dy in range(-alt,3):
            for dx in(-2,-1,0,1,2):
                if abs(dx)+max(0,dy)>2+(dy<0)*0 or (dy<-2 and dx): continue
                Y,X=y+dy,x+dx
                if 0<=Y<h and 0<=X<w and not a[Y,X]: al[Y,X]=max(al[Y,X],.92 if abs(dx)<=1 and abs(dy)<=1 else .6 if dy>-3 else .42)
    m=al>0; R_=rampa(cor); o[m,:3]=np.where((al[m]>.8)[:,None],R_[3],R_[2]); o[m,3]=(al[m]*255).astype(np.uint8); return o
def luz(cel,cor):   # três anéis de luz em volta do que acende
    R_=rampa(cor); f=np.zeros(cel.shape[:2],bool)
    for t in R_[1:]: f|=(np.abs(cel[...,:3].astype(int)-t.astype(int)).sum(-1)<4)&(cel[...,3]>0)
    h,w=f.shape; al=np.zeros((h,w))
    for y,x in zip(*np.where(f)):
        for dy in range(-4,5):
            for dx in range(-4,5):
                q=dx*dx+dy*dy
                if q<=17 and 0<=y+dy<h and 0<=x+dx<w: al[y+dy,x+dx]=max(al[y+dy,x+dx],110 if q<=5 else 64 if q<=10 else 32)
    o=cel.copy(); m=(al>0)&(cel[...,3]==0); o[m,:3]=cor; o[m,3]=al[m]; return o
exec(_s[_s.index("def frente("):_s.index("FN=globals()")])
FN=globals()[ESP]; FR=[((i+.25)/8,'corre') for i in range(8)]+[(0,'para'),(.25,'para'),(.75,'para')]; FU=[FR[1],FR[5],FR[8]] if T else FR; DS=(1,2,0,4) if T else range(8); cels={}; fren={}
for ix_,q in enumerate(FU):
    [bpy.data.objects.remove(o) for o in VIV]; VIV.clear(); PR.clear(); FN(*q); solta()
    for d in DS:
        R.rotation_euler=(0,0,math.radians(45*d)); bpy.context.view_layer.update(); z=leve(sc,PX,CORES,BR,ss=SS,idm=idm,tmp=f'/tmp/f_{KEY}.png')
        if 'fogo' in CR: z=aura(z,CR['fogo'],ix_)
        elif 'brilho' in CR and ESP!='raposa': z=luz(z,CR['brilho'])
        cels[d,q]=z
    if not T:
        esc,nov=frente(-.24)
        for d in(0,1,7): R.rotation_euler=(0,0,math.radians(45*d)); bpy.context.view_layer.update(); sc.cycles.samples=1; m=blocos(np.array(foto(sc,f'/tmp/f_{KEY}.png'))[...,3:].astype(float),PX,SS)[...,0].mean(-1)>127; k_=np.pad(m,1); m=m|k_[:-2,1:-1]|k_[2:,1:-1]|k_[1:-1,:-2]|k_[1:-1,2:]; z=cels[d,q].copy(); z[~m]=0; fren[d,q]=z
        [bpy.data.objects.remove(o) for o in nov]
PE=round(PX/2+Z0*PP*Co(math.radians(40))); SELA=round((AS[0]-.02)*K0*PP*Co(math.radians(40))-23)
W_=Image.new('RGBA',(PX*len(FU),PX*len(DS))); [W_.paste(Image.fromarray(cels[d,q]),(i*PX,j*PX)) for i,q in enumerate(FU) for j,d in enumerate(DS)]
bd=[z.any() for z in (np.concatenate([np.concatenate([c_[0,:,3],c_[-1,:,3],c_[:,0,3],c_[:,-1,3]]) for c_ in cels.values()]),)][0]
if T: V=Image.new('RGBA',W_.size,(96,130,72,255)); V.alpha_composite(W_); V.save(f'/tmp/mt_{KEY}.png')
else:
    W_.quantize(255,method=2,dither=0).convert('RGBA') if 0 else 0; W_.save(f'mts/mt_{KEY}.png',optimize=False); Y=Image.new('RGBA',(PX*len(FU),PX*3)); [Y.paste(Image.fromarray(fren[d,q]),(i*PX,j*PX)) for i,q in enumerate(FU) for j,d in enumerate((0,1,7))]; Y.save(f'mts/mt_{KEY}_f.png'); json.dump(dict(cel=[PX,len(FR),PE],sela=SELA,esp=ESP),open(f'mts/{KEY}.json','w'))
print('OK',KEY,'sela',SELA,'pe',PE,'corta na borda' if bd else '',flush=True)
