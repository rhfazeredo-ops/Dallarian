"""CERVO-ESPIRITO da Lunara. python3 cervo_lun.py [malha|poses|<skin>]. Corpo, cascos e passada partem do cervo6 (mont6, so leitura), sem sela: luz da mata, crina de folhas, galhada que acende.
Medidas em 'unidades do cervo'; KE leva para metros (cernelha 1,1 m) e LG alarga o corpo. Poses: f_cervo. Malhas: lcv0 lcve lcvl."""
import os,sys
os.environ['CER']='cervo_selvagem'
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,'/home/claude/mont6']
import cervo6 as C6
from cervo6 import *
import fera
KE=1.245; LG=1.22; LGC=1.12; FR,TR,XF,XT=C6.FR,C6.TR,C6.XF,C6.XT; VOL=C6.VOL; G.pose=None
# ---------------------------------------------------------------- tres tons cortados na malha
def camadas(p):
    ax=lambda P:np.abs(P[:,0]); pc=VOL[1]; cb=K.abx; Y=lambda P:P[:,1]; H=lambda P:P[:,2]-Zm*sm((P[:,2]-.30)/.25)
    def ventre(P): zb=np.interp(Y(P),[-.43,-.36,-.16,.10,.22,.33,.45],[.64,.60,.575,.625,.655,.66,.66])+.030*serra(Y(P)*9); v=zb-H(P); v=np.where(Y(P)>.12,np.minimum(v,.052-ax(P)),v); v=np.where(Y(P)<-.20,np.minimum(v,.070-ax(P)),v); return np.where(H(P)<.47,-1,v)
    def garganta(P):
        I,h=pc.acha(P); t=pc.T[I]+h/4; L=pc.S[I]; v=((P[:,1:]-L[:,:2])*pc.N[I]).sum(1); r=np.where(t<.4,-1,np.where(Y(P)<-.28,-v/L[:,3]*.08-.022,-1)); A_,B_,X=cb(P); return np.where((A_>.02)|((A_>-.13)&(B_>-.045)),-1,r)
    def rosto(P): A_,B_,X=cb(P); return np.where((A_<-.06)|(P[:,2]<ZC-.34),-1,-.030-B_-.10*A_)
    def anca(P): return np.where((Y(P)>.345)&(H(P)>.52),.078-np.sqrt((ax(P)*.92)**2+(np.maximum(0,.700-H(P))*.42)**2+(np.maximum(0,H(P)-.700)*1.05)**2)+.45*np.minimum(0,Y(P)-.415),-1)
    def dorso(P): q=np.interp(Y(P),[-.60,-.45,-.30,-.05,.15,.30,.42],[.03,.060,.090,.075,.070,.080,.05])+.030*serra(Y(P)*8,.5); return np.where((H(P)>.66)&(cb(P)[0]<-.06),q-ax(P),-1)
    def testa(P):
        A_,B_,X=cb(P); m=np.where((B_>.0)&(A_>-.12),np.interp(A_,[-.10,.0,.05,.10,.17,.24],[.052,.044,.028,.018,.018,.012])-X,-1); return np.maximum(m,np.where(A_>-.1,.030-np.sqrt(((X-.060)/1.)**2+((A_-.040)/1.9)**2+(B_-.006)**2),-1))
    def bota(P): J_=np.where(Y(P)<0,.250,.290)+.040*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*np.where(Y(P)<0,XF,XT),P[:,1]-np.where(Y(P)<0,-.25,.37))/TAU*4); return J_-P[:,2]
    R=[]; c_=lambda y,z,s:lado(p,y,float(z_(z)),s)
    for s in(-1,1):
        a=np.linspace(0,TAU*1.25,22); r=.014+.058*(a/a[-1]); R.append((np.array([c_(.270+S(q+.6)*k,.715+Co(q+.6)*k,s) for q,k in zip(a,r)]),.0105*np.interp(np.linspace(0,1,22),(0,.15,.7,1),(.6,1.,1.,.3))))
        for Q,w in((((.215,.680),(.190,.640),(.210,.590),(.255,.580)),.0095),(((.345,.650),(.350,.600),(.315,.550)),.0095),(((-.175,.80),(-.215,.72),(-.265,.68),(-.300,.62)),.0105),(((-.150,.72),(-.200,.66),(-.225,.60)),.0085)): q=curva(np.array(Q,float),4)[0]; R.append((np.array([c_(y,z,s) for y,z in q]),w*np.interp(np.linspace(0,1,len(q)),(0,.3,.7,1),(.4,1,1,.15))))
    return [('pelo2',lambda P:np.maximum(dorso(P),testa(P)),None),('claro',lambda P:np.max([ventre(P),anca(P),garganta(P),rosto(P),bota(P)],0),None),('runa',lambda P:risca(P,R),None)]
