import os,sys; os.environ['TAM']='1080x540'; sys.argv=['soltos.py']
from kit import *
random.seed(2); chao(lambda x,y,r:((90,120,80),0)); COL.clear()
anjo(-7,0); porta_dg(-2,0,None,CRIS[0])
OURO=mat('ouro9',(236,182,76)); ESC=mat('esc9',(30,24,36))
def bau(x,ab):
    s=Peca().cx(x,0,.26,1.0,.6,.52,MAD); [s.cx(x+l*.46,0,.27,.1,.64,.56,OURO) for l in(-1,1)]
    if ab: s.cx(x,.3,.72,1.0,.12,.5,MAD,rx=-.3).cx(x,0,.53,.84,.46,.05,ESC).cx(x,.0,.56,.7,.34,.1,OURO)
    else: s.cx(x,0,.62,1.04,.64,.2,MAE).cx(x,-.33,.5,.18,.05,.2,OURO)
    s.fecha('bau%d'%ab,-.3)
bau(2,0); bau(4,1)
s=Peca().cx(6.2,0,.5,.12,.12,1.0,MAE).cx(6.2,-.08,.95,1.0,.07,.5,MAD).cx(6.2,-.13,.95,.12,.03,.3,VERM[1]); s.fecha('placa',-.1)
fecha('soltos',lambda x,y:1,[(255,150,50)],(0,-3),n=50)
j=json.load(open('soltos.json')); F=Image.open('soltos_frente.png'); O={}; X=0; ims=[]
for p in j['pecas']:
    sx,sy,x,y,w,h,by,nm=p; ims.append(F.crop((sx,sy,sx+w,sy+h))); cxp={'anjo':-7,'porta_dg':-2,'bau0':2,'bau1':4,'placa':6.2}.get(nm)
    if cxp is None: print('?',nm); continue
    O[nm]=[X,w,h,round(PX_(cxp)-x),round(PY_(0)-y)]; X+=w+2
W=Image.new('RGBA',(X,max(i.height for i in ims))); X=0
for i in ims: W.paste(i,(X,0)); X+=i.width+2
W.save('soltos.png'); json.dump(O,open('soltos_i.json','w')); print(O)
