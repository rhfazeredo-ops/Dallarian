"""Sons de combate do jogo, feitos do zero por camadas (nada de terceiros) -> aventura/jogo/audio/sfx.ogg + sons_i.js (início e duração de cada um). python3 sons.py"""
import numpy as np, json, subprocess, os
from scipy.signal import butter,sosfilt,fftconvolve
SR=32000; R=np.random.default_rng(7); S={}
T=lambda d: np.arange(int(d*SR))/SR
ru=lambda d: R.standard_normal(int(d*SR))
ex=lambda d,k: np.exp(-T(d)*k)
def filt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'highpass',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,min(hi,SR*.48),'lowpass',fs=SR,output='sos'),x)
    return x
def varre(x,fs,q=1.6):   # passa-banda que anda: fs = frequência no tempo (array)
    lo=bd=0.; o=np.empty(len(x)); f=2*np.sin(np.pi*np.minimum(fs,SR*.16)/SR); dq=1/q
    for i in range(len(x)): lo+=f[i]*bd; hi=x[i]-lo-dq*bd; bd+=f[i]*hi; o[i]=bd
    return o
def curva(d,pts): t=T(d); return np.interp(t,[p[0]*d for p in pts],[p[1] for p in pts])
def soma(*L):   # (sinal, atraso, ganho)
    n=max(int(a*SR)+len(x) for x,a,_ in L); o=np.zeros(n)
    for x,a,g in L: i=int(a*SR); o[i:i+len(x)]+=x*g
    return o
nz=lambda x: x/(np.abs(x).max()+1e-9)
def eco(x,d=.35,g=.22,hi=5200): h=filt(ru(d),200,hi)*ex(d,6.5/d); h/=np.sqrt((h**2).sum()); return soma((x,0,1),(fftconvolve(x,h),.012,g))
def vento(d,f0,f1,pico=.5,q=1.5,ar=.5):   # arma cortando o ar
    f=curva(d,[(0,f0),(pico,f1),(1,f0*.7)]); e=curva(d,[(0,0),(pico*.55,.25),(pico,1),(pico+.18,.35),(1,0)])**1.4; return nz(varre(ru(d),f,q)*e+ar*filt(ru(d),2500)*e**2*.35)
def baque(d=.22,f0=170,f1=48,k=16,clique=.5): t=T(d); fi=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*38))/SR; return nz(np.tanh(1.8*np.sin(fi))*np.exp(-t*k)+clique*filt(ru(d),300,3800)*np.exp(-t*110))
def carne(k=1.): d=.16; g=sum(filt(ru(d),500*k*c,1900*k*c)*np.exp(-np.maximum(0,T(d)-a)*75)*(T(d)>=a) for a,c in((0,1),(.012,1.5),(.027,.8))); return nz(g)
def metal(f,d=.5,k=9,n=9,s=1.): t=T(d); return nz(sum(np.sin(2*np.pi*f*r*t+R.uniform(0,6))*np.exp(-t*k*(1+.32*i))/(1+.35*i) for i,r in enumerate((1,1.52,2.31,2.76,3.54,4.2,5.1,6.3,7.7)[:n]))+.5*s*filt(ru(d),3000)*np.exp(-t*90))
def cacos(d=.45,n=14,lo=2200,hi=8200,k=34):
    o=np.zeros(int(d*SR))
    for _ in range(n): a=R.beta(1,2.6)*d*.75; f=np.exp(R.uniform(np.log(lo),np.log(hi))); i=int(a*SR); t=np.arange(len(o)-i)/SR; o[i:]+=(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.47*t))*np.exp(-t*k*R.uniform(.6,1.5))*R.uniform(.3,1)
    return nz(o)
def estalos(d,n,k=420,lo=900):
    o=np.zeros(int(d*SR))
    for _ in range(n): i=int(R.uniform(0,.92)*len(o)); m=min(len(o)-i,900); o[i:i+m]+=R.standard_normal(m)*np.exp(-np.arange(m)/SR*k)*R.uniform(.2,1)**2
    return nz(filt(o,lo))