# ---------------------------------------------------------------- folhas
LAM=(.30,.96,1.10,.66,.04)
def folhas(p,R,n=5):
    """folhas grandes deitadas na pele, sem fundo nem tampa; 'osso' mole leva a ponta; pt = cor da ponta"""
    n0=len(p.W); f0=len(p.F); so=[r.pop('osso',None) for r in R]; cl=[c for r in R for c in [r['cl']]*(3*(n-2))+[r.pop('pt',None) or r['cl']]*3]; [r.setdefault('pf',LAM) for r in R]; pelos(p,R,n); F,C,T=p.F[f0:],p.C[f0:],p.T[f0:]; k=4*(n-1)+2; m=[j for j in range(len(F)) if j%k<4*(n-1) and j%4!=3]; p.F[f0:]=[F[j] for j in m]; p.C[f0:]=cl; p.T[f0:]=[T[j]*(1.05 if j%4==2 else .93 if j%4==0 else 1.) for j in m]
    for i,o in enumerate(so):
        if o: W=p.W[n0+i]; f=np.repeat(np.linspace(0,1,n),4)**1.1*.9; W2={k:v*(1-f) for k,v in W.items()}; W2[o]=W2.get(o,0)+f; p.W[n0+i]=W2
def crina(p):
    g=np.random.default_rng(5); R=[]; N=VOL[1]; CR=('folha','folha2','folha3')
    for c,(t,am,m,l,w,so,o) in enumerate(((.0,116,7,.250,.086,.055,'jubA'),(.75,140,9,.245,.084,.072,'jubA'),(1.50,152,9,.225,.076,.074,'jubB'),(2.25,156,8,.190,.066,.066,'jubC'),(3.00,150,7,.145,.050,.050,'jubC'))):
        for i in range(m):
            a=-am+2*am*(i+.0)/(m-1)+(g.random()-.5)*8; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t+(g.random()-.5)*.12,aa,s); b=sm((aa-80)/50); d=-D*(1-.50*b)+A(0,.06,-1)*(.34*sm(aa/60)+.95*b); v=(1.,.84,1.12)[(i*2+c)%3]
            cl=('folha3','folha')[(i+c)%2] if aa<38 else ('folha','folha2')[(i+c)%2] if aa<105 else ('folha2','claro')[(i+c)%2]
            R.append(dict(o=q,d=d,l=l*v*(1-.16*b),w=w*(1.04-.12*(v<.9)),cl=cl,sobe=so*(1+.5*b),cola=1-.55*b,e=.026,osso=o,pt='luz' if c<2 and i%2==c%2 else None))
    for i in range(5): u=(i-2)/2; q=p.c.raio((0,-.27,z_(.70)),(u*.75,-1,0),0,mx=.32)[0]; R.append(dict(o=q,d=(u*.35,-.04,-1),l=.175*(1-.2*abs(u)),w=.050,cl=CR[i%3],sobe=.036,cola=.35,osso='bib',e=.018,pt='luz' if i%2==0 else None))
    for s in(-1,1):
        for i,(a,b,l,dw) in enumerate(((-.060,.020,.085,-.10),(-.055,-.020,.100,-.45),(-.035,-.055,.100,-.95))): q,n=noface(p,(0,-.03,-.02),(s*.10,a,b)); R.append(dict(o=q,d=-FW+UP*dw+A(s*.45,0,0),l=l*K.HK,w=.036,cl=CR[i],sobe=.022,cola=.5,W=dict(K1),e=.012))
        for i,(y,z,l) in enumerate(((-.235,.735,.135),(-.250,.665,.125),(-.205,.600,.110))): R.append(dict(o=lado(p,y,float(z_(z)),s),d=(s*.1,.50,-.85),l=l,w=.046,cl=CR[(i+1)%3],sobe=.026,cola=.7,e=.014,pt='luz' if i==1 else None))
        for i,(y,z,l) in enumerate(((.375,.745,.125),(.385,.680,.125),(.370,.610,.115))): R.append(dict(o=gruda(p,A(s*.075,y,z_(z))),d=(s*.16,.45,-.85),l=l,w=.044,cl=CR[i],sobe=.026,cola=.7,e=.014,pt='luz' if i==1 else None))
        for y,z,X,l in((-.185,.47,XF,.085),(.395,.375,XT,.085)): R.append(dict(o=gruda(p,A(s*X,y,float(z_(z)))),d=(s*.1,.6,-1),l=l,w=.030,cl='folha2',sobe=.022,cola=.5,e=.012))
    for i,(y,l,w) in enumerate(((-.10,.150,.056),(.0,.140,.050),(.10,.130,.046),(.20,.130,.046),(.30,.130,.046))):      # espinha de folhas no dorso
        for s in(-1,1): R.append(dict(o=p.c.raio((0,y,z_(.70)),(s*.30,0,1),0)[0],d=(s*.34,1,-.05),l=l,w=w*.8,cl=CR[(i+(s>0))%3],sobe=.026,e=.014,pt='luz' if (i+(s>0))%3==0 else None))
    folhas(p,R)
