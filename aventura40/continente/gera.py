import numpy as np, json, math; from plano import *; from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as G, distance_transform_edt as DT, map_coordinates as MC, zoom
from skimage.graph import MCP_Geometric
S=50; w,h=int(50*S),int(41.5*S); R=np.random.RandomState(7)
def ru(f,s,o=5):
    a=np.zeros((h,w)); t=0
    for k in range(o):
        n=f*2**k; r=np.random.RandomState(s*31+k).rand(int(h/w*n)+4,int(n)+4); yy,xx=np.mgrid[0:h,0:w]; a+=MC(r,[yy/w*n+.5,xx/w*n+.5],order=3,mode='reflect')*.5**k; t+=.5**k
    a/=t; return (a-a.mean())/a.std()
yy,xx=np.mgrid[0:h,0:w]/float(S)
n1,n2,n3,n4=ru(14,1),ru(14,2),ru(40,3,4),ru(40,4,4); n5,n6=ru(95,21,3),ru(95,22,3); px=xx+n1*.55+n3*.21+n5*.07; py=yy+n2*.55+n4*.21+n6*.07
def poli(P):
    m=Image.new('L',(w*2,h*2)); q=np.array(P+P[:1],float); t=np.arange(len(q)); 
    from scipy.interpolate import CubicSpline; c=CubicSpline(t,q,bc_type='periodic')(np.linspace(0,len(P),len(P)*20)); ImageDraw.Draw(m).polygon([tuple(p*S*2) for p in c],fill=255); return np.array(m.resize((w,h),1))/255.
