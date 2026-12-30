import numpy as np, pickle, math; from plano import *; from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter as G, zoom, map_coordinates as MC
A_=lambda a,_=0:np.array(a,np.float32)
M=np.load('mundo.npz'); EST,RI,nz,TR=pickle.load(open('estradas.pk','rb')); S=50; F=2; Q=S*F; h0,w0=M['alt'].shape; h,w=h0*F,w0*F
Zz=lambda a,o=1:zoom(a.astype(np.float32),F,order=o)
alt=Zz(M['alt'],1); zi=np.kron(M['zi'],np.ones((F,F),np.uint8)); terra=Zz(G(M['terra'].astype(float),1))>.5; agua=(Zz(G(M['agua'].astype(float),.8))>.42)&terra; dter=Zz(M['dter']); dmar=Zz(M['dmar']); dser=Zz(M['dser'])
rs=np.random.RandomState(3)
def ruido(e): r=rs.rand(int(h/e)+3,int(w/e)+3).astype(np.float32); a=zoom(r,(h/(r.shape[0]-1),w/(r.shape[1]-1)),order=1)[:h,:w]; return np.pad(a,((0,h-a.shape[0]),(0,w-a.shape[1])),'edge')-.5
n=ruido(160)*.45+ruido(60)*.3+ruido(22)*.3+ruido(7)*.2
COR=dict(campo=(122,160,66),trigo=(176,166,72),lua=(74,120,104),bosque=(92,140,62),floresta=(86,134,60),pradaria=(140,168,78),dourado=(196,162,70),savana=(196,168,92),outono=(170,120,58),rubro=(178,92,56),canion=(190,120,72),costa=(150,160,92),pantano=(98,112,66),sombria=(62,92,62),selva=(56,132,66),mangue=(70,102,74),deserto=(226,198,140),fungos=(134,112,136),neve=(226,234,242),cristal=(150,180,214),arcano=(112,86,150),ossos=(186,176,154),cinza=(82,74,78))
tab=A_([COR[Z[k][5]] for k in nz]+[(120,140,80)]*(256-len(nz)),np.float32); C=tab[zi]; 
for c in range(3): C[...,c]=G(C[...,c],Q*.24)
C*=(1+n[...,None]*.42)
sl=np.hypot(*np.gradient(G(alt,1.2)))*Q; roc=np.clip((sl-1.5)/2.2,0,1)*(terra)
RCH=dict(neve=(128,136,150),cristal=(110,130,164),rubro=(150,74,48),canion=(166,92,54),cinza=(56,48,52),deserto=(196,150,100),arcano=(80,60,112)); rt=A_([RCH.get(Z[k][5],(126,120,108)) for k in nz]+[(120,116,106)]*(256-len(nz)),np.float32)[zi]; rt=np.stack([G(rt[...,c],Q*.08) for c in range(3)],-1)
C=C*(1-roc[...,None])+rt*(1+n[...,None]*.5)*roc[...,None]
nev=np.clip((G(alt,2)-1.35)/.35,0,1)*np.clip(1.5-sl/6,0,1); frio=np.isin(zi,[i for i,k in enumerate(nz) if Z[k][5]!='cinza']).astype(np.float32); neva=G(np.isin(zi,[i for i,k in enumerate(nz) if Z[k][5] in('neve','cristal','arcano','fungos','lua','sombria','ossos')]).astype(np.float32),Q*.15); C=C*(1-(nev*neva)[...,None])+A_([240,245,252.])*(nev*neva)[...,None]
# campos arados
for z,cs in(('campos',((150,170,64),(196,178,78),(120,150,58))),('trigais',((214,186,84),(196,164,70),(158,166,72)))):
    i=nz.index(z); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=(xx*.94+yy*.34)/34; v=(yy*.94-xx*.34)/24; idx=(np.floor(u)*7+np.floor(v)*13).astype(int); m=(zi==i)&(((np.floor(u/5)*3+np.floor(v/5)*5).astype(int)%3)>0)&(sl<1.2)&terra&(dmar>.35); ln=(np.abs(u%1-.5)>.45)|(np.abs(v%1-.5)>.43)
    q=np.array(cs,np.float32)[idx%3]*(1+.10*np.sin(v*50))[...,None]; q[ln]=(104,126,56); C[m]=C[m]*.25+q[m]*.75
# praia
pr=np.clip(1-dmar/(.10+.05*ruido(120)),0,1)*(sl<3)*np.where(frio>0,1,.0); C=C*(1-pr[...,None])+A_([232,212,160.])*pr[...,None]
# arvores: copas em profundidade, com relevo