def rabo_(p):
    """leque de folhas: 3 ossos"""
    W=lambda V:pcau((V-C0)@DC/LC); CR=('folha2','folha','folha3')
    V,F=tubo([C0-DC*.03,C0+DC*LC*.4,C0+DC*LC*.8],[.036,.032,.012],6); V=np.array(V); p.poe(V,F,'pelo2',W(V))
    for c,(t0,l,m,w,ab) in enumerate(((-.05,.135,6,.036,.55),(.22,.150,6,.040,.45),(.52,.160,5,.042,.30))):
        for i in range(m):
            a=TAU*(i+.5*(c%2))/m; d=A(S(a),0,0)+UC*Co(a); o=C0+DC*LC*t0+d*.016; n0=p.n; folha(p,o,DC+d*ab,d,l,w,'luz' if (i+c)%3==0 else CR[(i+c)%3],{'cau1':1.},arco=.18); V=p.V[-1]; p.W[-1]={k:np.asarray(v) for k,v in W(V).items()}
C0=A(0,.412,z_(.795)); LC=.20; DC=un(A(0,.72,-.70)); UC=un(A(0,.70,.72)); NC=3
def pcau(t):
    x=np.clip(np.asarray(t,float)*NC-.4,-.5,NC-1); W={f'cau{i+1}':np.clip(1-np.abs(x-i),0,1) for i in range(NC)}; W['cau1']=np.where(x<0,1+x*.8,W['cau1']); W['garupa']=np.where(x<0,-x*.8,0); return W