def fogo(d,sobe=.15,f=900): e=curva(d,[(0,0),(sobe,1),(.5,.55),(1,0)]); m=1+.45*nz(filt(ru(d),None,22)); return nz(varre(ru(d),curva(d,[(0,f*.4),(sobe,f),(1,f*.35)]),.9)*e*m+.35*filt(ru(d),None,180)*e*3+.4*estalos(d,int(60*d))*e)
def raio(d,agudo=1.): t=T(d); g=np.repeat(R.random(len(t)//90+1)>.45,90)[:len(t)]*1.; z=np.sign(np.sin(2*np.pi*np.cumsum(110+80*np.repeat(R.random(len(t)//260+1),260)[:len(t)])/SR)); return nz((filt(ru(d),1400*agudo)*g+.6*filt(z,700)*g)*np.exp(-t*(3.2/d))+.9*filt(ru(d),None,260)*np.exp(-t*(4/d))*2.4)
def sino(f,d=.7,k=6): t=T(d); return nz(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k*c) for r,a,c in((1,1,1),(2,.55,1.4),(2.99,.3,2),(4.1,.2,3),(5.43,.12,4)))*np.minimum(1,t/.004))
def coro(f,d=.8): t=T(d); e=curva(d,[(0,0),(.18,1),(.6,.7),(1,0)]); return nz(sum(np.sin(2*np.pi*f*r*(1+c)*t+2.2*np.sin(2*np.pi*5*t+p)*.4)*a for r,a in((1,1),(1.5,.6),(2,.5),(3,.2)) for c,p in((-.004,0),(.003,2),(.007,4)))*e+1.2*filt(ru(d),3500,9000)*e*.5)
def arcano(d,f0,f1): t=T(d); f=curva(d,[(0,f0),(.35,f1),(1,f1*1.12)]); fi=2*np.pi*np.cumsum(f)/SR; e=curva(d,[(0,0),(.05,1),(.35,.6),(1,0)]); return nz(sum(np.sin(fi*r+(2.6*e)*np.sin(fi*r*1.41))*a for r,a in((1,1),(1.01,.8),(2.02,.35)))*e*(.75+.25*np.sin(2*np.pi*19*t)))
def corda(f,d=.35,b=.985,br=.5):   # corda ou madeira tocada
    n=int(SR/f); L=filt(ru(.2),None,3000+5000*br)[:n]; o=np.empty(int(d*SR)); L=list(L); p=0
    for i in range(len(o)): o[i]=L[p]; q=(p+1)%n; L[p]=b*.5*(L[p]+L[q]); p=q
    return nz(o)
