# Estábulos (um estilo por povo). Gera estabulos.png + estabulos_i.json {nome:[x,w,h,ax,ay]}: ax,ay = meio da frente, no chão
import os,sys; os.environ['TAM']='1080x980'; sys.argv=['estabulos.py']
from kit import *
import modelos4 as M4
random.seed(5); chao(lambda x,y,r:((90,120,80),0)); COL.clear()
OURO=mat('ouro9',(236,182,76)); ESC=mat('esc9',(34,26,36)); AGUA=mat('agua9',(96,176,214)); LUA_=mat('lua9',(170,220,255)); DOU=[mat('dou%d'%i,c) for i,c in enumerate(((226,166,62),(240,192,86),(206,140,52)))]
TL=dict(hum=AZ,gel=[mat('tg%d'%i,c) for i,c in enumerate(((232,242,254),(216,230,248),(250,252,255),(84,96,128)))],sol=[mat('ts%d'%i,c) for i,c in enumerate(((226,76,56),(204,62,50),(240,98,70)))],lua=[mat('tl%d'%i,c) for i,c in enumerate(((98,82,184),(82,68,160),(118,100,204)))],orc=[mat('to%d'%i,c) for i,c in enumerate(((150,46,40),(98,70,48),(120,84,54)))],des=[mat('td%d'%i,c) for i,c in enumerate(((232,214,176),(196,92,58)))])
BAR=M3('barro9',(214,178,122),(230,198,142),(240,214,162),1.4); COU=M3('couro9',(98,66,46),(122,84,56),(142,100,66),2)
def ferradura(s,x,y,z,e,m):
    p=[(x+math.sin(a)*.3*e,y,z-math.cos(a)*.34*e*-1) for a in[-2.5+k*.5 for k in range(11)]]; s.linha(p,.07*e,m,6); [s.cx(q[0],q[1]-.05*e,q[2],.05*e,.05*e,.05*e,ESC) for q in p[1::2]]