# ---------------------------------------------------------------- cabeca e galhada
def olhos(p):
    for s in(-1,1):
        o,_=noface(p,(0,.020,.0),(s*.062,.042,.012)); n=un(A(s*.80,0,0)+FW*.50+UP*.20); u=un(FW-n*(FW@n)); w=np.cross(n,u); w*=np.sign(w@UP); u=un(u*.95-w*.32); w=np.cross(n,u); w*=np.sign(w@UP); k=K.HK*1.75; pt=((-.024,.003),(-.012,.011),(.006,.011),(.026,-.004),(.008,-.008),(-.012,-.007)); M_=lambda q,h:[o+(u*a+w*b)*q*k+n*h for a,b in pt]
        V,F=grade([M_(1.45,-.012),M_(1.35,.006),M_(.98,.010)],1); F.append(tuple(range(12,18))); p.poe(V,vira(V,F,o-n*.03),['risco']*12+['olho'],K1)
        V=[o+(u*a+w*b)*k+n*h for a,b,h in((-.034,.006,.002),(-.014,.0155,.014),(.008,.0150,.015),(.034,-.002,.003),(-.036,.020,-.006),(-.013,.030,.004),(.010,.028,.005),(.038,.010,-.006))]; p.poe(V,vira(V,[(i,i+1,i+5,i+4) for i in range(3)],o-n*.05-w*.03),'pelo2',K1)
        An=[(-.10,.026,.024,'pelo','pelo'),(.12,.038,.028,'pelo','pelo2'),(.45,.050,.024,'pelo','pelo2'),(.78,.030,.012,'folha','folha'),(1.,.004,.003,'luz','luz')]
        orelha(p,s,h3(s*.054,-.052,.046),A(s*.90,0,0)+UP*.36-FW*.36,FW*.80+A(s*.30,0,0)-UP*.12,.215*K.HK,An,(.0,),ct='claro',encurva=lambda h,s=s:A(0,0,-.030*h*h),larg=1.1)
    V=[h3(x,a,b) for x,a,b in((-.022,.222,.004),(.022,.222,.004),(-.030,.246,-.018),(.030,.246,-.018),(-.016,.256,-.044),(.016,.256,-.044),(0,.262,-.014))]; p.poe(V,vira(V,[(0,1,6),(1,3,6),(3,5,6),(5,4,6),(4,2,6),(2,0,6)],h3(0,.18,-.02)),'risco',K1)
    # estrela de luz na testa
    q,n=noface(p,(0,-.01,0),(0,.040,.10)); u=A(1,0,0); w=un(np.cross(n,u)); w*=np.sign(w@UP); P=[q+(u*S(a)+w*Co(a)*1.5)*r+n*.006 for a,r in((TAU*i/8,(.030,.011)[i%2]) for i in range(8))]+[q+n*.018]; p.poe(P,vira(P,[(i,(i+1)%8,8) for i in range(8)],q-n*.05),'luz',K1)
def galhada(p):
    """duas hastes em lira, seis estogos cada, casca na base que vira luz; ramalhete de folhas acesas em cada ponta"""
    for s in(-1,1):
        B0=h3(s*.036,-.036,.050); q=lambda x,y,z:B0+A(s*x*1.10,y,z*.98); O='gal'+('E' if s>0 else 'D')
        L=curva(np.array([q(0,0,0),q(.050,.035,.075),q(.150,.075,.155),q(.250,.065,.260),q(.305,.005,.370),q(.300,-.075,.470)]),2)[0]; t=np.linspace(0,1,len(L)); r=np.interp(t,(0,.08,.4,.8,1),(.046,.036,.031,.021,.008)); m=len(L)-1
        V,F=tubo([B0-A(s*.004,.0,.022),B0+A(s*.004,.002,.008),B0+A(s*.014,.010,.028)],[.040,.054,.036],6); p.poe(V,F,'casca',K1)
        galho(p,L,r,r*.9,['casca' if i<m*.30 else 'galho' if i<m*.66 else 'luz2' for i in range(m)],K1); P=lambda u:np.array([np.interp(u,t,L[:,i]) for i in range(3)]); PT=[(L[-1],L[-1]-L[-2],1.1)]
        for u,c1,c2,r0 in((.05,(.034,-.110,-.005),(.062,-.200,.115),.026),(.24,(.050,-.080,.020),(.080,-.150,.125),.025),(.42,(.090,.060,.020),(.150,.085,.130),.025),(.60,(.085,-.045,.030),(.140,-.085,.150),.024),(.72,(-.040,.060,.060),(-.050,.085,.185),.022),(.86,(.060,.030,.060),(.100,.030,.165),.020)):
            o=P(u); Q=bez(o,o+A(s*c1[0],c1[1],c1[2]),o+A(s*c2[0],c2[1],c2[2]),5); W=np.array([1.05,.90,.72,.46,.16])*r0; galho(p,Q,W,W*.9,(['casca','galho'] if u<.3 else ['galho']*2)+['luz2']*2,K1); PT.append((Q[-1],Q[-1]-Q[-2],.62 if u<.1 else .85 if u<.3 else 1.))
        for i,(o,d,k) in enumerate(PT):      # ramalhete: uma folha no eixo e duas abertas
            d=un(d); x=un(np.cross(d,(0,1,0)) if abs(d[1])<.8 else A(1,0,0)); y=np.cross(d,x)
            for j,(a,b,l,cl) in enumerate(((0,0,.150,'luz'),(1,.3,.120,'folha2' if i%2 else 'luz2'),(-1,.3,.120,'luz2' if i%2 else 'folha2'))): e=x*a*.85+y*b*(1 if i%2 else -1); folha(p,o-d*(.020 if a==0 else .050),d+e*1.15,A(s*.3,-.5,.8)+x*a*.2,l*k,.034*k,cl,K1,arco=.12)
        for u,a in((.14,1),(.33,-1),(.52,1),(.66,1)): folha(p,P(u)+A(s*.012,a*.020,0),A(s*.55,a*.9,.20),A(s*.2,0,1),.100,.036,'folha' if a>0 else 'folha3',K1)
