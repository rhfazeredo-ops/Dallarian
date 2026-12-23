"""Interior das masmorras: python3 masmorra.py dg_<id> [t]. Salas ligadas por corredores; paredes altas atrás e baixas na frente (a câmera vê tudo)."""
import os,sys,json as _j
ID=sys.argv[1]; os.environ['TAM']='2268x1620'; os.environ['LEVE']='1'
from kit import *
random.seed(sum(map(ord,ID))*13); K=ID[3:]; MU=_j.load(open('/home/claude/dallarian/aventura40/mundo.json'))
# piso 4 tons, junta, parede, topo, poça, enfeites
TM=dict(
 minas=dict(p=[(112,84,66),(130,98,74),(148,114,86),(166,130,98)],j=(84,62,54),w=(96,76,72),t=(62,50,56),liso=1,e=['escora','caixa','rocha','tocha','trilho']),tecela=dict(p=[(74,62,80),(88,74,92),(104,88,106),(120,104,120)],j=(52,42,62),w=(70,58,80),t=(44,36,56),liso=1,e=['teia','ovo','ossos','tocha','rocha']),
 templo=dict(p=[(72,98,88),(86,114,98),(102,132,112),(120,150,128)],j=(48,70,68),w=(76,104,98),t=(44,64,68),ag=[(40,96,92),(56,122,112),(96,164,146)],e=['coluna','junco','tocha','vaso']),abadia=dict(p=[(96,92,112),(112,108,128),(130,126,146),(148,146,164)],j=(68,64,84),w=(98,92,116),t=(58,52,76),e=['banco','vela','tumulo','coluna','tocha']),
 forja=dict(p=[(82,62,70),(98,74,80),(114,88,92),(130,104,104)],j=(56,42,52),w=(90,64,70),t=(52,38,48),ag=[(255,206,84),(255,146,44),(236,84,34)],e=['bigorna','tocha','corrente','rocha']),inverno=dict(p=[(158,186,214),(180,206,230),(204,226,242),(226,242,252)],j=(122,152,190),w=(140,176,214),t=(96,130,178),e=['cristal','coluna','tocha','neve']),
 tumba=dict(p=[(190,152,98),(208,172,116),(224,190,134),(238,208,154)],j=(150,114,74),w=(198,160,106),t=(136,102,72),e=['estatua','vaso','coluna','tocha']),coral=dict(p=[(82,126,146),(98,146,162),(118,166,178),(140,188,194)],j=(58,96,122),w=(80,120,150),t=(50,80,114),ag=[(40,110,150),(60,146,180),(110,200,210)],e=['coral','coral','coluna','tocha']),
 colmeia=dict(p=[(92,70,110),(108,84,128),(126,100,146),(146,120,166)],j=(66,48,84),w=(94,66,110),t=(58,40,76),liso=1,e=['cogu','cogu','ovo','tocha']),santuario=dict(p=[(112,104,158),(130,122,178),(150,144,198),(174,170,216)],j=(80,72,124),w=(116,104,168),t=(74,62,122),e=['cristal','cristal','coluna','tocha']),
 necropole=dict(p=[(142,130,116),(160,148,132),(178,168,150),(196,188,170)],j=(108,96,90),w=(136,122,114),t=(84,72,78),e=['ossos','tumulo','vela','tocha']),cidadela=dict(p=[(92,104,148),(108,122,168),(128,144,190),(152,170,212)],j=(64,74,116),w=(98,112,164),t=(58,66,112),e=['estatua','coluna','cristal','tocha']),
 covil=dict(p=[(96,52,60),(114,62,68),(134,76,76),(154,92,86)],j=(66,34,46),w=(104,52,60),t=(56,28,42),ag=[(255,206,84),(255,146,44),(236,84,34)],liso=1,e=['ovo','ossos','rocha','tocha']))[K]
m=random.choice((-1,1)); SALAS=[(-14*m,-17.5,4.6,3.6),(1*m,-16.5,6.2,4.4),(1*m,-4,6.6,4.6),(14.2*m,-6,4.4,6.0),(-13.6*m,-1.5,4.8,6.2),(0,12.8,10.5,6.4)]
def corr(a,b,vert=0):   # corredor em L
    (x0,y0,_,_),(x1,y1,_,_)=SALAS[a],SALAS[b]; w=1.7
    return [((x0+x1)/2,y0,abs(x1-x0)/2+w,w),(x1,(y0+y1)/2,w,abs(y1-y0)/2+w)] if not vert else [(x0,(y0+y1)/2,w,abs(y1-y0)/2+w),((x0+x1)/2,y1,abs(x1-x0)/2+w,w)]
RET=SALAS+corr(0,1)+corr(1,2)+corr(2,3)+corr(2,4)+[(-13.6*m,6,1.7,7),( -9*m,11,5,1.7)]+[(-14*m,-21.5,1.6,3)]
den=lambda x,y,f=0:any(abs(x-a)<w+f and abs(y-b)<h+f for a,b,w,h in RET); borda=lambda x,y:max(min(w-abs(x-a),h-abs(y-b)) for a,b,w,h in RET)
POC=[]
if TM.get('ag'):
    for i in(1,2,5): a,b,w,h=SALAS[i]; [POC.append((a+s*w*.62,b+(h*.45 if i==5 else 0),1.5,1.0)) for s in((-1,1) if i==5 else (random.choice((-1,1)),))]
