from cabeca import *; from anim import *; import leva,ve
os_=list(ORD); I=[]
for n,R,F in(('ORC','orc',0),('HOMEM','humano',0),('ELFA','elfo',1)):
    B=globals()[n]; g=Gente(B,cache=n); g.nu(lambda C:['pele']*len(C)); c=Cara(g,R,F); c.pele(); c.olhos(); c.sobrancelha(); c.orelhas()
    if R=='orc': c.presas()
    mao(g,'l','aberta'); mao(g,'r','punho'); g.fecha(); g.sombra(24); r=Rig(B); P=[r.pose('Idle_Loop',i*5).mat() for i in range(12)]; T=[{b:np.eye(4) for b in ORD}]
    pe={'orc':(214,60,40),'humano':(232,176,132),'elfo':(240,206,176)}[R]; co={'pele':pe,'pele2':tuple(int(x*.75) for x in pe),'labio':tuple(int(x*.8) for x in pe),'olho':(245,242,235),'iris':(60,140,90),'pupila':(20,18,24),'cilio':(40,26,28),'cabelo':(90,50,30),'osso':(240,230,200)}
    print(n,leva.malha(g,co,os_,f'/tmp/{n}.h3')); leva.poses(dict(parado=(P,10,1),t=(T,1,0)),os_,f'/tmp/{n}.p3'); hz=r.J['head'][2]
    ve.folha({'a':f'/tmp/{n}.h3'},f'/tmp/{n}.p3',[[dict(sp='a',cl='t',g=a,el=3,k=950,ay=.5+ (hz+.10)*950*math.cos(rad(3))/360) for a in(0,35,90)]+[dict(sp='a',cl='t',g=a,el=5,k=170,ay=.95) for a in(0,90)]+[dict(sp='a',cl='parado',g=45,el=40,k=170)]],f'/tmp/c_{n}.png'); I.append(f'/tmp/c_{n}.png')
from PIL import Image
I=[Image.open(f) for f in I]; W=Image.new('RGB',(I[0].width,I[0].height*3)); [W.paste(i,(0,j*i.height)) for j,i in enumerate(I)]; W.save('/tmp/hh.png')