# ---------------------------------------------------------------- esqueleto
OSSOS=['peito','lombo','garupa','pesc1','pesc2','cabeca','orelhaE','orelhaD']+[a+l for l in 'ED' for a in('escap','umero','antebr','canela','quart','cascof','coxa','gaskin','metat','quartt','cascot')]+['cau1','cau2','cau3','jubA','jubB','jubC','bib']
PAI=dict(peito=None,lombo='peito',garupa='lombo',pesc1='peito',pesc2='pesc1',cabeca='pesc2',orelhaE='cabeca',orelhaD='cabeca',cau1='garupa',cau2='cau1',cau3='cau2',jubA='peito',jubB='pesc1',jubC='pesc2',bib='peito')
for l in 'ED':
    for a,b in(('escap','peito'),('umero','escap'),('antebr','umero'),('canela','antebr'),('quart','canela'),('cascof','quart'),('coxa','garupa'),('gaskin','coxa'),('metat','gaskin'),('quartt','metat'),('cascot','quartt')): PAI[a+l]=b+(l if b not in('peito','garupa') else '')
J3=dict(peito=(0,YS,SELA),lombo=(0,*G.LOM[0]),garupa=(0,*G.LOM[1]),pesc1=(0,PESC[0][0]-.02,PESC[0][1]+.02),pesc2=(0,PESC[2][0],PESC[2][1]),cabeca=(0,PESC[4][0],PESC[4][1]),jubA=(0,-.26,z_(.86)),jubB=(0,-.38,z_(.95)),jubC=(0,-.46,z_(1.06)),bib=(0,-.38,z_(.72)))
for s,l in((1,'E'),(-1,'D')):
    J3['orelha'+l]=(s*.054*K.HK*LGC/LG,*h3(0,-.052,.046)[1:])
    for b,j in(('escap','esc'),('umero','omb'),('antebr','cot'),('canela','joe'),('quart','bol'),('cascof','cor')): J3[b+l]=(s*XF,*FR[j])
    for b,j in(('coxa','qua'),('gaskin','sol'),('metat','jar'),('quartt','bol'),('cascot','cor')): J3[b+l]=(s*XT,*TR[j])
for i in range(NC): J3[f'cau{i+1}']=tuple(C0+DC*LC*i/NC)
J3={k:(v[0]*LG,v[1],v[2]) for k,v in J3.items()}
# ---------------------------------------------------------------- cores
C_=dict(lcv0=dict(pelo=(132,222,122),claro=(226,255,196),pelo2=(72,184,104),folha=(60,164,62),folha2=(132,214,58),folha3=(28,122,72),runa=(250,255,214),luz=(244,255,150),luz2=(206,250,112),galho=(146,190,84),casca=(92,104,62),casco=(30,52,46),risco=(24,66,50),olho=(255,255,255),orelha=(188,240,160)),
 lcve=dict(pelo=(60,88,200),claro=(148,182,252),pelo2=(36,52,146),folha=(44,64,168),folha2=(236,178,62),folha3=(24,34,104),runa=(255,222,110),luz=(255,234,140),luz2=(255,206,86),galho=(226,164,60),casca=(146,100,46),casco=(18,22,60),risco=(14,18,54),olho=(255,255,255),orelha=(110,140,232)),
 lcvl=dict(pelo=(192,162,244),claro=(244,236,255),pelo2=(146,112,218),folha=(208,216,238),folha2=(168,138,232),folha3=(116,86,190),runa=(255,255,255),luz=(255,250,255),luz2=(226,234,255),galho=(198,204,228),casca=(138,138,172),casco=(66,54,112),risco=(70,50,120),olho=(255,255,255),orelha=(232,214,255)))