AR=dict(campo=(.05,(78,122,48),2.6),trigo=(.04,(88,122,48),2.6),lua=(.55,(52,92,104),3.4),bosque=(.5,(74,120,46),3.2),floresta=(.8,(62,108,44),3.2),pradaria=(.07,(88,130,54),2.6),dourado=(.6,(214,160,48),3.2),savana=(.08,(150,146,62),2.8),outono=(.7,(196,92,36),3.2),rubro=(.05,(130,92,48),2.4),canion=(.05,(120,104,56),2.2),costa=(.2,(92,128,58),2.8),pantano=(.35,(72,92,48),3),sombria=(.92,(38,68,46),3.4),selva=(.95,(38,112,50),3.8),mangue=(.6,(52,88,58),3.2),deserto=(.02,(118,130,70),2),fungos=(.42,(176,84,120),3.8),neve=(.3,(70,104,100),3),cristal=(.5,(128,196,236),3),arcano=(.25,(150,98,206),3),ossos=(.05,(214,206,186),2.4),cinza=(.05,(60,50,50),2.4))
dn=G(rs.rand(h0,w0),14); dn=Zz((dn-dn.mean())/dn.std()); dn2=G(rs.rand(h0,w0),4); dn2=Zz((dn2-dn2.mean())/dn2.std())
mE=Image.new('L',(w,h)); d=ImageDraw.Draw(mE); LE=[]
PT=[]
for a,b,c in EST+TR:
    p=np.array(c[::3],float)[:,::-1]*F+F/2; 
    if len(p)>9: k=np.ones(7)/7; p[3:-3]=np.stack([np.convolve(p[:,i],k,'valid') for i in(0,1)],1)
    (PT if b=='t' else LE).append(p); d.line([tuple(q) for q in p],fill=255,width=4,joint='curve')
ev=np.array(mE); vil=np.zeros((h,w),bool); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); RV=dict(capital=1.05,porto=.74,inicial=.6,vila=.36)
for k,v in V.items(): r=RV[v[3]]*Q; vil|=(xx-v[1]*Q)**2+(yy-v[2]*Q)**2<(r*1.08)**2
evg=np.array(mE.filter(ImageFilter.MaxFilter(9)))>0
N=int(h*w/24); X,Y=rs.randint(4,w-5,N),rs.randint(4,h-5,N); o=np.argsort(Y); X,Y=X[o],Y[o]; rd=rs.rand(N); jx=np.clip(X+(rs.randn(N)*Q*.16).astype(int),0,w-1); jy=np.clip(Y+(rs.randn(N)*Q*.16).astype(int),0,h-1); at=zi[jy,jx]; at=np.where(at==255,zi[Y,X],at)
ok=terra[Y,X]&~agua[Y,X]&~vil[Y,X]&~evg[Y,X]&(at<255)&(dmar[Y,X]>.10)&(sl[Y,X]<5.5)
disc={}
for r in range(2,7):
    a,b=np.mgrid[-r:r+1,-r:r+1]; q=np.sqrt(a*a+b*b)/(r+.3); disc[r]=(q<1,np.sqrt(np.clip(1-q*q,0,1)),np.clip(.72+.42*(-(a+b)/(r*1.6)),.45,1.25))
del rt,roc,nev; mk=C; A2=alt.copy()
for x,y,u,z in zip(X[ok],Y[ok],rd[ok],at[ok]):
    p,c,r=AR[Z[nz[z]][5]]; p=p*min(1.6,max(0,1+.75*dn[y,x]+.35*dn2[y,x])) if p<.9 else p
    if u>p or alt[y,x]>1.7: continue
    r=int(max(2,r*(.75+.5*((u*977)%1)))); m,z_,s=disc[r]; sl_=(slice(y-r,y+r+1),slice(x-r,x+r+1)); 
    if x-r<0 or y-r<0 or x+r>=w or y+r>=h: continue
    f=.82+.4*((u*7919)%1); mk[sl_][m]=np.array(c)*f*s[m][:,None]; A2[sl_][m]=alt[y,x]+z_[m]*.055+.02
