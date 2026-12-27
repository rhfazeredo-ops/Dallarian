# objetos dos segredos: garrafa, caixa, laje, flor, monte -> seg.png, seg_i.json
import os,sys; os.environ['TAM']='1080x540'; os.environ['LEVE']='1'; sys.argv=['seg_arte.py']
from kit import *
import numpy as np
random.seed(5); chao(lambda x,y,r:((190,20,190),0)); COL.clear()
OURO=mat('sgO',(236,182,76)); VD=mat('sgV',(70,150,130)); ROL=mat('sgR',(176,124,78)); PAP=mat('sgP',(240,228,196)); TE=matr('mr_terra9',[(92,62,44),(118,82,56),(142,102,70)],3,tipo='liso'); LJ=matr('mr_laje9',[(120,122,134),(146,148,160),(172,174,184)],2.5,tipo='pedra'); GR=mat('sgG',(84,142,66)); AZ=mat('sgA',(116,150,250)); AZ2=mat('sgA2',(214,226,255))
s=Peca(); s.linha([(-6.25,0,.17),(-5.75,-.02,.2)],.16,VD,8); s.linha([(-5.78,-.02,.2),(-5.5,-.03,.24)],.075,VD,8); s.linha([(-5.5,-.03,.24),(-5.4,-.03,.25)],.085,ROL,8); s.linha([(-6.12,-.05,.24),(-5.85,-.07,.27)],.1,PAP,6); s.fecha('garrafa',-.2)
def tampa(X,L,r,y0,z0,m,n=10):
    v=[(X+l*L/2,y0-r*math.cos(t/n*math.pi),z0+r*.8*math.sin(t/n*math.pi)) for l in(-1,1) for t in range(n+1)]; s.add(v,[(t,t+1,n+2+t,n+1+t) for t in range(n)]+[tuple(range(n,-1,-1)),tuple(range(n+1,2*n+2))],m)
s=Peca().cx(-3,0,.19,.86,.52,.38,MAD); tampa(-3,.9,.29,0,.39,MAE); [s.cx(-3+l*.3,0,.2,.09,.56,.4,OURO) for l in(-1,1)]; [tampa(-3+l*.3,.1,.32,0,.38,OURO) for l in(-1,1)]; s.cx(-3,-.02,.385,.92,.58,.05,OURO).cx(-3,-.3,.36,.2,.08,.2,OURO).cx(-3,-.345,.35,.06,.03,.09,mat('sgK',(40,30,44))); s.fecha('caixa',-.25)
s=Peca().cx(0,0,.09,1.0,.18,.62,LJ,rx=.12); s.linha([(-.25,-.3,.24),(0,-.05,.27),(.22,-.28,.24)],.025,mat('sgE',(58,54,72)),5); s.fecha('laje',-.35)
s=Peca(); s.linha([(3,0,0),(3.03,0,.3),(3,-.02,.56)],.045,GR,6)
for a in range(5): b=a*TAU/5+TAU/4; s.linha([(3+math.cos(b)*.08,-.05,.62+math.sin(b)*.08),(3+math.cos(b)*.27,-.06,.62+math.sin(b)*.27)],.1,AZ,8)
s.linha([(3,-.05,.62),(3,-.2,.62)],.085,AZ2,8); [s.linha([(3,0,.03),(3+l*.18,-.05,.22),(3+l*.34,-.1,.12)],.05,GR,5) for l in(-1,1)]; s.fecha('flor',-.15)
def monte(cx,cy,R,H,m):
    n=20; P=[(math.cos(i/6*math.pi/2),math.sin(i/6*math.pi/2)) for i in range(6)]; v=[(cx+R*r*math.cos(t*TAU/n)*(1+.07*math.sin(t*2.1)),cy+R*.75*r*math.sin(t*TAU/n),H*h) for r,h in P for t in range(n)]+[(cx,cy,H)]; e=len(v)-1
    s.add(v,[(q*n+t,q*n+(t+1)%n,(q+1)*n+(t+1)%n,(q+1)*n+t) for q in range(5) for t in range(n)]+[(5*n+t,5*n+(t+1)%n,e) for t in range(n)],m)
s=Peca(); monte(6,0,.56,.36,TE); monte(6.5,-.16,.18,.12,TE); monte(5.45,-.14,.15,.1,TE); s.linha([(6.0,.02,.3),(6.12,.04,.72)],.05,MAE,6).linha([(6.02,.0,.74),(6.24,.05,.69)],.055,MAD,6); s.fecha('monte',-.4)
fecha('seg',lambda x,y:1,[(214,226,255),(116,150,250),(240,228,196)],(0,-3),n=90)
j=json.load(open('seg.json')); F=Image.open('seg_frente.png'); O={}; X=0; ims=[]
for p in j['pecas']:
    sx,sy,x,y,w,h,by,nm=p; cxp={'garrafa':-5.8,'caixa':-3,'laje':0,'flor':3,'monte':6}.get(nm)
    if cxp is None: print('?',nm); continue
    im=np.array(F.crop((sx,sy,sx+w,sy+h)).convert('RGBA')).astype(int); im[(im[...,0]>im[...,1]*1.7)&(im[...,2]>im[...,1]*1.7),3]=0; ims.append(Image.fromarray(im.astype('uint8'))); O[nm]=[X,w,h,round(PX_(cxp)-x),round(PY_(0)-y)]; X+=w+2
W=Image.new('RGBA',(X,max(i.height for i in ims))); X=0
for i in ims: W.paste(i,(X,0)); X+=i.width+2
W.save('seg.png'); json.dump(O,open('seg_i.json','w')); print(O); W.resize((W.width*4,W.height*4),0).save('/tmp/z.png')