ag=lambda x,y:max([1-math.hypot((x-a)/w,(y-b)/h)+fbm(x,y,.8,4)*.3 for a,b,w,h in POC] or [-9])
PI_=TM['p']; TAP=(150,44,52) if K in('abadia','tumba','cidadela','covil','necropole') else None
def f(x,y,r):
    if not den(x,y,.1): return TM['t'],0
    w=ag(x,y)
    if w>0: q=fbm(x,y*1.4,1.1,8); return TM['ag'][0 if q<0 else 2 if q>.34 else 1],-.3
    if w>-.16: return TM['j'],0
    n=fbm(x,y,.4)*.7+fbm(x,y,1.6,5)*.3
    if TAP and abs(x)<1.1 and 7<y<17: return (TAP if abs(x)<.9 else (226,176,76)),0
    if TM.get('liso'): return PI_[max(0,min(3,int((n+.5)*4)))],.05*fbm(x,y,.6,2)
    j=math.floor(y/1.0); u=x/1.2+(j%2)*.5; h=(math.floor(u)*7919+j*104729)%97
    if y%1.0<.07 or u%1<.06: return TM['j'],0
    return PI_[max(0,min(3,1+(h>40)+(h>85)-(n<-.3)))],0
WM=matr('pw',[tuple(int(v*k) for v in TM['w']) for k in(.86,1,1.14)],1.1); TP=mat('pt',TM['t']); TP2=mat('pt2',tuple(int(v*1.25) for v in TM['t']))
chao(f)
g=1.4; N=int(LX*2/g)+4; M_=int(LY*2/g)+4
for i in range(N):
    for j in range(M_):
        x,y=-LX-1.33+i*g,-LY-1+j*g
        if den(x,y): continue
        viz=[den(x+a*g,y+b*g) for a in(-1,0,1) for b in(-1,0,1)]
        if not any(viz): continue
        sul=den(x,y-g); nor=den(x,y+g); h=2.3 if sul else .55 if nor or not(den(x-g,y) or den(x+g,y) or sul or den(x-g,y-g) or den(x+g,y-g)) else 1.5
        s=Peca(); s.cx(x,y,h/2,g+.02,g+.02,h,WM).cx(x,y,h+.05,g+.06,g+.06,.12,TP2 if h>1 else TP)
        if sul and not TM.get('liso'): s.cx(x,y-g/2-.03,.12,g,.08,.24,TP2)
        s.fecha('muro',y-g/2,['r',x-g/2,y-g/2,x+g/2,y+g/2])
