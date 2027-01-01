from corpo import *; from anim import *; import leva,ve,time
t=time.time(); out={}
for n in('ORC','HOMEM','MULHER'):
    B=globals()[n]; g=Gente(B,cache=n); g.nu(lambda C:['pele']*len(C)); g.fecha(); g.sombra(24); r=Rig(B)
    L=[r.pose('Jog_Fwd_Loop',i).mat() for i in range(24)]; P=[r.pose('Idle_Loop',i*5).mat() for i in range(12)]; T=[{b:np.eye(4) for b in ORD}]
    os_=list(ORD); print(leva.malha(g,{'pele':(232,110,70)},os_,f'/tmp/{n}.h3'),leva.poses(dict(parado=(P,10,1),correr=(L,24,1),t=(T,1,0)),os_,f'/tmp/{n}.p3'))
    K=dict(el=8); ve.folha({'a':f'/tmp/{n}.h3'},f'/tmp/{n}.p3',[[dict(sp='a',cl='t',g=a,el=5) for a in(0,35,90,180)],[dict(sp='a',cl='parado',g=45*d) for d in(0,1,2,4)],[dict(sp='a',cl='correr',f=f,g=90) for f in(0,5,11,17)]],f'/tmp/c_{n}.png'); print(time.time()-t)
from PIL import Image
I=[Image.open(f'/tmp/c_{n}.png') for n in('ORC','HOMEM','MULHER')]; W=Image.new('RGB',(I[0].width*3//2,I[0].height//2)); [W.paste(i.resize((i.width//2,i.height//2),1),(j*i.width//2,0)) for j,i in enumerate(I)]; W.save('/tmp/hh.png')