BR=dict(pelo=.34,claro=.46,pelo2=.28,folha=.20,folha2=.34,folha3=.14,luz=1.,luz2=.66,runa=1.,galho=.28,olho=1.,orelha=.4)
for c in C_.values(): c['pata']=c['claro']; c['crina']=c['folha2']
def faz(sk):
    p,nf=corpo(PecasQ,VOL,2300,C6.ondedetalhe,AQ+'/cachef/cervo'); olhos(p); cascos(p); crina(p); galhada(p); rabo_(p); p.fecha(); p.recorta(nf,camadas(p),.060); p.sombra(n=24,r=.16,piso=.74)
    M=np.zeros((len(p.V),len(OSSOS))); [M.__setitem__((slice(None),OSSOS.index(k)),p.M[:,j]) for j,k in enumerate(p.ossos)]; cab=M[:,[OSSOS.index(k) for k in('cabeca','orelhaE','orelhaD')]].sum(1); p.V=p.V*A(1,1,1); p.V[:,0]*=LG+(LGC-LG)*cab; p.V*=KE; p.M=M; p.ossos=OSSOS; c=C_[sk]; c['brilho']=c['luz']; return fera.malha(sk,p,c,{**BR,'pata':.4,'crina':.3},{})
# ================================================================= MOVIMENTO
pronto(); d_=C6.d_
def posa(q):
    g=lambda k:q.get(k,0.); B={}; E=lambda b,M:em(J3[b],M); LF,LT=G.LF,G.LT
    B['peito']=tr((0,g('by'),g('bz')))@E('peito',rx(-g('pit'))@ry(g('rol'))); B['lombo']=B['peito']@E('lombo',rx(g('gar')*.45)@ry(-g('rol')*.5)); B['garupa']=B['lombo']@E('garupa',rx(g('gar')*.55)@ry(g('anc')-g('rol')*.5))
    B['pesc1']=B['peito']@E('pesc1',rx(g('n1'))@rz(g('vira')*.35)@ry(-g('rol')*.6)); B['pesc2']=B['pesc1']@E('pesc2',rx(g('n2'))@rz(g('vira')*.3)); B['cabeca']=B['pesc2']@E('cabeca',rx(g('cb'))@rz(g('vira')*.35)@ry(g('incl')))
    for s,l in((1,'E'),(-1,'D')):
        a,b=q.get('or'+l,(0,0)); B['orelha'+l]=B['cabeca']@E('orelha'+l,ry(s*a)@rz(s*b)); ox=(B['peito']@A(s*XF*LG,-.25,.6,1))[0]-s*XF*LG
        tri,cen,dob,es=q['F'+l]; C,cor,bol=pe_c(tri,cen,FR,PONTA_F); S_=B['peito']@em((0,*FR['esc']),rx(-es*.9)); om=yz(S_,FR['omb']); dob=max(1.5,float(dob)); l2=math.sqrt(LF[1]**2+LF[2]**2+2*LF[1]*LF[2]*Co(rad(dob))); co,_=dois(om,bol,LF[0],l2,1); v=bol-co; v=v/np.linalg.norm(v)*l2; h=math.atan2(LF[2]*S(rad(dob)),LF[1]+LF[2]*Co(rad(dob))); u=v/l2; n=A(-u[1],u[0]); n=n if n[0]<0 else -n; jo=co+(u*Co(h)+n*S(h))*LF[1]
        B['escap'+l]=S_; B['umero'+l]=liga(FR['omb'],FR['cot'],om,co); B['antebr'+l]=liga(FR['cot'],FR['joe'],co,jo); B['canela'+l]=liga(FR['joe'],FR['bol'],jo,bol); B['quart'+l]=liga(FR['bol'],FR['cor'],bol,cor); B['cascof'+l]=C
        for k in('umero','antebr','canela','quart','cascof'): B[k+l]=tr((ox*(1 if k=='umero' else .4),0,0))@B[k+l]
        tri,cen,kx=q['T'+l]; C,cor,bol=pe_c(tri,cen,TR,PONTA_T); qd=yz(B['garupa'],TR['qua']); P,_=tres(qd,bol,LT,G.AT,1.05,mx=170); R=em((s*XT*LG,qd[0],qd[1]),ry(-s*math.degrees(math.atan(kx/.70))))
        for k,M in(('coxa',liga(TR['qua'],TR['sol'],P[0],P[1])),('gaskin',liga(TR['sol'],TR['jar'],P[1],P[2])),('metat',liga(TR['jar'],TR['bol'],P[2],bol)),('quartt',liga(TR['bol'],TR['cor'],bol,cor)),('cascot',C)): B[k+l]=R@M
    for b in('jubA','jubB','jubC','bib'): x,z=q.get('juba',{}).get(b,(0,0)); B[b]=B[PAI[b]]@E(b,rx(x)@rz(z))
    M=B['garupa']
    for i in range(NC): a,b=q['cau'](i/2); M=M@E(f'cau{i+1}',rx(a/3)@rz(b/3)); B[f'cau{i+1}']=M
    O={}
    for k in OSSOS: M=B[k].copy(); M[:3,3]*=KE; O[k]=M
    return O