def estab(X,Y,t):
    W,D,h=4.3,2.3,2.05; yf=Y-D/2; yb=Y+D/2; par=dict(hum=PAR,sol=PAR,lua=PAR,orc=COU,des=BAR,gel=MAD)[t]; pos=MAE if t!='des' else MAD; tel=TL[t]; s=Peca(); rf=dict(hum=OURO,sol=OURO,lua=LUA_,orc=OSSO,des=OURO,gel=OURO)[t]
    s.cx(X,Y,.06,W+.25,D+.2,.12,PED2 if t in('hum','sol','lua') else COU if t=='orc' else BAR).cx(X,Y,.13,W-.1,D-.1,.04,PALHA)
    s.cx(X,yb-.06,h/2,W,.12,h,MAD if t!='des' else BAR); [s.cx(X+a*(W/2-.06),Y,h/2,.12,D,h,par) for a in(-1,1)]; [s.cx(X+a*(W/2-.02),Y,h*.5,.18,D,.12,pos) for a in(-1,1)]
    # baias: três vãos, dois com meia porta e um de feno
    for k in(-1,0,1,2): x=X-W/2+.08+(k+1)*(W-.16)/3; s.cx(x,yf+.06,h/2,.18,.18,h,pos); 0<=k<=1 and s.cx(x,Y,.6,.1,D-.2,1.1,MAD)
    vao=(W-.16)/3
    for k in(0,1):
        x=X-W/2+.08+(k+.5)*vao; s.cx(x,yf,.5,vao-.2,.1,.78,MAD); [s.cx(x,yf-.06,z,vao-.2,.06,.1,pos) for z in(.18,.84)]; s.linha([(x-vao/2+.14,yf-.07,.2),(x+vao/2-.14,yf-.07,.82)],.045,pos); s.cx(x,yb-.35,.55,vao-.35,.35,.3,pos); [s.pedra(x+rs(-.35,.35),yb-.35,.74,(.2,.16,.12),PALHA,.3,1) for _ in range(5)]
    x=X+W/2-.08-vao/2; [s.cx(x+a,Y+b,z,.62,.6,.42,PALHA,rz=c) for a,b,z,c in((-.28,.55,.35,0),(.34,.5,.35,.1),(.02,.52,.78,.05))]; [s.pedra(x+rs(-.4,.4),Y+rs(-.5,.1),.18,(.2,.18,.12),PALHA,.4,1) for _ in range(7)]
    s.linha([(x-.35,yf+.5,.15),(x-.1,yf+.9,1.5)],.035,TRO)
    s.cx(X,yf,h,W+.12,.2,.2,pos)
    # telhado
    if t=='des':   # terraço de barro e toldo listrado
        s.cx(X,Y,h+.18,W+.2,D+.16,.2,BAR).cx(X,Y+.02,h+.29,W-.1,D-.14,.04,COU); [s.cx(X+a*W/2,Y+b*D/2,h+.42,.28,.28,.44,BAR) for a in(-1,1) for b in(-1,1)]; n=10
        for k in range(n): w=(W+.3)/n; a=X-(W+.3)/2+k*w; s.add([(a,yf-.02,h+.1),(a+w,yf-.02,h+.1),(a+w,yf-.62,h-.24),(a,yf-.62,h-.24)],[(0,1,2,3)],tel[k%2]).add([(a,yf-.62,h-.24),(a+w,yf-.62,h-.24),(a+w/2,yf-.63,h-.46)],[(0,1,2)],tel[k%2])
        [s.linha([(X+a*(W/2+.1),yf-.6,0),(X+a*(W/2+.1),yf-.6,h-.22)],.05,MAE) for a in(-1,1)]; s.cx(X,yf-.05,h+.55,1.0,.12,.72,MAD).cx(X,yf-.05,h+.93,1.12,.16,.1,MAE); fz=(yf-.13,h+.55)
    else:
        a=.62; of=.3; H=(D/2+of)*math.tan(a); nf=5; nt=11; cs=(D/2+of)/math.cos(a); z0=h+.1; [s.tri(X+q*(W/2-.06),Y,z0,D,.12,(D/2)*math.tan(a),par,math.pi/2) for q in(-1,1)]
        for lado in(-1,1):
            for i in range(nf):
                q=(i+.5)/nf; y=Y+lado*(D/2+of)*(1-q); z=z0-of*math.tan(a)+q*H+.08; w=(W+.6)/nt
                for j in range(nt): Peca().cx(X-(W+.6)/2+(j+.5)*w,y,z+rs(0,.03),w,cs/nf*1.14,.09,random.choice(tel),rx=-lado*a-lado*.07)
        with M4.quieto(int(abs(X*7+Y))): M4.telhado(s,X,Y,z0,W,D,a,tel,of,.3,.27)
        zr=z0+(D/2)*math.tan(a)+.15; s.cx(X,Y,zr,W+.7,.22,.16,OURO if t in('sol','lua') else MAE)
        if t=='orc': [s.linha([(X+q*(W/2+.3),Y,zr),(X+q*(W/2+.65),Y,zr+.35),(X+q*(W/2+.6),Y,zr+.85)],.09,OSSO) for q in(-1,1)]; [s.linha([(X+q*(W/2-.1),yf-.05,h-.1),(X+q*(W/2+.12),yf-.35,h+.15),(X+q*(W/2+.06),yf-.5,h+.6)],.07,OSSO) for q in(-1,1)]
        elif t=='hum': s.cx(X+W*.3,Y,zr+.25,.5,.5,.4,MAD).cil(X+W*.3,Y,zr+.42,.46,.4,AZ[0],0,8); s.linha([(X+W*.3,Y,zr+.8),(X+W*.3,Y,zr+1.1)],.03,FER)
        else: [s.cil(X+q*(W/2+.3),Y,zr,.1,.5,OURO,.01,6) for q in(-1,1)]
        # frontão com a ferradura
        zf=h+.62; s.add([(X-.72,yf-.32,h-.02),(X+.72,yf-.32,h-.02),(X+.72,yf-.32,h+.55),(X,yf-.32,h+1.12),(X-.72,yf-.32,h+.55)],[(0,1,2,3,4)],MAD if t!='orc' else COU); [s.linha([(X+q*.8,yf-.34,h+.5),(X,yf-.34,h+1.16)],.07,rf if t!='hum' else MAE) for q in(-1,1)]; [s.linha([(X+q*.72,yf-.33,h-.04),(X+q*.72,yf-.33,h+.56)],.05,MAE) for q in(-1,1)]; s.linha([(X-.74,yf-.33,h),(X+.74,yf-.33,h)],.05,MAE)
        for q in(-1,1): s.add([(X+q*.72,yf-.32,h+.55),(X,yf-.32,h+1.12),(X,yf+.75,h+1.12),(X+q*.72,yf+.35,h+.55)],[(0,1,2,3)],tel[0])
        fz=(yf-.4,h+.47)
    ferradura(s,X,fz[0],fz[1],.95,rf)
    # cocho com água, fardo e lampião
    x=X+W/2-.75; s.cx(x,yf-.42,.22,1.1,.44,.36,MAD).cx(x,yf-.42,.4,.94,.3,.06,AGUA); [s.cx(x+q*.5,yf-.42,.2,.1,.5,.42,pos) for q in(-1,1)]
    for q in(-1,1): X2=X+q*(W/2-.08); s.cx(X2,yf-.12,1.5,.2,.2,.3,VID).cx(X2,yf-.12,1.68,.28,.28,.07,FER)
    if t=='orc': caveira_=s.pedra(X-W/2+.1,yf-.2,.25,(.2,.2,.18),OSSO,.1,2)
    s.fecha('est_'+t,yf)
P=[(-6.4,3.4,'hum'),(0,3.4,'sol'),(6.4,3.4,'lua'),(-4,-3.2,'orc'),(3,-3.2,'des'),(0,-10.2,'gel')]
for x,y,t in P: estab(x,y,t)
fecha('estabulos',lambda x,y:1,[(255,150,50)],(0,-3),n=50)
j=json.load(open('estabulos.json')); F=Image.open('estabulos_frente.png'); O={}; X=0; ims=[]
for p in j['pecas']:
    sx,sy,x,y,w,h,by,nm=p; c=[q for q in P if 'est_'+q[2]==nm][0]; ims.append(F.crop((sx,sy,sx+w,sy+h))); O[nm]=[X,w,h,round(PX_(c[0])-x),round(PY_(c[1]-1.15)-y)]; X+=w+2
W=Image.new('RGBA',(X,max(i.height for i in ims))); X=0
for i in ims: W.paste(i,(X,0)); X+=i.width+2
W.save('estabulos.png'); json.dump(O,open('estabulos_i.json','w')); print(O,W.size)
