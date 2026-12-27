"""Efeitos de luz v2, em pixel exato: fx_pal.png + fx_pal.json. Mesmos 5 tons de ouro da v1 (o jogo troca a cor por herói/skin); some por pontilhado, nunca por borrado."""
import numpy as np,json,math
from PIL import Image
P=[(176,92,24),(236,150,40),(255,202,76),(255,236,150),(255,255,236)]; TAU=2*math.pi; O={}; IM=[]; R_=np.random.RandomState
BY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
def salva(n,fr,ax,ay): O[n]=[len(fr),fr[0].shape[1],fr[0].shape[0],ax,ay]; IM.append((n,np.concatenate(fr,1)))
def grade(w,h,cx,cy,ry=1.0): y,x=np.mgrid[0:h,0:w].astype(float); return x-cx,(y-cy)/ry
class Q:   # quadro: tom 0..5 e opacidade
    def __init__(s,w,h): s.v=np.zeros((h,w)); s.a=np.zeros((h,w)); s.d=np.tile(BY,(h//4+1,w//4+1))[:h,:w]
    def p(s,m,t,a=255,f=None):   # f: 0..1 quanto do pontilhado aparece
        if f is not None: m=m&(np.broadcast_to(f,m.shape)>s.d)
        s.v[m]=t if np.isscalar(t) else t[m]; s.a[m]=a if np.isscalar(a) else a[m]
    def luz(s,e,f=None,lim=(.12,.3,.5,.72,.9),al=(120,190,235,250,255)):   # campo 0..1 -> tons
        for i,(l,a) in enumerate(zip(lim,al)): s.p(e>l,i+1,a,f)
    def fim(s):
        o=np.zeros((*s.v.shape,4),np.uint8)
        for i in range(1,6): o[s.v==i,:3]=P[i-1]
        o[...,3]=np.where(s.v>0,s.a,0); return o
def ondula(a,f,k,sd): r=R_(sd); return sum(np.sin(a*n+r.rand()*TAU+f*w)/i for i,(n,w) in enumerate(((k,.5),(k*2+1,-.8),(k*3+2,1.1)),1))/1.8
# círculo de runas no chão
RUN=['X.X/.X./X.X','XX./X.X/XX.','.X./XXX/X.X','X../XXX/..X','XXX/.X./.X.','X.X/XXX/X.X','.XX/X../.XX','XX./.X./.XX']; RUN=[np.array([[c=='X' for c in l] for l in r.split('/')]) for r in RUN]
for R,nm in((72,'terra0'),(83,'terra1'),(94,'terra2')):
    fr=[]; W,H=2*R+6,int(2*R*.66)+6
    for f in range(12):
        x,y=grade(W,H,W/2-.5,H/2-.5,.66); r=np.hypot(x,y); a=np.arctan2(y,x); g=f/12*TAU/8; q=Q(W,H); u=r/R
        q.p(r<R-1,1,54); q.p(r<R-1,2,96,np.clip((u-.45)*1.3,0,1)); q.p((r<R-3)&(((a+g*1.0)*8/TAU)%1<.5)&(u>.66)&(u<.86),2,110,.5)   # chão aceso para a borda, faixas girando
        for k in range(8): b=a-(k*TAU/8+g); q.p((np.abs(np.sin(b))*r<1.1+2.2*(1-u))&(np.cos(b)>0)&(u>.3)&(u<.62),3,170,.9-u)
        for r0,e,t,al in((R-1.8,1.8,3,255),(R-1.6,.8,5,255),(R*.86,.75,4,235),(R*.64,1.4,3,240),(R*.64,.6,5,255),(R*.3,1.1,4,240)): q.p(np.abs(r-r0)<e,t,al)
        for k in(0,1): b=a+g*(1 if k else -1)+k*TAU/8; d=np.maximum(np.abs(r*np.cos(b)),np.abs(r*np.sin(b))); q.p((np.abs(d-R*.45)<1.0)&(r<R*.64),4,240)
        q.p(r<R*.2,2,130); fl=np.abs(np.cos((a+g*2)*2)); q.p(r<R*(.08+.16*fl**6),4,245); q.p(r<R*(.04+.1*fl**6),5,255)
        for k in range(16):   # runas na faixa de fora
            b=k*TAU/16+g/2; X=W/2-.5+math.cos(b)*R*.75; Y=H/2-.5+math.sin(b)*R*.75*.66; m=np.zeros((H,W),bool); i,j=int(round(Y))-2,int(round(X))-3; m[i:i+6,j:j+6]=np.kron(RUN[(k*3)%8],np.ones((2,2),bool)); ac=(k-f*16//12)%16<3; q.p(m,5 if ac else 3,255 if ac else 215)
        for k in range(4): b=k*TAU/4-g; X,Y=math.cos(b)*(R-2),math.sin(b)*(R-2); d=np.abs(x-X)+np.abs(y-Y); q.p(d<5.5,3); q.p(d<3.2,5)
        fr.append(q.fim())
    salva(nm,fr,W//2,H//2)
# escudo: bolha de favos com luz correndo e borda viva
fr=[]
for f in range(8):
    W,H=78,92; x,y=grade(W,H,38.5,45.5); r=np.hypot(x/36.5,y/43.5); q=Q(W,H); n=1/np.sqrt(np.clip(1-r**2*.72,.08,1)); X,Y=x*n,y*n; s=8.0; hx=np.zeros((H,W))
    A=X/s; B=Y/s; c1=np.stack([np.mod(A,1.732)-.866,np.mod(B,1)-.5]); c2=np.stack([np.mod(A-.866,1.732)-.866,np.mod(B-.5,1)-.5]); c=np.where((c1**2).sum(0)<(c2**2).sum(0),c1,c2); e=np.maximum(np.abs(c[1]),np.abs(c[1])*.5+np.abs(c[0])*.866); hx=e>.43
    on=np.exp(-((Y+X*.5-f*22+88)/13)**2)+np.exp(-((Y+X*.5-f*22-88)/13)**2)+np.exp(-((Y+X*.5-f*22+264)/13)**2)
    q.p(r<1,1,16); q.p(r<1,2,40,np.clip(r*1.6-.75,0,1)); q.p((r<1)&hx,3,46+44*r); q.p((r<1)&hx&(on>.35),4,190); q.p((r<1)&~hx&(on>.72),3,70); q.p((r<1)&(r>.87),3,150,np.clip((r-.85)*8,0,1)); q.p((r<1)&(r>.955),4,240); q.p((r<1)&(r>.975)&(y<-6),5,255)
    q.p(np.hypot((x+17)/7,(y+27)/3)+0*x<1,5,235); q.p(np.hypot((x+25)/2.6,(y+18)/2.4)<1,5,215); b=np.arctan2(y,x)
    for k in range(5): z=k*TAU/5+f*TAU/40; q.p(np.abs(x-math.cos(z)*36)+np.abs(y-math.sin(z)*43)<3,5)
    fr.append(q.fim())
salva('escudo',fr,39,84)
# onda de impacto no chão: frente de luz com labaredas para fora, rastro pontilhado e estilhaços
fr=[]; N=12; rs=R_(4); ES=[(rs.rand()*TAU,.55+.6*rs.rand(),1+rs.rand()*1.6) for _ in range(26)]
for f in range(N):
    W,H=240,164; x,y=grade(W,H,119.5,81.5,.66); r=np.hypot(x,y); a=np.arctan2(y,x); u=(f+.6)/N; q=Q(W,H); R0=8+88*(1-(1-u)**2.3); viva=1-u
    lg=2.2+15*viva**1.5; fl=np.clip(.5+.5*ondula(a,f*.9,9,3),0,1)**1.6; d=r-R0
    q.p((d<0)&(r>R0*(.25+.6*u)),2,150,np.clip(1-(-d)/(R0*.6+4),0,1)**2*viva*1.15)   # rastro
    q.p((d>-lg*.55)&(d<lg*(.15+.95*fl)),2,235); q.p((d>-lg*.4)&(d<lg*(.05+.65*fl)),3); q.p((d>-lg*.26)&(d<lg*.36*fl+.5),4); q.p((d>-lg*.13)&(d<lg*.14*fl+.6),5)
    if u>.62: q.v[(q.d<(u-.62)*2.3)&(q.v<5)]=0
    if f<4: k=1-f/4; q.luz(np.clip(1-r/(30*k+9),0,1)*1.25*(.5+.5*k),lim=(.1,.25,.42,.6,.78)); [q.p((np.abs(np.sin(a-z*TAU/8-.2)*r)<2.6*k*(1-r/(74*k+12)))&(np.cos(a-z*TAU/8-.2)>0)&(r<74*k+12),5) for z in range(8)]
    for z,v,t in ES:
        rr=10+92*v*(1-(1-u)**2); al=math.sin(min(1,u*1.05)*math.pi)*15*v; X,Y=math.cos(z)*rr,math.sin(z)*rr-al/.66; l=t*viva**.6
        if u<.93: q.p((np.abs(x-X)<l)&(np.abs(y-Y)*.66<l),5 if u<.5 else 4); u<.6 and q.p((np.abs(x-X*.94)<l*.7)&(np.abs(y-Y*.94)*.66<l*.7),3,220)
    fr.append(q.fim())
salva('anel',fr,120,82)
# raio: coluna com fitas em espiral, miolo branco e estouro na base
fr=[]; N=10
for f in range(N):
    W,H=92,316; x,y=grade(W,H,45.5,0); q=Q(W,H); w=[4,13,16,15,13,11,8,5.5,3,1.2][f]; by=300; yy=y-by; tr=np.sin(y*.05+f*1.3)*1.6*(f>0)+np.sin(y*.17-f*2)*.9*(f>0); X=x-tr; d=np.abs(X); at=y<by+2
    gr=np.sin(y*.23+f*2.1)*1.4+np.sin(y*.61+f)*.8
    q.p(at&(d<w*1.75+gr),1,120,np.clip(1.3-d/(w*1.75+1),0,1)); q.p(at&(d<w*1.15+gr+1),2,225); q.p(at&(d<w*.85+gr*.6+.8),3); q.p(at&(d<w*.6+gr*.4+.5),4); q.p(at&(d<w*.38+.5),5)
    for k in(0,1):   # fitas
        ph=y*.062-f*.95+k*math.pi; X2=np.sin(ph)*(w*1.5+7); fr_=np.cos(ph)>0; q.p(at&(np.abs(x-X2)<1.5+.9*np.cos(ph))&fr_&(f<8),5 if f<5 else 4); q.p(at&(np.abs(x-X2)<1)&~fr_&(d>w*.9)&(f<8),3,190)
    b=np.hypot(x,yy/.42); e=np.arctan2(yy/.42,x); u=(f+1)/N; R0=10+34*u**.6; q.p(np.abs(b-R0)<5*(1-u)+.8,3); q.p(np.abs(b-R0)<2.6*(1-u)+.5,5); q.luz(np.clip(1-b/(w*2+7),0,1)*1.2,lim=(.08,.25,.4,.55,.7))
    rs=R_(9)
    for k in range(16): sx=(rs.rand()-.5)*76; v0=rs.rand(); Y=by-((v0+f*.055*(1+rs.rand()))%1)*250; l=1.2 if k%3 else 2.2; f<9 and q.p(np.abs(x-sx)+np.abs(y-Y)<l*(1.5-u),5 if k%2 else 4)
    fr.append(q.fim())
salva('raio',fr,46,300)
# cura: fita dupla subindo, folhas de luz e cruzes
fr=[]; N=14
for f in range(N):
    W,H=84,128; x,y=grade(W,H,41.5,0); q=Q(W,H); u=f/(N-1); by=112; en=min(1,(f+1)/3); sai=np.clip((1-u)/.35,0,1); w=25*en; t=y-(18+6*np.sin(x*.5+f)); al=np.clip(t/60,0,1)
    q.p((np.abs(x)<w)&(y<by)&(t>0),1,80,al*sai*(1-np.abs(x)/w*.6)); q.p((np.abs(x)<w)&(y<by)&(t>0)&(((x*1.7+f*3)%11)<2),3,150,al*sai*.8)
    b=np.hypot(x/33,(y-by)/11.5); q.p(b<1,2,95,(b*1.1)*sai); [q.p(np.abs(b-((k/3+f*.075)%1))*30<1.3,4 if k%2 else 3,240,sai*1.05) for k in range(3)]; q.p((np.abs(b-1)<.05),4,250,sai*1.05)
    for k in(0,1):
        h=by-y; ph=h*.085-f*.62+k*math.pi; top=min(1,(f+1.5)/6)*104; X2=np.sin(ph)*(27-h*.09); fre=np.cos(ph)>0; m=(h>0)&(h<top)&(h>max(0,(u-.55)*230)); L=1.2+1.5*np.abs(np.cos(ph)); q.p(m&(np.abs(x-X2)<L+.9)&fre,3,240); q.p(m&(np.abs(x-X2)<L)&fre,5); q.p(m&(np.abs(x-X2)<L*.7)&~fre,2,200)
    rs=R_(5)
    for k in range(9): sx=(rs.rand()-.5)*66; Y=by-6-((rs.rand()+f*.07)%1)*98; s=[3.6,2.6,4.4][k%3]; c=((np.abs(x-sx)<1.1)&(np.abs(y-Y)<s))|((np.abs(y-Y)<1.1)&(np.abs(x-sx)<s)); u<.93 and (q.p((np.abs(x-sx)<2)&(np.abs(y-Y)<s+1)|(np.abs(y-Y)<2)&(np.abs(x-sx)<s+1),3,200),q.p(c,5))
    fr.append(q.fim())
salva('cura',fr,42,112)
# faísca de acerto: clarão, estrela de lâminas e estilhaços
fr=[]; N=8; rs=R_(2); ES=[(rs.rand()*TAU,.6+.6*rs.rand()) for _ in range(14)]
for f in range(N):
    W=H=76; x,y=grade(W,H,37.5,37.5); r=np.hypot(x,y); a=np.arctan2(y,x); u=(f+.5)/N; q=Q(W,H); k=1-u
    for n,l,gi,t in((4,36,.35,3),(4,30,.35,4),(4,22,.35,5),(4,22,.35+TAU/8,3),(4,15,.35+TAU/8,5)):
        b=(a-gi+TAU/n/2)%(TAU/n)-TAU/n/2; L=l*min(1,.55+u*2)*(k**.35); g_=np.abs(np.sin(b))*r; q.p((g_<(3.4 if t==3 else 2.3 if t==4 else 1.3)*k*(1-r/(L+.1)))&(r<L)&(r>L*max(0,u*1.5-.55)),t)
    if f<4: q.luz(np.clip(1-r/(17-3*f),0,1)*1.3,lim=(.08,.24,.4,.55,.7))
    R0=8+26*u**.6; q.p(np.abs(r-R0)<2.6*k**1.6+.3,3,220,k*1.4); q.p(np.abs(r-R0)<1.2*k**1.6,5,255,k*1.4)
    for z,v in ES: rr=6+31*v*(1-k**2); X,Y=math.cos(z)*rr,math.sin(z)*rr+u*u*9; l=1.9*k**.5; u<.95 and q.p((np.abs(x-X)<l)&(np.abs(y-Y)<l),5 if u<.5 else 4)
    fr.append(q.fim())
salva('faisca',fr,38,38)
x,y=grade(11,11,5,5); r=np.hypot(x,y); a=np.arctan2(y,x)+TAU/4; b=np.abs(((a*5/TAU)%1)-.5)*2; q=Q(11,11); q.p(r<2.6+3.1*b**1.3,2); q.p(r<1.8+2.7*b**1.3,4); q.p(r<1.6,5); salva('estrela',[q.fim()],5,5)
# golpe: corte em meia-lua que passa pelo alvo, com gomos de luz (8 quadros; o jogo gira)
fr=[]; N=7; rs=R_(8); ES=[((rs.rand()-.5)*1.3+(math.pi if k%3==0 else 0),.5+.7*rs.rand()) for k in range(12)]
for f in range(N):
    W=H=84; x,y=grade(W,H,41.5,41.5); u=(f+.6)/N; q=Q(W,H); X=x; Y=y+ (x/30)**2*7-3; ca=-38+82*min(1,.35+u*1.9); ra=-39+84*max(0,u*1.35-.5); m=(X>ra)&(X<ca); pf=np.clip((X-ra)/(ca-ra+.1),0,1); g_=10*np.sin(np.clip((X+38)/76,0,1)*math.pi)**.8*(1-u*.6)*pf**.4
    q.p(m&(np.abs(Y)<g_+1.4),2,225); q.p(m&(np.abs(Y)<g_),3); q.p(m&(np.abs(Y)<g_*.62),4); q.p(m&(np.abs(Y)<g_*.36+.3),5)
    if f<3: r=np.hypot(x,y); q.luz(np.clip(1-r/(15-3*f),0,1)*1.3,lim=(.08,.24,.4,.55,.7))
    for z,v in ES*(f>0): d=8+38*v*u; Xx,Yy=math.cos(z)*d,math.sin(z)*d; l=1.7*(1-u)**.5; q.p((np.abs(x-Xx)<l*1.6)&(np.abs(y-Yy)<l),5 if u<.5 else 4)
    fr.append(q.fim())
salva('golpe',fr,42,42)
# estouro: bola de energia que abre em gomos (morte, explosões)
fr=[]; N=10; rs=R_(6); BO=[(rs.rand()*TAU,rs.rand(),7+8*rs.rand()) for _ in range(13)]
for f in range(N):
    W=H=110; x,y=grade(W,H,54.5,58); u=(f+.6)/N; q=Q(W,H); E=np.zeros((H,W)); r=np.hypot(x,y)
    for z,v,s in BO: d=6+30*v*u**.6; X,Y=math.cos(z)*d,math.sin(z)*d*.85-u*u*20; S=s*(.55+.9*math.sin(min(1,u*1.15)*math.pi)**.7); E=np.maximum(E,np.clip(1-np.hypot(x-X,y-Y)/S,0,1)*(1.25-u*.95))
    bur=max(0,u-.45)*1.9
    for l,t in((.03,1),(.16,2),(.34,3),(.55,4),(.78,5)): q.p(E>l+bur*.18*(t>2),t,255)
    q.v[(q.d<bur*1.05)]=0
    if f<3: q.luz(np.clip(1-r/(40-9*f),0,1)*1.3,lim=(.1,.25,.4,.55,.7))
    R0=14+38*u**.55; q.p(np.abs(r-R0)<3.5*(1-u)**1.7,4,240,1.25*(1-u))
    fr.append(q.fim())
salva('estouro',fr,55,58)
W=max(i.shape[1] for _,i in IM); H=sum(i.shape[0]+2 for _,i in IM); A=np.zeros((H,W,4),np.uint8); y=0
for n,i in IM: A[y:y+i.shape[0],:i.shape[1]]=i; O[n].append(y); y+=i.shape[0]+2
Image.fromarray(A).save('fx_pal.png'); json.dump(O,open('fx_pal.json','w')); print(A.shape,O)
F=Image.new('RGB',(A.shape[1],A.shape[0]),(120,96,64)); I=Image.fromarray(A); F.paste(I,(0,0),I); F.crop((0,O['escudo'][5],min(2900,A.shape[1]),A.shape[0])).save('/tmp/z.png'); F.crop((0,0,800,350)).resize((1600,700),0).save('/tmp/z2.png')
