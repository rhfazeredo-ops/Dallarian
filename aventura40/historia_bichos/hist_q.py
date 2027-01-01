def olhar(n1,cab,pc,manso):
    if manso==0:
        olhos(n1,cab*.6,-cab*.78,cab*.26,max(.021,cab*.23)); [C(n1+V3(s*cab*.2,-cab*1.0,cab*.4),n1+V3(s*cab*.95,-cab*.55,cab*.66),cab*.17,cab*.1,'crina' if 'crina' in CR else 'pelo',6) for s in(-1,1)]
    if manso==1:   # loba: olho âmbar meio fechado, sobrancelha caída para fora
        for s in(-1,1):
            e=n1+V3(s*cab*.50,-cab*.84,cab*.22); E(e,(cab*.24,cab*.22,cab*.24),'olho'); E(e+V3(s*cab*.03,-cab*.13,-cab*.02),(cab*.12,cab*.10,cab*.15),'pupila')
            E(e+V3(0,.006,cab*.15),(cab*.25,cab*.23,cab*.13),pc,(0,s*.35,0)); E(n1+V3(s*cab*.40,-cab*.90,cab*.56),(cab*.15,cab*.12,cab*.09),'claro',(0,s*.5,0))
    if manso==2:   # guaxinim: máscara preta, faixa clara em cima, olho redondo
        for s in(-1,1):
            E(n1+V3(s*cab*.56,-cab*.66,cab*.10),(cab*.52,cab*.42,cab*.34),'mascara',(0,s*.42,0)); E(n1+V3(s*cab*.95,-cab*.20,-cab*.12),(cab*.24,cab*.42,cab*.24),'mascara')
            C(n1+V3(s*cab*.14,-cab*.98,cab*.46),n1+V3(s*cab*.98,-cab*.42,cab*.42),cab*.15,cab*.12,'claro',6)
            e=n1+V3(s*cab*.46,-cab*.98,cab*.14); E(e,(cab*.17,cab*.15,cab*.18),'olho'); E(e+V3(0,-cab*.10,0),(cab*.09,cab*.08,cab*.12),'mascara')
        C(n1+V3(0,-cab*.95,cab*.55),n1+V3(0,-cab*1.30,-cab*.02),cab*.15,cab*.12,'mascara',6)
def coto(o,W,tp,f,mo):   # braço curto, pelo fechado na ponta e cicatriz clara: nada de sangue
    bal=.03*S(TAU*f+.9) if mo=='corre' else 0; p=o+V3(.022,-.026+bal,-.072) if mo!='morre' else o+V3(.085,-.05,-.02)
    C(o,p,W*.64,W*.46,'pelo',9); E(p,(W*.47,W*.47,W*.42),'pelo'); E(p+(p-o).normalized()*W*.26,(W*.37,W*.37,W*.25),'cica')
def loba3_():
    k=dict(W=.118,cab=.104,foc=.14,fw=.047,pelos=.6,dente=0,manso=1,falta=1,amp_=.17)
    return Q(k,pelo=(158,166,184),claro=(226,230,238),crina=(112,120,144),pata=(134,142,162),olho=(214,160,78),pupila=(52,38,40),cica=(198,184,176))
def torno(c,a,prof,m,n=8,giro_=0):   # peça torneada facetada: prof=[(raio,altura)] ao longo do eixo a
    a=a.normalized(); X=V3(1,0,0); Y=a.cross(X).normalized(); V=[]; 
    for r,h in prof: V+=[c+a*h+(X*Co(k*TAU/n+giro_)+Y*S(k*TAU/n+giro_))*r for k in range(n)]
    F(V,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)]+[tuple((len(prof)-1)*n+k for k in range(n))],m)
def panela(c,a,z=1.0):   # boca em c, fundo para onde a aponta
    a=a.normalized(); g=TAU/16; X=V3(1,0,0); Y=a.cross(X).normalized()
    torno(c,a,[(.112*z,.0),(.120*z,.030*z),(.116*z,.085*z),(.088*z,.124*z),(.05*z,.130*z)],'ferro',8,g); torno(c,a,[(.103*z,.004),(.100*z,.07*z),(.05*z,.10*z)],'fundo',8,g)
    torno(c,a,[(.104*z,-.006),(.128*z,-.008),(.130*z,.016*z),(.112*z,.022*z)],'ferro2',8,g)
    for s in(-1,1): P=[c+a*.045*z+X*s*.112*z-Y*.034*z,c+a*.05*z+X*s*.158*z-Y*.026*z,c+a*.05*z+X*s*.158*z+Y*.026*z,c+a*.045*z+X*s*.112*z+Y*.034*z]; tubo(P,[.0125*z]*4,'ferro2',6)
def guaxinim_():
    k=dict(H=.185,L=.225,W=.098,pesc=(0,-.085,.065),cab=.092,foc=.062,fw=.030,orelha=None,rabo=None,dente=0,crina=0,tp=.030,manso=2,garupa=1.12,corcova=.5)
    fn=Q(k,pelo=(134,134,146),claro=(232,230,226),crina=(92,92,106),mascara=(38,36,46),pata=(52,48,58),olho=(255,240,200),ferro=(66,70,84),ferro2=(104,110,128),fundo=(34,34,42))
    def g(f,mo):
        fn(f,mo); n1,cab=Q_['n1'],Q_['cab']; mt=mo=='morre'; q=Q_['rabo']; w=.05*S(f*TAU) if mo in('corre','para') else 0
        for s in(-1,1): a=n1+V3(s*cab*.74,.0,cab*.42); E(a+V3(s*.014,0,.012),(cab*.38,cab*.18,cab*.40),'pelo',(0,s*.6,0)); E(a+V3(s*.016,-.014,.012),(cab*.25,cab*.13,cab*.27),'mascara',(0,s*.6,0))
        [tufo(n1+V3(s*cab*.70,-cab*.22+j*.03,-cab*.30-j*.02),(s*1,.75,-.45),cab*.62,cab*.34,'claro' if j==0 else 'pelo') for s in(-1,1) for j in(0,1)]
        # rabo grosso, anéis pretos
        cai=-.10 if mt else -.055 if mo=='para' else 0; P=[q+V3(w*u*u*1.5,-.035+.36*u,-.02+(.02+.085*u)*u*1.3+cai*min(1,u*1.6)) for u in[j/9 for j in range(10)]]; R_=[.040,.054,.062,.066,.067,.066,.062,.054,.042,.006]
        for j in range(9): tubo(P[j:j+2],R_[j:j+2],'mascara' if j%2 or j==8 else 'pelo',9)
        if mt: panela(V3(.27,-.30,.135),V3(.10,.05,-1),1.0); return
        pu=.014*abs(S(f*TAU+.5)) if mo=='corre' else [0,.02,.0,.006][f] if mo=='bate' else 0; ba=.08*S(f*TAU+1.1) if mo=='corre' else 0
        panela(n1+V3(0,.012,cab*.60+pu),V3(ba*.6,.62+ba*.5,.86),1.0)
    return g