C=mk
# luz: sombreado + sombra projetada
g=G(A2,.6); gy,gx=np.gradient(g*Q*.36); L=A_([-.55,-.6,.75]); L/=np.linalg.norm(L); nn=np.sqrt(gx*gx+gy*gy+1); lu=(-gx*L[0]-gy*L[1]+L[2])/nn/L[2]; lu=np.clip(lu,.42,1.38)
som=np.zeros((h,w),np.float32); hh=np.maximum(A2,0)
for t in range(2,64,2): s=np.zeros_like(hh); k=int(t*.72); s[t:,k:]=hh[:-t,:w-k]; som=np.maximum(som,np.clip((s-hh-t/Q*.62)*22,0,1))
ao=np.clip((G(hh,Q*.22)-hh)*.7,0,.25); mm=lu*(1-.34*G(som,1.1))*(1-ao)
for c in range(3): C[...,c]*=mm*(1.03,1.0,.95)[c]
del g,gx,gy,nn,lu,som,ao,mm,hh
# agua
pf=np.clip(dter/2.6,0,1); wv=G(rs.rand(h,w).astype(np.float32)-.5,3)*9; u1=np.clip((dter+.05*n)/.11,0,1); u2=np.clip((dter+.16*n)/.42,0,1); sea=A_([98,190,186.])*(1-u1)[...,None]+A_([36,128,160.])*np.clip(u1-u2,0,1)[...,None]+A_([18,80,130.])*np.clip(u2-pf,0,1)[...,None]+A_([14,54,98.])*pf[...,None]
sea*=(1+wv*.05+n*.10)[...,None]; esp=np.clip(1-np.abs(dter-.045-.02*n)/.018,0,1)*.75; sea=sea*(1-esp[...,None])+245*esp[...,None]; C=np.where(terra[...,None],C,sea)
dcap=np.hypot(xx/Q-22.4,yy/Q-19.9); fr=np.isin(zi,[nz.index(k) for k in('cinzas','trono')]); wa=A_([30,112,146.])*(1+n*.25)[...,None]; from scipy.ndimage import distance_transform_edt as DT
da=(np.clip(DT(agua).astype(np.float32)/34,0,1)**.6)[...,None]; wa=A_([96,190,190.])*(1-da)+wa*da; wa=np.where((np.isin(zi,[nz.index('lodosos'),nz.index('brumas')])&(dcap>2.4))[...,None],wa*A_([.75,.85,.6]),wa); wa=np.where(fr[...,None],A_([255,120,30.]),wa); C=np.where((agua&terra)[...,None],wa,C)
# lava no vulcao
d=np.hypot(xx/Q-34.9,yy/Q-6.6); cr=np.clip(1-d/.2,0,1)[...,None]; C=C*(1-cr)+A_([255,110,20.])*cr*(1.1+n[...,None]); br=np.clip(1-d/.9,0,1)**3*.5; C+=np.stack([br*150,br*50,br*5],-1)
im=Image.fromarray(np.clip(C,0,255).astype(np.uint8)); 
# estradas, pontes, vilas
dr=ImageDraw.Draw(im)
for p in PT:
    for i in range(0,len(p)-3,5): dr.line([tuple(q) for q in p[i:i+4]],fill=(98,78,52),width=5); dr.line([tuple(q) for q in p[i:i+4]],fill=(214,192,146),width=3)
for p in LE: dr.line([tuple(q) for q in p],fill=(92,72,46),width=7,joint='curve')
for p in LE: dr.line([tuple(q) for q in p],fill=(232,212,166),width=4,joint='curve')
def seco(p): x,y=int(p[0]),int(p[1]); return terra[y,x] and not agua[y,x]
for p in LE+PT:
    e=[seco(q) for q in p]
    for i in range(len(p)-1):
        if not(e[i] and e[i+1]): x,y=p[i]; mar_=not terra[int(y),int(x)]; dr.line([tuple(p[i]),tuple(p[i+1])],fill=(86,60,40),width=11); dr.line([tuple(p[i]),tuple(p[i+1])],fill=(190,150,104),width=7)
TEL=dict(humanos=((70,110,190),(58,92,168),(90,128,200)),orcs=((150,52,36),(120,44,34),(176,80,46)),todas=((160,96,54),(134,82,50),(184,120,68))); TEL['elfos lunares']=((98,76,168),(76,96,170),(124,92,190)); TEL['elfos do sol']=((206,60,48),(226,176,66),(190,48,52))
def casa(x,y,a,b,an,c):
    ca,sa=math.cos(an),math.sin(an); q=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca); K_=[q(-a,-b),q(a,-b),q(a,b),q(-a,b)]; dr.polygon([(p[0]+3,p[1]+4) for p in K_],fill=(40,42,34)); cl=tuple(min(255,int(v*1.18)) for v in c); es=tuple(int(v*.72) for v in c); dr.polygon([K_[0],K_[1],q(a,0),q(-a,0)],fill=cl if sa*0+ca>0 else es); dr.polygon([q(-a,0),q(a,0),K_[2],K_[3]],fill=es)