LON_=[mat('band',(150,44,52)),mat('teia',(226,226,236)),mat('ovo',(222,214,196))]
def tocha(x,y): braseiro(x,y)
def enf(k,x,y):
    if k=='tocha': braseiro(x,y)
    if k=='rocha': rocha(x,y,rs(.35,.6))
    if k=='escora': s=Peca(); [s.cx(x+l*.7,y,.95,.18,.18,1.9,MAE) for l in(-1,1)]; s.cx(x,y,1.95,1.9,.22,.2,MAD).cil(x,y-.12,1.5,.08,.16,FOGO,.05,7).fecha('escora',y-.1,['c',x-.7,y,.14]); COL.append(['c',x+.7,y,.14]); BR.append((x,y,1.5,'l'))
    if k=='caixa': s=Peca(); caixote(s,x,y); caixote(s,x+.5,y+.1,.45); barril(s,x-.55,y); s.fecha('caixas',y-.25,['r',x-.8,y-.25,x+.75,y+.3])
    if k=='trilho': s=Peca().cx(x,y,.42,.9,.6,.5,FER).cx(x,y,.7,.7,.45,.12,OURO if 'OURO' in globals() else PALHA); [s.cil(x+a,y+b,.0,.12,.24,TRO,.12,8) for a in(-.3,.3) for b in(-.3,.3)]; s.fecha('vagao',y-.3,['r',x-.5,y-.35,x+.5,y+.35])
    if k=='teia': s=Peca(); [s.linha([(x,y,.04),(x+math.cos(a)*1.3,y+math.sin(a)*1.1,.04)],.018,LON_[1],4) for a in[q*.785 for q in range(8)]]; [s.linha([(x+math.cos(a)*r,y+math.sin(a)*r*.85,.04) for a in[q*.785 for q in range(9)]],.014,LON_[1],4) for r in(.45,.8,1.15)]; s.fecha('teia')
    if k=='ovo': s=Peca(); [s.pedra(x+a,y+b,.2,(.17,.17,.24),LON_[2],.04) for a,b in((-.25,0),(.22,.08),(0,-.2))]; s.fecha('ovos',y-.3,['c',x,y,.4])
    if k=='ossos': costelas(x,y-.6,.55) if random.random()<.4 else [Peca().pedra(x,y,.13,(.15,.17,.14),LON_[2],.04).linha([(x-.4,y-.2,.05),(x-.05,y-.32,.05)],.04,LON_[2]).linha([(x+.2,y+.1,.05),(x+.5,y+.24,.05)],.04,LON_[2]).fecha('ossos')]
    if k=='coluna': coluna(x,y,rs(1.6,2.6))
    if k=='vaso': s=Peca(); [s.cil(x+a,y+b,0,.1,.18,PALHA,.18,10).cil(x+a,y+b,.18,.18,.2,PALHA,.09,10) for a,b in((0,0),(.4,.12))]; s.fecha('vasos',y-.2,['r',x-.2,y-.2,x+.6,y+.3])
    if k=='junco': junco(x,y)
    if k=='tumulo': tumulo(x,y,0)
    if k=='vela': s=Peca(); [s.cil(x+a,y+b,0,.05,h,PAR,.045,8).cil(x+a,y+b,h,.035,.09,FOGO,0,6) for a,b,h in((0,0,.35),(.16,.05,.22),(-.12,.08,.28))]; s.fecha('velas',y-.1,['c',x,y,.15]); BR.append((x,y,.4,'l'))
    if k=='banco': Peca().cx(x,y,.25,1.4,.26,.06,MAD).cx(x,y-.14,.42,1.4,.06,.36,MAD).cx(x-.6,y,.14,.06,.24,.28,MAE).cx(x+.6,y,.14,.06,.24,.28,MAE).fecha('banco',y-.16,['r',x-.7,y-.16,x+.7,y+.14])
    if k=='bigorna': Peca().cil(x,y,0,.24,.44,TRO,.24,10).cx(x,y,.54,.62,.24,.16,FER).cx(x,y,.45,.3,.2,.1,FER).fecha('bigorna',y-.2,['c',x,y,.28])
    if k=='corrente': Peca().cx(x,y,.3,.9,.6,.6,PED).cx(x,y,.63,.74,.46,.06,FOGO).fecha('braseira',y-.3,['r',x-.45,y-.3,x+.45,y+.3]); BR.append((x,y,.7,'b'))
    if k=='estatua': Peca().cx(x,y,.3,1.0,.9,.6,PED).cil(x,y,.6,.36,1.5,PED2,.26,10).pedra(x,y,2.3,(.28,.28,.3),PED2,.06).cx(x,y-.38,1.4,.1,.1,1.6,FER).fecha('estatua',y-.45,['r',x-.5,y-.5,x+.5,y+.5])
    if k=='cristal': cristal(x,y,rs(.7,1.1),random.choice(CRIS))
    if k=='coral': coral(x,y,rs(.8,1.2),random.choice(COR))
    if k=='cogu': gcogu(x,y,rs(.7,1.1),random.choice(CHAP))
    if k=='neve': s=Peca(); s.pedra(x,y,.05,(.7,.5,.16),PAR,.1); s.fecha('neve')
OC=[]; LIVRE=lambda n,x,y:n!=5 or not(abs(x)<3.6 and y>14.2 or abs(x)<2.2)
for n,(a,b,w,h) in enumerate(SALAS):
    for l in(-1,1): enf('tocha',a+l*(w-.9),b+h-.9); OC.append((a+l*(w-.9),b+h-.9))
    for _ in range(4 if n else 2) if n!=5 else range(9):
        for _t in range(60):
            x,y=a+rs(-w+.9,w-.9),b+rs(-h+.9,h-1); q=min(w-abs(x-a),h-abs(y-b))
            if q<2.0 and LIVRE(n,x,y) and ag(x,y)<-.6 and sum(den(x+c*2.4,y+d*2.4) for c,d in((1,0),(-1,0),(0,1),(0,-1)))<4 and all(math.hypot(x-u,y-v)>2.3 for u,v in OC) and not any(abs(x-c[0])<2.4 and abs(y-c[1])<2.4 for c in RET[6:]): OC.append((x,y)); enf(random.choice([e for e in TM['e'] if e!='tocha']),x,y); break
if K!='minas': altar(0,17.2)
anda=lambda x,y:borda(x,y)>.12 and den(x,y) and ag(x,y)<-.05
e=(-14*m,-21.2); AG=[(rs(a-w,a+w),rs(b-h,b+h),-.3) for a,b,w,h in POC for _ in range(14)]
viv=[(255,150,50),(236,92,98),(250,214,96),(108,200,226)]+(TM.get('ag') or [])
fecha(ID,anda,viv,(e[0],e[1]+1.2),n=56,agua=AG,entradas={'*':[PX_(e[0]),PY_(e[1]+1.2),4]},saidas=[saida(e[0]-1.6,-LY-2,e[0]+1.6,e[1]-.2,'@volta')],nome=ID,sub='',dg=1,
 salas=[[PX_(a),PY_(b),round(w*54),round(h*54*.643)] for a,b,w,h in SALAS],cor='#%02x%02x%02x'%TM['t'],tipoagua='lava' if K in('forja','covil') else 'rio')
