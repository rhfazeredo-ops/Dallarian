# desenhos de piso das dungeons (entalhes, tapetes, rachaduras, manchas) -> pisos.png, pisos_i.json. Pixel puro, sem borda macia; escuro/claro transparente serve em qualquer cor de piso.
import numpy as np,json,math,random
from PIL import Image
K=.643; O={}; T=[]
def nova(w,h): return np.zeros((h,w,4),np.uint8)
def poe(n,a): T.append((n,a))
def grade(R):
    w=2*R+4; h=int(2*R*K)+6; Y,X=np.mgrid[0:h,0:w]; x=X-w/2+.5; y=(Y-h/2+.5)/K; return nova(w,h),x,y,np.hypot(x,y),np.arctan2(y,x)
ES=(22,14,30,92); CL=(255,246,226,58); ES2=(22,14,30,46)
def talho(a,m,x,y):   # sulco escuro com fio de luz embaixo
    b=np.zeros_like(m); b[1:]=m[:-1]; a[b&~m]=CL; a[m]=ES
def medal(n,R,f,cor=None):
    a,x,y,d,q=grade(R); a[(d<R)&(((x//9).astype(int)+(y//9).astype(int))%2==0)]=(22,14,30,14)
    if cor: 
        for m,c in cor(x,y,d,q,R): a[m]=c
    talho(a,f(x,y,d,q,R),x,y)
    # gasto pelo tempo
    rng=np.random.default_rng(len(n)*7+R); g=rng.random((a.shape[0]//6+2,a.shape[1]//8+2)); G=np.kron(g,np.ones((6,8)))[:a.shape[0],:a.shape[1]]; a[(G>.93)]=0; poe(n,a)
an=lambda d,r,e=2.2:abs(d-r)<e
def estrela(x,y,d,q,R,n=8,r0=.34,r1=.74,g=0): t=np.abs(((q+g)/math.tau*n)%1-.5)*2; return d-(R*(r0+(r1-r0)*t))
OU_=(236,190,92,150); AZ_=(110,160,240,130); VM_=(196,60,60,120); RX_=(180,110,240,130); VD_=(96,220,140,110)
medal('m_estrela',150,lambda x,y,d,q,R:an(d,R*.97)|an(d,R*.84)|(np.abs(estrela(x,y,d,q,R))<3)|an(d,R*.2),lambda x,y,d,q,R:[((estrela(x,y,d,q,R)<0)&(((q/math.tau*16)%1<.5)),(22,14,30,60)),((d<R*.97)&(d>R*.84)&((q/math.tau*48)%1<.4),ES2)])
medal('m_sol',170,lambda x,y,d,q,R:an(d,R*.98)|an(d,R*.36)|an(d,R*.3)|(np.abs(estrela(x,y,d,q,R,12,.4,.88))<2.6),lambda x,y,d,q,R:[((estrela(x,y,d,q,R,12,.4,.88)<0)&(d>R*.36),OU_),(d<R*.3,(236,190,92,90)),((d<R*.3)&((q/math.tau*12)%1<.5),(214,140,60,110))])
def lua(x,y,d,R): return (d<R*.66)&(np.hypot(x-R*.26,y+R*.06)>R*.52)
medal('m_lua',160,lambda x,y,d,q,R:an(d,R*.98)|an(d,R*.86)|((np.hypot(x-R*.3,y)<R*.07)),lambda x,y,d,q,R:[(lua(x,y,d,R),(214,222,252,130)),((d<R*.98)&(d>R*.86)&((q/math.tau*8)%1<.5),AZ_)]+[(np.hypot(x-R*a,y-R*b)<R*.035,(240,244,255,170)) for a,b in((.3,-.3),(.5,.1),(.34,.4),(.1,.02))])
RUN=[[(0,-1,0,1),(0,-1,.6,-.3),(.6,-.3,0,.2)],[(-.5,-1,-.5,1),(.5,-1,.5,1),(-.5,-.2,.5,.3)],[(-.6,1,0,-1),(0,-1,.6,1),(-.3,.2,.3,.2)],[(0,-1,0,1),(-.6,-.5,.6,-.5),(-.6,.5,.6,.5)],[(-.6,-1,.6,0),(.6,0,-.6,1)],[(0,-1,-.6,0),(-.6,0,0,1),(0,1,.6,0),(.6,0,0,-1)]]
def runas(x,y,R,r,n,t):
    m=np.zeros(x.shape,bool)
    for k in range(n):
        a=k*math.tau/n; X=x-math.cos(a)*R*r; Y=y-math.sin(a)*R*r
        for p,b,c,e in RUN[k%6]: p,b,c,e=[v*t for v in(p,b,c,e)]; L=(c-p)**2+(e-b)**2; u=np.clip(((X-p)*(c-p)+(Y-b)*(e-b))/L,0,1); m|=np.hypot(X-p-(c-p)*u,Y-b-(e-b)*u)<1.9
    return m
for n,c in(('m_runaR',RX_),('m_runaV',VD_),('m_runaA',AZ_)):
    medal(n,150,lambda x,y,d,q,R:an(d,R*.97)|an(d,R*.7)|an(d,R*.4),lambda x,y,d,q,R:[(runas(x,y,R,.835,12,11),(*c[:3],215)),((np.abs(estrela(x,y,d,q,R,3,.2,.4))<2.4)|(np.abs(estrela(x,y,d,q,R,3,.2,.4,math.pi/3))<2.4),(*c[:3],190))])
medal('m_quadra',150,lambda x,y,d,q,R:an(np.maximum(abs(x),abs(y)),R*.94)|an(np.maximum(abs(x),abs(y)),R*.8)|(an(abs(x)+abs(y),R*.78,3))|an(d,R*.3),lambda x,y,d,q,R:[((abs(x)+abs(y)<R*.78)&(d>R*.3)&((x>0)==(y>0)),(22,14,30,50))])
medal('m_escudo',150,lambda x,y,d,q,R:an(d,R*.97)|an(d,R*.88),lambda x,y,d,q,R:[(((abs(x)<R*.46-np.maximum(0,y)*.0-np.maximum(0,y+R*.05)*.62)&(y>-R*.55)&(y<R*.7)),(66,96,180,110)),((abs(x)<R*.07)&(y>-R*.5)&(y<R*.55),OU_),((abs(y+R*.15)<R*.07)&(abs(x)<R*.4),OU_)])
# rachaduras
for v in range(4):
    rd=random.Random(v+3); w,h=230,110; a=nova(w,h); m=np.zeros((h,w),bool)
    def ramo(x,y,g,n,e):
        for _ in range(n):
            g+=rd.uniform(-.5,.5); l=rd.uniform(6,13)
            for t in range(int(l*2)):
                X=int(x+math.cos(g)*t/2); Y=int(y+math.sin(g)*t/2*K)
                if 0<X<w-2 and 0<Y<h-2: m[Y:Y+(2 if e>1 else 1),X:X+e]=1
            x+=math.cos(g)*l; y+=math.sin(g)*l*K
            if e>1 and rd.random()<.4: ramo(x,y,g+rd.choice((-1,1))*rd.uniform(.6,1.2),rd.randint(2,5),1)
    for s in range(3): ramo(w/2,h/2,s*2.1+v,rd.randint(6,9),2)
    b=np.zeros_like(m); b[1:]=m[:-1]; a[b&~m]=CL; a[m]=(18,10,24,150); poe('racha%d'%v,a)
# manchas orgânicas em blocos de 2 px
def ruido(w,h,s,f):
    r=np.random.default_rng(s); g=np.zeros((h,w)); 
    for q,p in((f,1),(f/2,.5),(f/4,.25)):
        c=r.random((int(h/K/q)+3,int(w/q)+3)); im=Image.fromarray((c*255).astype(np.uint8)).resize((w,h),Image.BICUBIC); g+=np.asarray(im)/255*p
    return g/1.75
def mancha(n,s,w,h,cs,corte=.42):
    W,H=w//2,h//2; Y,X=np.mgrid[0:H,0:W]; d=np.hypot((X-W/2)/(W/2),(Y-H/2)/(H/2)); v=ruido(W,H,s,18)-d*.42+.12-np.maximum(0,d-.72)*1.6; a=nova(W,H)
    for lim,c in cs: a[v>corte+lim]=c
    poe(n,np.kron(a,np.ones((2,2,1),np.uint8)))
for k in range(3):
    mancha('sujo%d'%k,k,220,120,[(0,(20,12,26,34)),(.1,(20,12,26,58))]); mancha('musgo%d'%k,k+10,190,110,[(0,(54,104,58,120)),(.07,(78,138,70,150)),(.15,(120,172,84,170))]); mancha('neve%d'%k,k+20,210,120,[(0,(214,228,248,150)),(.06,(236,244,255,210))]); mancha('sangue%d'%k,k+30,150,84,[(0,(96,18,32,140)),(.08,(134,26,38,170))],.46); mancha('gosma%d'%k,k+40,160,90,[(0,(58,120,44,170)),(.05,(104,190,62,200)),(.16,(190,246,130,220))],.46); mancha('brasa%d'%k,k+50,180,100,[(0,(24,14,22,120)),(.07,(24,14,22,170)),(.2,(236,96,40,200))]); mancha('areia%d'%k,k+60,210,116,[(0,(240,206,140,120)),(.08,(252,226,170,160))]); mancha('agua%d'%k,k+70,180,100,[(0,(30,50,90,110)),(.05,(70,140,190,150)),(.2,(150,214,236,190))])
# tapetes compridos e gastos
for n,c1,c2,c3 in(('tapV',(150,40,50),(228,180,84),(110,26,40)),('tapA',(58,84,164),(226,196,120),(38,54,116)),('tapR',(104,66,160),(214,204,250),(70,42,116)),('tapM',(142,96,64),(222,190,140),(100,64,48))):
    w,h=300,132; a=nova(w,h); Y,X=np.mgrid[0:h,0:w]; x=X-w/2+.5; y=Y-h/2+.5; q=np.maximum(abs(x)-(w/2-14),(abs(y)-(h/2-6))*1.3); D=-q
    def p(m,c,al=255): a[m]=(*c,al)
    p(D>0,c1); p((D>5)&(D<9),c2); p((D>12)&(D<15),c3); z=np.abs((x%46)-23)/23+np.abs(y)/30; p((z<1)&(D>18),c3); p((z<.78)&(D>18),c2); p((z<.5)&(D>18),c1); p((z<.2)&(D>18),c2)
    p((abs(x)>=w/2-14)&(abs(x)<w/2-3)&(abs(y)<h/2-7)&(Y%4<2),(232,218,190)); g=ruido(w//2,h//2,len(T),20); G=np.kron(g,np.ones((2,2))); a[(G>.68)&(D<26)]=0; sh=(G>.56)&(a[...,3]>0); a[sh,:3]=(a[sh,:3]*.86).astype(np.uint8); b=(D>0)&(D<2); a[b&(a[...,3]>0)]=(*[int(v*.5) for v in c1],255); poe(n,a)
# grade de ferro no chão
w,h=120,78; a=nova(w,h); Y,X=np.mgrid[0:h,0:w]; a[2:-2,2:-2]=(16,10,20,235); a[2:-2,2:-2][((X[2:-2,2:-2]%16)<4)]=(92,96,118,255); a[2:-2,2:-2][((X[2:-2,2:-2]%16)==3)]=(58,60,78,255); a[:, :6]=a[:,-6:]=a[:6]=a[-6:]=(78,82,104,255); a[:2]=(128,134,158,255); a[-2:]=(40,38,54,255); poe('grade',a)
X=0; H=max(a.shape[0] for _,a in T); W=2000; x=y=l=0; P=[]
for n,a in sorted(T,key=lambda t:-t[1].shape[0]):
    if x+a.shape[1]>W: x=0; y+=l+2; l=0
    P.append((n,a,x,y)); x+=a.shape[1]+2; l=max(l,a.shape[0])
I=np.zeros((y+l,W,4),np.uint8)
for n,a,x,y in P: I[y:y+a.shape[0],x:x+a.shape[1]]=a; O[n]=[x,y,a.shape[1],a.shape[0]]
Image.fromarray(I).save('pisos.png'); json.dump(O,open('pisos_i.json','w')); print(len(O),I.shape)