chao=lambda y,z=0.,a=0.,q=0.:('chao',y,z,a,q)
def qparado(f):
    w=TAU*f; o=max(0,S(2*w))**3; return dict(bz=.008*S(w)-.002,anc=1.2*S(w),pit=.5*S(w),n1=1.6*S(w)-2,n2=1.2*S(w-.5),cb=-2.4*S(w-.6)-5,vira=9*S(w),incl=3*S(w-.4),orE=(12*o,24*o),orD=(10*max(0,S(2*w+2.2))**3,20*max(0,S(2*w+2.2))**3),juba=dict(jubA=(3*S(w-.5),2*S(w)),jubB=(4*S(w-.9),3*S(w-.4)),jubC=(4*S(w-1.3),3*S(w-.8)),bib=(-4*S(w-.6),4*S(w-.5))),cau=lambda t:(8+10*S(w-1.2*t)*(.3+t),14*S(2*w-1.4*t)*(.4+t)),
     FE=(chao(-.018,q=QF),PONTA_F[0],2,0),FD=(chao(.024,q=QF),PONTA_F[0],2,0),TE=(chao(.026,q=QT),PONTA_T[0],0),TD=(chao(-.044,q=QT),PONTA_T[0],0))
def voo(f):
    """altura do salto: voo longo esticado (centro .05) e voo curto recolhido (.56)"""
    g=lambda c,l:max(0,Co(math.pi*(((f-c+.5)%1)-.5)/l))**1.6; return .105*g(.05,.30)+.050*g(.56,.24)
def qcorre(f):
    t=C6.tronco(f,1); w=TAU*f; v=voo(f); b=v-.020; n1,n2,cb=t['pesc']; q=dict(bz=b,pit=t['pit']*1.25,gar=t['gar']*1.1,n1=n1*.85+b*40-4,n2=n2,cb=cb-8,rol=1.*S(w),orE=(8+4*S(2*w+.3),-30-5*S(2*w)),orD=(8+4*S(2*w),-30-5*S(2*w+.8)))
    sobe=lambda tri,ap:tri if ap else (tri[0],tri[1],tri[2]+v*.75,tri[3],tri[4])
    for l in 'ED':
        t0,D=C6.APOIO['F'+l]; p=(f-t0)%1; ld=1-D; dob,es=per([(0,2,15),(D*.5,2,1),(D,7,-14),(D+.14*ld,60,-13),(D+.32*ld,106,-4),(D+.52*ld,104,9),(D+.70*ld,48,19),(D+.86*ld,9,19)],p); q['F'+l]=(sobe(trilha_(p,D,0),p<D),C6.CENF,dob,es)
        t0,D=C6.APOIO['T'+l]; p=(f-t0)%1; ld=1-D; q['T'+l]=(sobe(trilha_(p,D,1),p<D),C6.CENT,float(per([(0,.030),(D,.030),(D+.3*ld,.008),(D+.62*ld,.040),(D+.82*ld,.056)],p)[0]))
    q['juba']=dict(jubA=(-6+7*S(2*w-.8),3*S(w)),jubB=(-9+9*S(2*w-1.4),4*S(w-.5)),jubC=(-10+10*S(2*w-2.),5*S(w-1.)),bib=(14+10*S(2*w-1.),5*S(w-.6))); q['cau']=lambda t:(58+10*S(2*w-1.6*t),10*S(w-2*t)*t); return q
