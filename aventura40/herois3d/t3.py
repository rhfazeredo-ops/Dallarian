from anim import *; import leva,ve,heroi; import sys
B=ORC; r=Rig(B); ACS=sys.argv[1].split(','); C={}
def q(ac,f,maos=1):
    r.ex={}; r.pose(ac,f); r.arma('arma','r'); R,c=r.ex['arma']
    if maos==2: r.mao('l',c-R[:,2]*.20,R[:,2]); 
    m=r.mat(); [m.setdefault(b,m['pelvis' if b[:2] in('sa','ta') else 'head' if b[:3] in('cab','tra') else 'spine_03']) for b in heroi.OSSOS]; return m
L=[]
for ac in ACS: n=len(MOV[ac]); C[ac]=([q(ac,f,int(sys.argv[2])) for f in range(n)],24,0); L.append([dict(sp='a',cl=ac,f=f,g=45,k=75) for f in np.linspace(0,n-1,12)])
leva.poses(C,heroi.OSSOS,'/tmp/t3.p3'); ve.folha({'a':'modelos/thr0.h3'},'/tmp/t3.p3',L,'/tmp/t3.png',170)