base=np.maximum.reduce([poli(p) for p in [CONT]+ILHAS]); base=G(base,3); terra=MC(base,[np.clip(py*S,0,h-1),np.clip(px*S,0,w-1)],order=1)>.5
from skimage.morphology import remove_small_objects as RO, remove_small_holes as RH
terra=RH(RO(terra,900),3000)
def spl(P,n=400):
    from scipy.interpolate import CubicSpline; P=np.array(P,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; return CubicSpline(t,P)(np.linspace(0,t[-1],n))
# agua doce
rio=np.zeros((h,w)); im=Image.new('L',(w,h)); dr=ImageDraw.Draw(im); RI=[]
for k,r in enumerate(RIOS):
    c=spl(r); s=np.linspace(0,1,len(c)); rr=np.random.RandomState(50+k); 
    for f,a in((9,.16),(21,.07)): c[:,0]+=a*np.sin(s*f*2+rr.rand()*6)*np.sin(s*np.pi); c[:,1]+=a*np.sin(s*f*2.3+rr.rand()*6)*np.sin(s*np.pi)
    RI.append(c)
    for p,q,u in zip(c[:-1],c[1:],s): l=2+6*min(1,u*2.2); dr.line([tuple(p*S),tuple(q*S)],fill=255,width=int(l)); dr.ellipse([p[0]*S-l/2,p[1]*S-l/2,p[0]*S+l/2,p[1]*S+l/2],fill=255)
rio=np.array(im)>0; lago=np.zeros((h,w),bool)
for _,x,y,a,b in LAGOS: lago|=((px*.55+xx*.45-x)/a)**2+((py*.55+yy*.45-y)/b)**2<1
agua=(rio|lago)&terra; mar=~terra
# zonas
nz=list(Z); ILH=dict(selva=1,mangue=1,cinzas=2,trono=2)
from skimage.measure import label
lb=label(terra); ml=lb[int(22*S),int(28*S)]; il={1:lb[int(37.5*S),int(33*S)],2:lb[int(6*S),int(36*S)]}
qx=xx+n1*.75+n3*.32+n5*.12; qy=yy+n2*.75+n4*.32+n6*.12; D=np.stack([np.where((lb==(il[ILH[k]] if k in ILH else ml))|~np.isin(lb,[ml,il[1],il[2]]),np.hypot(qx-Z[k][1],qy-Z[k][2]),1e6) for k in nz]); zi=D.argmin(0); zi[mar]=255
nv=np.array([(Z[k][3]+Z[k][4])/2 for k in nz])
# fronteiras: salto grande de nivel vira serra (ninguem passa por engano)
viz={}; ser=np.zeros((h,w),bool)
for ax in(0,1):
    a=zi; b=np.roll(zi,-1,ax); m=(a!=b)&(a<255)&(b<255); 
    for i,j in set(map(tuple,np.sort(np.stack([a[m],b[m]],1),1))): viz[(i,j)]=viz.get((i,j),0)+int(((np.minimum(a,b)==i)&(np.maximum(a,b)==j)&m).sum())
    for (i,j) in list(viz):
        if abs(nv[i]-nv[j])>(7.9 if min(nv[i],nv[j])<5 else 8.1): ser|=m&(np.minimum(a,b)==i)&(np.maximum(a,b)==j)
dser=DT(~ser)/S; dmar=DT(terra)/S; dter=DT(mar)/S; dag=DT(~agua)/S
BI={k:Z[k][5] for k in nz}; B=np.array([BI[k] for k in nz]+['mar'])[np.where(zi==255,len(nz),zi)]
al=dict(neve=1.5,cristal=.8,cinza=1.2,canion=.75,ossos=.5,arcano=.7,sombria=.35,bosque=.3,outono=.3,floresta=.25,rubro=.3,lua=.3,deserto=.22,fungos=.3); AL=np.zeros((h,w))+.12
for b,v in al.items(): AL[B==b]=v
AL=G(AL,16); rid=(1-np.abs(ru(26,9,5))/1.6).clip(0,1.2)**1.6; rid2=(1-np.abs(ru(60,10,4))/1.6).clip(0,1.2)**1.5
serra=np.exp(-(dser/.42)**2)*1.9*(.55+.6*rid); bo=np.minimum(1,dmar/.8)*np.minimum(1,.15+dag/.5)
alt=.06+bo*(AL*(.25+1.1*rid*(.6+.5*rid2))+serra*(.7+.5*rid2)+.05*(ru(30,5)+1.5)); 
# vulcoes
for x,y,r,a in((34.9,6.6,1.5,2.6),(36.5,4.3,1.5,1.5)):
    d=np.hypot(px*.4+xx*.6-x,py*.4+yy*.6-y); alt+=a*np.clip(1-d/r,0,1)**1.4*bo*(.8+.3*rid2); alt-=np.where(d<.26*(a>2),1.0,0)
VI={k:(v[1],v[2]) for k,v in V.items()}
for k,(x,y) in VI.items(): r=1.15 if V[k][3]=='capital' else .8 if V[k][3] in('inicial','porto') else .5; g=np.exp(-(np.hypot(xx-x,yy-y)/r)**4); alt=alt*(1-g)+.1*g
alt=np.where(terra,alt,-np.minimum(dter,3)); alt=np.where(agua,.02,alt)
# estradas
incl=np.hypot(*np.gradient(G(np.maximum(alt,0),2)))*S; custo=1+4.5*np.minimum(incl,3)+14*np.exp(-(dser/.4)**2)*(dser<.9)+np.where(agua,9,0)+3*np.exp(-dmar/.15); custo[mar]=5000
for a,b in PONTES:
    for t in np.linspace(0,1,400): x,y=(np.array(a)*(1-t)+np.array(b)*t)*S; custo[int(y)-3:int(y)+4,int(x)-3:int(x)+4]=np.minimum(custo[int(y)-3:int(y)+4,int(x)-3:int(x)+4],1.2)
q=2; cq=custo[::q,::q].copy(); EST=[]
for a,b in CAM:
    A,Bb=[(int(VI[k][1]*S/q),int(VI[k][0]*S/q)) for k in(a,b)]; m=MCP_Geometric(cq); m.find_costs([A],[Bb]); c=np.array(m.traceback(Bb))*q; EST.append((a,b,c))
    for y,x in c[::2]//q: cq[max(0,y-1):y+2,max(0,x-1):x+2]=np.minimum(cq[max(0,y-1):y+2,max(0,x-1):x+2],.45)
TR=[]
vl=list(VI)
for k in nz:
    zx,zy=Z[k][1:3]; ps=[(c[:,1]-zx*S)**2+(c[:,0]-zy*S)**2 for *_,c in EST]; m0=min(p.min() for p in ps)**.5/S
    if m0<1.6: continue
    m=MCP_Geometric(cq); jj=min(range(len(ps)),key=lambda i:ps[i].min()); al_=[c[::6]//q for *_,c in EST]; m.find_costs([tuple(p) for a in al_ for p in a]); yy_,xx_=int(zy*S/q),int(zx*S/q); c=np.array(m.traceback((yy_,xx_)))*q; TR.append((k,'t',c)); EST2=c
np.savez_compressed('mundo.npz',alt=alt.astype(np.float32),zi=zi.astype(np.uint8),agua=agua,rio=rio,terra=terra,dser=dser.astype(np.float32),dmar=dmar.astype(np.float32),dter=dter.astype(np.float32)); import pickle; pickle.dump((EST,RI,nz,TR),open('estradas.pk','wb'))
tot=0
for i,k in enumerate(nz): a=(zi==i).sum()/S/S*K*K; tot+=a; print(f"{k:11s} nv {Z[k][3]}-{Z[k][4]} area {a:6.1f} ({a/14.7:.1f} mapas de hoje)", [ (nz[j if u==i else u],int(abs(nv[u]-nv[j]))) for (u,j),c in viz.items() if i in(u,j) and c>60 and abs(nv[u]-nv[j])<=8.1])
print('terra',tot,'mi un²; hoje',41*14.7)
for k,(x,y) in VI.items(): print(k,'terra' if terra[int(y*S),int(x*S)] and not agua[int(y*S),int(x*S)] else 'AGUA!!',nz[zi[int(y*S),int(x*S)]] if zi[int(y*S),int(x*S)]<255 else '-')
print({f'{a}-{b}':(round(len(c)/S,1),int(custo[c[:,0],c[:,1]].max())) for a,b,c in EST})
