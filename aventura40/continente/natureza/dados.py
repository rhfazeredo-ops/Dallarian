# recorte do continente -> dados do chao da pagina de teste.  8 un por pixel: R estrada, G agua (com sinal), B serra, 2a imagem: R trilha, G altura
import sys,pickle,json,numpy as np; sys.path.insert(0,'/home/claude/continente'); from plano import *; from PIL import Image,ImageDraw; from scipy.ndimage import distance_transform_edt as DT, gaussian_filter as G, zoom
X0,Y0,X1,Y1=15.0,21.5,21.3,26.3; U=1400; P=8; w,h=int((X1-X0)*U/P),int((Y1-Y0)*U/P); EST,RI,nz,TR=pickle.load(open('/home/claude/continente/estradas.pk','rb')); M=np.load('/home/claude/continente/mundo.npz'); S=50
def suave(c,k=9):
    p=np.array(c[::2],float)[:,::-1]/S; k_=np.ones(k)/k; q=p.copy()
    if len(p)>k: q[k//2:-(k//2)]=np.stack([np.convolve(p[:,i],k_,'valid') for i in(0,1)],1)
    return q
T=lambda p:[((x-X0)*U/P*4,(y-Y0)*U/P*4) for x,y in p]
def dist(linhas,l=0):
    im=Image.new('L',(w*4,h*4)); d=ImageDraw.Draw(im); [d.line(T(p),fill=255,width=max(4,int(l*4/P)),joint='curve') for p in linhas]; 
    if l: [d.ellipse([a-l*2/P,b-l*2/P,a+l*2/P,b+l*2/P],fill=255) for p in linhas for a,b in T(p)]
    return im
def sd(m): m=np.array(m)>0; a=(DT(~m)-DT(m))/4*P; return a[2::4,2::4]
est=[suave(c,41) for *_,c in EST]; tri=[suave(c,13) for *_,c in TR]
dentro=lambda p:((p[:,0]>X0-.4)&(p[:,0]<X1+.4)&(p[:,1]>Y0-.4)&(p[:,1]<Y1+.4)).any()
est=[p for p in est if dentro(p)]; tri=[p for p in tri if dentro(p)]; print(len(est),len(tri))
de=np.maximum(sd(dist(est)),0); dt=np.maximum(sd(dist(tri)),0) if tri else de*0+255
ria=dist([RI[-1]],96); big=dist(RI[1:2],190); ria.paste(255,(0,0),big); d=ImageDraw.Draw(ria); n,lx,ly,la,lb=LAGOS[-1]; rs=np.random.RandomState(4); f=rs.rand(6)*6
d.polygon(T([(lx+la*np.cos(t)*(1+.10*np.sin(3*t+f[0])+.06*np.sin(5*t+f[1])),ly+lb*np.sin(t)*(1+.10*np.sin(2*t+f[2])+.07*np.sin(5*t+f[3]))) for t in np.linspace(0,6.283,120)]),fill=255)
da=sd(ria); i0,j0=int(Y0*S),int(X0*S); rec=lambda a:zoom(a[i0:i0+int((Y1-Y0)*S)+1,j0:j0+int((X1-X0)*S)+1].astype(float),U/S/P,order=1)[:h,:w]
ds=rec(M['dser'])*U; al=rec(M['alt'])
q=lambda a:np.clip(a,0,255).astype(np.uint8)
Image.fromarray(np.dstack([q(de),q(128+da),q(ds/4)])).save('pagina/dados1.png'); Image.fromarray(np.dstack([q(dt),q(al*80),q(da*0)])).save('pagina/dados2.png')
v=V['lenha']; pb=[]
for p in est:   # pontes: onde a estrada cruza o riacho (meio do trecho molhado)
    q_=np.array([[np.interp(t,np.arange(len(p)),p[:,k]) for k in(0,1)] for t in np.linspace(0,len(p)-1,len(p)*12)]); xy=np.stack([(q_[:,0]-X0)*U,(q_[:,1]-Y0)*U],1); ok=[0<=y/P<h and 0<=x/P<w and da[int(y/P),int(x/P)]<0 for x,y in xy]; m=np.where(ok)[0]
    if len(m): g=xy[m]; an=np.degrees(np.arctan2(g[-1,1]-g[0,1],g[-1,0]-g[0,0])); an=(an+90)%180-90; print('molhado',g[0],g[-1]); pb.append([round(float(g[:,0].mean())),round(float(g[:,1].mean())),round(float(an))])
pb=[b for k,b in enumerate(pb) if all(abs(b[0]-c[0])+abs(b[1]-c[1])>200 for c in pb[:k])]
json.dump(dict(w=w*P,h=h*P,p=P,vila=[(v[1]-X0)*U,(v[2]-Y0)*U],lago=[(lx-X0)*U,(ly-Y0)*U],pontes=pb),open('pagina/dados.json','w')); print(w,h,pb,(v[1]-X0)*U,(v[2]-Y0)*U)