def folhas(d,n=26): e=curva(d,[(0,0),(.25,1),(1,0)]); return nz(estalos(d,n,240,2600)*e+.35*filt(ru(d),3800,9500)*e*(.6+.4*np.sin(2*np.pi*17*T(d))))
def rosnado(d,f=72,g=1.): t=T(d); j=nz(filt(ru(d),None,40)); f_=curva(d,[(0,f*.8),(.3,f*1.25),(1,f*.7)])*(1+.12*j); s=2*((np.cumsum(f_)/SR)%1)-1; s=s*(.55+.45*np.sign(np.sin(2*np.pi*np.cumsum(f_/3)/SR)))+.35*ru(d); e=curva(d,[(0,0),(.14,1),(.6,.8),(1,0)]); return nz(np.tanh(2.2*(varre(s,np.full(len(t),520*g),4)+.8*varre(s,np.full(len(t),1150*g),5)+.6*filt(s,None,260)))*e)
def sombra(d,f=70): t=T(d); e=curva(d,[(0,0),(.55,1),(.75,.8),(1,0)]); s=sum(2*((f*c*t)%1)-1 for c in(1,1.006,.994,1.5,2.01)); return nz(varre(s,curva(d,[(0,250),(.6,900),(1,300)]),3)*e+.6*varre(ru(d),curva(d,[(0,2600),(.6,900),(1,500)]),3)*e)
def boom(d=.8,f0=120,f1=30): t=T(d); return nz(baque(d,f0,f1,5.5,.7)+.75*filt(ru(d),None,420)*np.exp(-t*7)*3+.3*estalos(d,16,160,250)*np.exp(-t*4))
def fala(n,x,db=0,g=1.):   # apara, nivela pelo volume sentido e guarda
    x=filt(np.asarray(x),35); a=np.abs(x)>np.abs(x).max()*.004; x=x[max(0,int(np.argmax(a))-20):len(x)-int(np.argmax(a[::-1]))]; m=int(.35*len(x)); x[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**1.5   # termina sempre macio
    w=int(.05*SR); r=np.sqrt(np.convolve(filt(x,180)**2,np.ones(w)/w,'same').max()); x=x*(.24*10**(db/20)/max(r,1e-6)); S[n]=np.tanh(x*1.05)/1.05*.95
# ---- armas no ar
for i in range(3):
    v=1+.08*(i-1)
    fala(f'martelo{i}',soma((vento(.34,150*v,620*v,.5,1.2,.15),0,1),(filt(ru(.34),None,160)*curva(.34,[(0,0),(.5,1),(1,0)]),0,1.4)),-3)
    fala(f'espada{i}',soma((vento(.26,700*v,3000*v,.42,2.2,.7),0,1),(metal(2350*v,.3,16,6,0),.08,.1)),-5)
    fala(f'machado{i}',soma((vento(.36,110*v,480*v,.5,1.3,.2),0,1),(vento(.3,500*v,1700*v,.5,2),.03,.35)),-2)
    fala(f'garras{i}',soma(*[(vento(.15,900*v*c,3400*v*c,.4,2.6,.6),a,g) for a,c,g in((0,1,.8),(.035,1.12,1),(.07,.95,.8))]),-5)
    fala(f'arco{i}',soma((corda(118*v,.22,.93,.9),0,1),(baque(.1,240,110,34,.8),0,.6),(vento(.2,2400*v,5200*v,.22,3,.5),.02,.5)),-4)
# ---- acertos: baque + carne + a marca de cada arma
    fala(f'h_martelo{i}',eco(soma((baque(.26,190*v,46,13,.7),0,1),(carne(.7*v),.0,.7),(metal(310*v,.35,14,6),0,.28)),.2,.12),1)
    fala(f'h_espada{i}',soma((carne(1.5*v),0,1),(vento(.12,3800*v,1500*v,.12,2.5),0,.8),(baque(.14,210*v,70,24,.3),0,.75),(metal(2900*v,.22,24,5),0,.12)),-1)
    fala(f'h_machado{i}',eco(soma((baque(.3,150*v,38,11,.8),0,1),(carne(.9*v),0,.9),(estalos(.16,9,130,400),.01,.4),(metal(520*v,.25,18,5),0,.18)),.2,.12),1.5)
    fala(f'h_garras{i}',soma(*[(carne(1.9*v*c),a,.8) for a,c in((0,1),(.03,1.2),(.058,.9))],(baque(.12,230,80,26,.3),0,.6)),-1)
    fala(f'h_arco{i}',soma((baque(.13,320*v,95,28,1),0,1),(carne(1.2*v),.004,.6),(corda(205*v,.18,.9,.6),.008,.3)),-1)
    fala(f'h_fogo{i}',soma((fogo(.32,.06,1300*v),0,1),(baque(.18,160,50,18,.5),0,.8)),-1)
    fala(f'h_gelo{i}',soma((cacos(.34,13,2000*v,7600*v,40),0,.8),(baque(.14,260,85,26,1),0,.8),(carne(2.2*v),0,.4)),-2)
    fala(f'h_raio{i}',soma((raio(.24,1.2),0,1),(baque(.14,190,60,22,.6),0,.7)),-2)
    fala(f'h_arcano{i}',soma((arcano(.26,1300*v,420*v),0,.6),(baque(.16,230,70,22,.7),0,.9),(cacos(.2,5,1500,4200,50),0,.25)),-2)
    fala(f'h_luz{i}',soma((sino(1046*v,.4,11),0,.5),(baque(.16,220,72,22,.7),0,.9),(filt(ru(.14),2600)*ex(.14,36),0,.5)),-2)
    fala(f'h_folha{i}',soma((corda(185*v,.2,.93,.5),0,.8),(folhas(.22,14),0,.6),(baque(.14,200,74,24,.5),0,.8)),-2)
    fala(f'h_sombra{i}',soma((baque(.24,130*v,40,15,.6),0,1),(sombra(.3,88*v)[::-1].copy(),0,.6)),-1)
# ---- golpe básico à distância
    fala(f't_fogo{i}',soma((fogo(.34,.12,1100*v),0,1),(vento(.26,300*v,1100*v,.35,1.4),0,.6)),-6)
    fala(f't_gelo{i}',soma((vento(.26,1500*v,4600*v,.3,3,.8),0,.8),(cacos(.26,7,3000*v,8800*v,44),0,.45)),-7)
    fala(f't_arcano{i}',soma((arcano(.3,480*v,1050*v),0,.7),(vento(.24,900,2600,.35,2),0,.5)),-7)
    fala(f't_luz{i}',soma((sino(784*v,.42,9),0,.55),(sino(1175*v,.4,10),.03,.35),(vento(.24,1400,3600,.3,2),0,.5)),-7)
    fala(f't_folha{i}',soma((corda(147*v,.24,.95,.4),0,.8),(vento(.24,700*v,2300*v,.35,2),0,.6),(folhas(.24,12),0,.45)),-6)
    fala(f't_sombra{i}',soma((sombra(.36,82*v),0,1),(vento(.3,240,900,.4,1.6),0,.5)),-5)
# ---- magias: começo (c_), estouro (b_) e brilho afinado (n_, em dó 523 Hz)
E=dict(fogo=(fogo(.75,.3,1000),soma((boom(.8,130,34),0,1),(fogo(.8,.05,1500),0,.9))),
 gelo=(soma((vento(.6,900,4200,.45,2.4,.8),0,.8),(cacos(.6,16,2600,9000,26),0,.5)),soma((boom(.55,170,45),0,.7),(cacos(.75,34,1500,8000,20),0,.9),(filt(ru(.3),1800)*ex(.3,18),0,.6))),
 raio=(soma((raio(.5,1.4),0,.8),(vento(.5,400,2400,.5,2),0,.5)),soma((raio(.8,.8),0,1),(boom(.9,110,30),.01,.9))),
 arcano=(soma((arcano(.65,260,900),0,.8),(vento(.6,600,3000,.55,2.2),0,.4)),soma((boom(.6,180,42),0,.8),(arcano(.6,1500,240),0,.6),(cacos(.4,9,1400,5200,30),.02,.25))),
 luz=(soma((coro(392,.8),0,.7),(sino(784,.7,6),.05,.35)),soma((boom(.65,150,42),0,.75),(sino(523,.9,5),0,.5),(sino(784,.9,5),.02,.35),(filt(ru(.35),2400)*ex(.35,13),0,.5))),
 folha=(soma((folhas(.6,46),0,.8),(corda(98,.5,.985,.3),0,.7),(vento(.5,300,1400,.5,1.6),0,.4)),soma((boom(.6,140,42),0,.8),(estalos(.5,26,110,300),0,.7),(folhas(.6,40),.03,.45))),
 sombra=(sombra(.85,62),soma((boom(.85,105,28),0,1),(sombra(.8,56)[::-1].copy(),0,.7))),
 fera=(rosnado(.6,78,1.1),soma((boom(.45,150,44),0,.6),(rosnado(.7,64,.9),0,1))),
 guerra=(soma((vento(.45,140,700,.5,1.3,.2),0,1),(rosnado(.45,92,1.25),0,.35)),soma((boom(.9,135,32),0,1),(estalos(.6,30,90,220),0,.6),(metal(240,.6,8,7),0,.18))),
 metal=(soma((vento(.45,400,2400,.5,2,.5),0,.9),(metal(1650,.5,8,7,.2),.12,.22)),soma((boom(.5,170,46),0,.8),(metal(420,.8,6,8),0,.45),(carne(1.1),0,.5))),
 vento=(vento(.5,250,1500,.5,1.4,.6),soma((boom(.5,150,46),0,.7),(vento(.5,300,2200,.2,1.5),0,.7))))
for k,(c,b) in E.items(): fala('c_'+k,eco(c,.45,.2),-5); fala('b_'+k,eco(b,.6,.22),2)
N=dict(fogo=soma((corda(523,.5,.992,.8),0,.8),(fogo(.35,.1,1800),0,.25)),gelo=soma((sino(1046,.7,7),0,.7),(sino(1572,.6,9),0,.25),(cacos(.3,4,3500,8000,40),0,.12)),raio=soma((metal(523,.4,10,5,.2),0,.7),(raio(.18,1.6),0,.3)),arcano=soma((arcano(.5,523,523),0,.5),(sino(1046,.5,8),0,.4)),luz=soma((sino(523,.9,4.5),0,.7),(coro(523,.7),0,.3)),folha=soma((corda(523,.7,.996,.35),0,.9),(folhas(.25,8),0,.12)),sombra=soma((metal(261,.8,5,4,0),0,.6),(sombra(.5,130),0,.25)),guerra=soma((corda(261,.5,.99,.9),0,.7),(baque(.2,170,60,18),0,.6)),metal=metal(523,.6,7,6,.2)); N['fera']=N['folha']; N['vento']=N['luz']
for k,x in N.items(): fala('n_'+k,eco(x,.6,.25),-8)
# ---- resto do combate
for i in range(3):
    v=1+.1*(i-1); fala(f'dor{i}',soma((baque(.2,180*v,58,17,.7),0,1),(carne(.8*v),0,.7),(metal(430*v,.18,26,5),0,.2)),-1); fala(f'morte{i}',eco(soma((baque(.3,120*v,38,12,.4),.05,1),(vento(.4,900*v,260,.15,1.3,.4),0,.6),(folhas(.35,16),.06,.2)),.3,.18),-4)
    fala(f'ar{i}',vento(.24,350*v,1500*v,.35,1.4,.4),-9)
fala('critico',eco(soma((baque(.3,230,48,12,1),0,1),(metal(1250,.5,9,8),0,.35),(vento(.16,4200,1600,.1,2),0,.6)),.35,.2),2.5)
fala('escudo',eco(soma((metal(700,.5,8,7),0,.6),(baque(.16,260,90,22),0,.6)),.3,.2),-3)
fala('ronco',eco(rosnado(1.0,54,.75),.5,.25),0); fala('pancada',eco(boom(.9,115,28),.6,.25),2.5); fala('orbe',soma((sombra(.34,110),0,.7),(vento(.28,700,2000,.3,2),0,.6)),-8)
# ---- junta
o=[np.zeros(1600)]; p=1600; I={}
for n,x in S.items(): I[n]=[round(p/SR,4),round(len(x)/SR,3)]; o+=[x,np.zeros(1280)]; p+=len(x)+1280
W=np.concatenate(o); print(len(S),'sons',round(len(W)/SR,1),'s pico',np.abs(W).max()); (W*32767).astype('<i2').tofile('/tmp/som/t.raw')
D='/home/claude/dallarian/aventura/jogo/audio/'; os.makedirs(D,exist_ok=True); subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar {SR} -ac 1 -i /tmp/som/t.raw -c:a libvorbis -q:a 5 {D}sfx.ogg',shell=True,check=True); open('/home/claude/mundo40/sons_i.js','w').write('const SFX_I='+json.dumps(I,separators=(',',':'))+';\n')
