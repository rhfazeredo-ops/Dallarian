from luz import *
SX=((0,0),(1,0))
def asa(f,fogo=False,esc=.82,base=V(.075,.17,1.25),amp=11.,deit=0.,rec=.17):
    """asa esquerda da imagem (x+): plano x-z, recuada para tras. f 0..1 no laco. Tres camadas de penas mais o osso."""
    w=TAU*f; m=L(); fl=math.sin(w); at=math.sin(w-.9); at2=math.sin(w-1.7)
    # osso no plano local (u para fora, v para cima)
    J=[V(0,0),V(.20,.38),V(.50,.64),V(.77,.67),V(.93,.54)]; N=V(0,-1,0)
    P3=lambda u,v,n=0:V(u,-n,v)
    prim=[]   # angulo da pena medido do "para fora"; comprimento
    n1,n2=8,6
    def ponto(t):   # ao longo do osso 0..1
        q=t*4; i=min(int(q),3); return J[i]*(1-q+i)+J[i+1]*(q-i)
    def camada(n,t0,t1,a0,a1,l0,l1,la0,la1,rec,k,esp,o,al,pf):
        for i in range(n):
            u=i/(n-1); b=ponto(t0+(t1-t0)*u); an=math.radians(a0+(a1-a0)*u**.85+3.5*at2*u); co=(l0+(l1-l0)*math.sin(u*math.pi*.5)**1.3); la=la0+(la1-la0)*u; d=P3(math.cos(an),math.sin(an)); off=o*(1 if i%2 else .7)
            if fogo:
                fz=w+i*2.4; m.junta(lam(P3(b[0],b[1],off),d,N,co*(1+.05*math.sin(fz)),la*1.12,esp,CHAMA,k,-.34,al,curva=-.10*co,onda=.045*co,fase=fz))
                if i%2==0 and co>.35: d2=P3(math.cos(an-.28),math.sin(an-.28)); m.junta(lam(P3(b[0],b[1],off*.6)+d*co*.42,d2,N,co*.42*(1+.12*math.sin(fz+1)),la*.55,esp,CHAMA,(k[0]-.2,k[1]-.1),-.25,al,curva=.05*co,onda=.05*co,fase=fz+2))
            else: m.junta(lam(P3(b[0],b[1],off),d,N,co,la,esp,pf,k,-.36,al,curva=-.07*co,tomba=-.05*co))
    A=(1,.55) if not fogo else (1,.5)
    camada(11,.03,1.,-99,42,.84,1.0,.20,.215,0,(.74,.26) if not fogo else (.70,.05),.12,.0,A,PENA)
    for s in(1,-1):
        camada(8,.05,.97,-95,40,.54,.62,.19,.20,0,(.90,.46) if not fogo else (.90,.38),.13,.034*s,(1,.9),PENA)
        camada(6,.08,.92,-88,42,.30,.34,.17,.18,0,(1.0,.74) if not fogo else (1.0,.62),.15,.060*s,(1,1),PENA)
    m.junta(tub([P3(*(ponto(t))) for t in(0,.12,.25,.5,.75,.92,1.)],[(.040,.062),(.048,.074),(.052,.078),(.048,.074),(.042,.066),(.032,.05),(.012,.012)],6,[.35,.5,.62,.72,.72,.62,.5] if not fogo else [.3,.45,.6,.7,.7,.55,.35],up=V(0,-1,0)))
    P=[]   # batida: sobe/desce em volta do ombro, ponta atrasada; recuo para tras
    for p in m.P:
        r=max(p[0],0); a=math.radians(amp*(fl*.55+at*.45*min(r,1.3)))+math.radians(deit); c,s=math.cos(a),math.sin(a); x,z=p[0]*c-p[2]*s,p[0]*s+p[2]*c; y=p[1]+rec*r+.08*r*r*(1+.45*at)*.8; P.append(V(x,y,z)*esc+base)
    m.P=P; return m
def par(f,**k): a=asa(f,**k); return L().junta(a).junta(a.esp())
if __name__=='__main__':
    for nome,fo,R in(('asas_sol',0,OURO),('asas_fenix',1,FOGO)):
        if len(sys.argv)>1 and sys.argv[1] not in(nome,'t'): continue
        M=[[par(i/6,fogo=fo,rec=(.17,.27,.46,.27)[d%4]) for i in range(6)] for d in range(8)]; folha(nome,M,[45*d for d in range(8)],R,24 if 't' in sys.argv else 40,ao=.30,dist=.07,luz=.16,frente=.14,so={(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(0,3),(0,5)} if 't' in sys.argv else None)