for k,(nome,x,y,tp,ra) in V.items():
    x,y=x*Q,y*Q; r=RV[tp]*Q; T=TEL[ra]; rr=np.random.RandomState(len(nome)*7+int(x)); hs=[]
    if tp in('capital','porto'):
        P=[(x+math.cos(t)*r*1.02,y+math.sin(t)*r*.9) for t in np.linspace(0,2*math.pi,13)[:-1]]; dr.polygon(P,fill=(176,166,142))
        for a,s in((r*.3,8),(r*.62,14),(r*.88,20)):
            for i in range(int(s*1.25)): t=i/int(s*1.25)*2*math.pi+a; 
        for a in np.arange(r*.22,r*.92,17):
            m=int(2*math.pi*a/21)
            for i in range(m):
                t=i/m*2*math.pi+a
                if min(abs((t*4/(2*math.pi))%1-0),abs((t*4/(2*math.pi))%1-1))*a<9: continue
                hs.append((y+math.sin(t)*a*.9,x+math.cos(t)*a,7.5+rr.rand()*2,5.2+rr.rand(),t+math.pi/2))
        for p,q in zip(P,P[1:]+P[:1]): dr.line([(p[0]+3,p[1]+4),(q[0]+3,q[1]+4)],fill=(50,48,42),width=7); dr.line([p,q],fill=(206,200,186),width=6)
        for p in P: dr.ellipse([p[0]-7,p[1]-7,p[0]+7,p[1]+7],fill=(150,146,136)); dr.ellipse([p[0]-5,p[1]-6,p[0]+4,p[1]+3],fill=(222,216,202))
    else:
        dr.ellipse([x-r*.42,y-r*.34,x+r*.42,y+r*.34],fill=(206,186,142))
        for i in range(26 if tp=='inicial' else 13):
            for _ in range(60):
                t=rr.rand()*6.28; a=(.32+.72*rr.rand())*r; X_,Y_=x+math.cos(t)*a,y+math.sin(t)*a*.85
                if 0<int(Y_)<h and 0<int(X_)<w and seco((X_,Y_)) and not evg[int(Y_),int(X_)] and all((X_-b)**2+((Y_-a_)*1.1)**2>270 for a_,b,*_ in hs): hs.append((Y_,X_,8+rr.rand()*2,5.6+rr.rand(),t+1.57+rr.rand()*.4)); break
    for Y_,X_,a,b,an in sorted(hs):
        if seco((X_,Y_)): casa(X_,Y_,a,b,an,T[rr.randint(3)])
    if tp=='capital': 
        dr.rectangle([x-22,y-20,x+22,y+18],fill=(120,116,108)); dr.rectangle([x-20,y-22,x+20,y+14],fill=(214,208,194)); casa(x,y-4,15,9,0,(66,104,186)); [dr.ellipse([a-7,b-7,a+7,b+7],fill=(66,96,170)) for a in(x-21,x+21) for b in(y-21,y+15)]
    if tp=='porto' or k in('amanhecer','cinzeiro','farol','folhaurea','lunaria'):   # cais para o mar mais perto
        sy,sx=np.where(~terra[int(y-r*1.8):int(y+r*1.8),int(x-r*1.8):int(x+r*1.8)]); 
        if len(sx):
            sx=sx+int(x-r*1.8); sy=sy+int(y-r*1.8); i=((sx-x)**2+(sy-y)**2).argmin(); ux,uy=sx[i]-x,sy[i]-y; e=math.hypot(ux,uy); ux/=e; uy/=e
            for f in((-34,-12,12,34) if tp=='porto' else(0,)): a=(sx[i]-uy*f-ux*14,sy[i]+ux*f-uy*14); b=(a[0]+ux*54,a[1]+uy*54); dr.line([a,b],fill=(84,60,42),width=9); dr.line([a,b],fill=(176,138,96),width=6)
A=np.asarray(im,np.float32); cz=A.mean(-1,keepdims=True); im=Image.fromarray(np.clip((cz+(A-cz)*.86-128)*.96+130,0,255).astype(np.uint8)); im=im.filter(ImageFilter.UnsharpMask(1.2,60,0)); im.save('puro.png')