def chave(K_,t):
    from scipy.interpolate import PchipInterpolator
    k=np.array(K_,float); return float(PchipInterpolator(k[:,0],k[:,1])(np.clip(t,k[0,0],k[-1,0])))
def nasce(T=.5,fps=40):
    """deitado na relva, cabeca baixa; ergue-se num pulo, sacode a galhada e assenta"""
    Kx=dict(bz=[(0,-.47),(.05,-.475),(.20,.070),(.285,-.030),(.38,.006),(.5,-.002)],by=[(0,.03),(.20,-.02),(.5,0)],pit=[(0,-7),(.10,9),(.20,7),(.29,-3),(.5,0)],gar=[(0,16),(.18,-8),(.29,6),(.5,0)],n1=[(0,46),(.06,48),(.20,-16),(.30,8),(.5,-2)],n2=[(0,22),(.20,-10),(.30,4),(.5,0)],cb=[(0,-34),(.06,-36),(.20,-6),(.30,4),(.5,-5)],vira=[(0,16),(.20,0),(.27,-16),(.335,14),(.40,-7),(.5,0)],incl=[(0,8),(.20,0),(.27,11),(.335,-10),(.40,4),(.5,2)],ori=[(0,-40),(.22,-30),(.34,14),(.5,0)],ca=[(0,-30),(.2,70),(.5,8)]); L=[]; ant=0; m=v=0.
    for i in range(int(T*fps)+1):
        t=i/fps; k={a:chave(b,t) for a,b in Kx.items()}; q0=qparado(0); u=1-sm(t/.17); ar=S(math.pi*np.clip((t-.13)/.14,0,1)); h=k['bz']*190-k['n1']*.9; vel=(h-ant)*fps if i else 0; ant=h
        for _ in range(8): v+=(-330*m-17*v-.9*vel*8)*(1/fps/8); m+=v/fps/8
        m=float(np.clip(m,-28,28)); fe=min(1,(T-t)/.08)
        for l,y in(('FE',-.018),('FD',.024)): q0[l]=(chao(y+.10*u-.02*ar,.050*ar,58*u+26*ar,QF-60*u-14*ar),PONTA_F[0],max(2,124*u+34*ar),10*u)
        for l,y in(('TE',.026),('TD',-.044)): q0[l]=(chao(y-.13*u,.045*ar,20*ar,QT),PONTA_T[0],.07*u)
        q0|=dict(bz=k['bz'],by=k['by'],pit=k['pit'],gar=k['gar'],n1=k['n1'],n2=k['n2'],cb=k['cb'],vira=k['vira'],incl=k['incl'],orE=(0,k['ori']),orD=(0,k['ori']),juba={b:(m*fe*(.25 if b=='bib' else .8),k['vira']*-.5) for b in('jubA','jubB','jubC','bib')},cau=lambda t,c=k['ca']:(c,0)); L.append(posa(q0))
    return L,fps,False
def clipes():
    C={}; n=36; C['parado']=([posa(qparado(i/n)) for i in range(n)],15,True); n=20; C['correr']=([posa(qcorre(i/n)) for i in range(n)],40,True); C['nasce']=nasce(); return C
SK=list(C_)
if __name__=='__main__':
    a=sys.argv[1:] or ['malha','poses']; os.makedirs(AQ+'/cachef',exist_ok=True)
    if 'poses' in a: fera.poses('f_cervo',{k:tuple(np.array(J3[k])*KE) for k in OSSOS},PAI,clipes())
    for k in SK:
        if 'malha' in a or k in a: faz(k)
    fera.testa('f_cervo',[k for k in SK if os.path.exists(fera.AQ+k+'.h3')],('parado','correr','nasce'))
