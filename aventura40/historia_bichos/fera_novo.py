# Modelos melhorados dos monstros (23/dez/2026). Lido pelo fera.py antes do CAT: mesmas cores (nomes) e mesmo encaixe, anatomia nova.
def lp(a,b,t): return a+(b-a)*t
def tubo(P_,R_,m,n=9,junta=1):   # tubo que segue os pontos, com raio em cada um
    for i in range(len(P_)-1): C(P_[i],P_[i+1],R_[i],R_[i+1],m,n); junta and i and E(P_[i],(R_[i],)*3,m)
def tufo(p,d,c,r,m,n=5): C(p,Vector(p)+Vector(d).normalized()*c,r,.003,m,n)
def lasca(p,d,c,r,m,n=5):   # cristal: corpo e ponta
    p=Vector(p); d=Vector(d).normalized(); C(p,p+d*c*.62,r*.72,r,m,n); C(p+d*c*.62,p+d*c,r,.003,m,n)
Q_={}
def quad(f,mo,H=.36,L=.4,W=.13,pesc=(0,-.16,.16),cab=.1,foc=.16,fw=.05,orelha='ponta',rabo='peludo',juba=0,asas=None,bico=0,casco=0,aberto=0,chifre=None,garupa=1.0,dente=1,sela=0,voa=0,crina=1,placas=0,tp=.05,ta=1.0,manchas=0,pelos=0,corcova=0,listras=0,vela=0,manso=0,falta=None,amp_=.23):
    b=av=ab=0; mt=mo=='morre'
    if mo=='corre': b=.035*S(f*TAU*2)+.012; ab=.04*S(f*TAU+.6)
    if mo=='bate': av=AV[f]; ab=[.03,.1,-.03,0][f]
    if mt: b=-H+W*.85
    pa=mo=='para'
    if pa: ab=[0,-.012,-.03,-.012][int(f*4)%4]
    y0=-av*.6; flex=.035*S(f*TAU) if mo=='corre' else [.02,.05,-.04,0][f] if mo=='bate' else 0
    # corpo: garupa, lombo, peito, barriga
    G_=V3(0,L*.46+y0,H+b-flex*.6); P_=V3(0,-L*.32+y0,H+.03+b+flex*.4); Mz=V3(0,.05+y0,H+.02+b+flex)
    E(G_,(W*.98*garupa,L*.42,W*1.02*garupa),'pelo'); E(P_,(W*1.08,L*.44,W*1.22),'pelo'); E(Mz,(W*.9,L*.5,W*.92),'pelo'); E(P_+V3(0,-L*.16,-W*.32),(W*.82,L*.3,W*.85),'claro'); E(Mz+V3(0,0,-W*.42),(W*.68,L*.62,W*.52),'claro')
    if corcova: E(P_+V3(0,.04,W*.75),(W*.82,L*.4,W*.7*corcova),'pelo')
    # pescoço em dois lances, cabeça
    n0=V3(0,-L*.46+y0,H+W*.42+b+flex*.5); n1=n0+V3(pesc[0],pesc[1]-av*.6,pesc[2]+(ab if not mt else -pesc[2]*.85)); nm=lp(n0,n1,.5)+V3(0,.02,.012)
    tubo([n0+V3(0,.07,-W*.25),nm,n1],[W*.92,W*.72,cab*.82],'pelo',10); E(lp(n0,n1,.35)+V3(0,-W*.3,-W*.3),(W*.52,W*.5,W*.62),'claro')
    if juba: [E(n1+V3(S(a)*cab*1.05,.05+.02*Co(a*3),Co(a)*cab*1.05-.02),(cab*.62,cab*.7,cab*.62),'crina') for a in[q*TAU/8 for q in range(8)]]; E(n0+V3(0,-.02,-.02),(W*1.0,W*.9,W*1.1),'crina')
    pc='cara' if 'cara' in CR else 'pelo'; E(n1,(cab*.98,cab*1.1,cab*.95),pc); s1=n1+V3(0,-cab*.72,-cab*.2); s2=s1+V3(0,-foc,-foc*.24); abre=mo=='bate' and f>=1
    if bico: C(s1+V3(0,.03,.02),s2+V3(0,.02,0),cab*.6,.02,'bico',8); C(s2+V3(0,.03,.01),s2+V3(0,0,-.07),.035,.006,'bico',7)
    else:
        C(s1+V3(0,.01,cab*.1),s2+V3(0,0,fw*.28),cab*.58,fw*.82,pc,10); E(s2+V3(0,0,fw*.28),(fw*.82,)*3,pc); C(s1+V3(0,0,-cab*.16),s2+V3(0,.005,-fw*.22),cab*.52,fw*.8,'claro',10); E(s2+V3(0,.005,-fw*.2),(fw*.84,fw*.8,fw*.62),'claro'); E(s2+V3(0,-fw*.72,fw*.5),(fw*.62,fw*.42,fw*.46),'focinho')
        [E(n1+V3(s*cab*.6,-cab*.35,-cab*.34),(cab*.42,cab*.5,cab*.4),'claro') for s in(-1,1)]
        if abre: q1,q2=s1+V3(0,.03,-cab*.42),s2+V3(0,.045,-cab*.85); C(q1,q2,cab*.42,fw*.62,'claro',8); C(q1+V3(0,-.01,cab*.16),q2+V3(0,-.0,fw*.5),cab*.36,fw*.5,'focinho',8); dente and [tufo(q2+V3(s*fw*.4,.01,fw*.3),(0,0,1),.04*dente,.012*dente,'dente') for s in(-1,1)]
        if dente: [tufo(s2+V3(s*fw*.62,.01,-fw*.35),(s*.1,-.1,-1),.055*dente,.015*dente,'dente') for s in(-1,1)]; abre and [tufo(lp(s1,s2,.6)+V3(s*fw*.8,0,-fw*.5),(0,0,-1),.03*dente,.011,'dente') for s in(-1,1)]
    olhar(n1,cab,pc,manso)
    if orelha=='ponta': [(C(n1+V3(s*cab*.55,.03,cab*.55),n1+V3(s*cab*.86,.05,cab*1.8),cab*.44,.004,'pelo',7),C(n1+V3(s*cab*.56,-.004,cab*.62),n1+V3(s*cab*.82,.022,cab*1.55),cab*.28,.004,'crina',5)) for s in(-1,1)]
    if orelha=='redonda': [(E(n1+V3(s*cab*.72,.03,cab*.78),(cab*.36,cab*.2,cab*.4),'pelo'),E(n1+V3(s*cab*.72,.006,cab*.78),(cab*.22,cab*.14,cab*.25),'crina')) for s in(-1,1)]
    if orelha=='longa': [C(n1+V3(s*cab*.35,.03,cab*.7),n1+V3(s*cab*.6,.1,cab*2.6),cab*.26,cab*.14,'pelo',8) for s in(-1,1)]
    if chifre=='galhada':
        for s in(-1,1):
            a=n1+V3(s*.05,.03,cab*.8); c=a+V3(s*.13,.08,.2); d=c+V3(s*.1,-.02,.2); e=d+V3(-s*.02,-.1,.14); tubo([a,c,d,e],[.028,.024,.018,.005],'chifre',7); [tufo(lp(p,q,t),v,k,.015,'chifre') for p,q,t,v,k in((a,c,.45,(s*.2,-1,.8),.16),(c,d,.05,(s*1,.1,.5),.16),(c,d,.6,(s*.8,.4,.9),.15),(d,e,.1,(s*1,-.1,.8),.13))]
    if chifre=='par': [tubo([n1+V3(s*cab*.45,.03,cab*.6),n1+V3(s*cab*.95,.16,cab*1.05),n1+V3(s*cab*1.2,.28,cab*1.5),n1+V3(s*cab*1.05,.36,cab*2.1)],[cab*.3,cab*.24,cab*.15,.004],'chifre',8) for s in(-1,1)]
    if chifre=='presa': [tubo([s2+V3(s*fw*.9,.02,-.03),s2+V3(s*fw*1.75,-.035,.0),s2+V3(s*fw*1.8,-.07,.085)],[.026,.02,.003],'dente',7) for s in(-1,1)]; E(s2+V3(0,-fw*.75,fw*.1),(fw*.95,fw*.35,fw*.85),'focinho')
    # pelagem: crista nas costas, peito, bochechas, cotovelos
    if crina and not juba:
        nc=9; top=[n1+V3(0,.05,cab*.72),n0+V3(0,.06,W*.78),P_+V3(0,.03,W*1.12+(W*.62*corcova if corcova else 0)),Mz+V3(0,.04,W*.86),G_+V3(0,.02,W*.95)]
        for k in range(nc): u=k/(nc-1)*3.4; i=min(3,int(u)); q=lp(top[i],top[i+1],u-i); g=1-.55*k/nc; [tufo(q+V3(s*W*.2,0,-.012),(s*.35,1.0,.95*g+.1),.115*g+.03,.045*g+.012,'crina') for s in((-1,1) if k<6 else (0,))]
    if pelos:
        for s in(-1,1):
            [tufo(n1+V3(s*cab*.72,-.0+j*.03,-cab*.1-j*.02),(s*1,.9,-.35),cab*1.0*pelos,cab*.3,'claro' if j==0 else 'pelo') for j in(0,1)]
            [tufo(P_+V3(s*W*(.35+.3*j),-L*.36+.05*j,-W*.1-.05*j),(s*.5,-.35+.2*j,-1),.12*pelos,.042,'claro' if j<1 else 'pelo') for j in range(3)]
            tufo(G_+V3(s*W*.75,L*.18,-W*.2),(s*.4,.9,-.7),.11*pelos,.045,'pelo'); tufo(P_+V3(s*W*.85,.12,-W*.3),(s*.5,.9,-.6),.1*pelos,.042,'pelo')
        tufo(P_+V3(0,-L*.42,-W*.2),(0,-.5,-1),.13*pelos,.05,'claro')
    if placas:
        for k in range(10): u=k/9; y=-L*.62+u*L*1.5; z=(W*1.15 if y<0 else W*.95); h=(.055+.075*S(u*math.pi))*placas; q=V3(0,y+y0,H+z+b+flex*(1-abs(y)/L)); F([q+V3(0,-.045,-.02),q+V3(0,.05,-.02),q+V3(0,.055,h)],[(0,1,2)],'crina'); C(q+V3(0,-.03,-.01),q+V3(0,.05,h),.017,.004,'crina',5)
    if vela: [F([V3(0,-L*.55+k*L*.2+y0,H+W*.9+b),V3(0,-L*.55+(k+1)*L*.2+y0,H+W*.9+b),V3(0,-L*.5+(k+1)*L*.2+y0,H+W*.9+.2*S((k+1)/7*math.pi)*vela+b),V3(0,-L*.5+k*L*.2+y0,H+W*.9+.2*S(k/7*math.pi)*vela+b)],[(0,1,2,3)],'crina') for k in range(7)]
    if manchas: [E((S(k*2.4)*W*1.0,-L*.55+k*L*.12+y0,H+W*.62*abs(Co(k*1.7))+.03+b),(.034,.042,.034),'crina') for k in range(8)]
    if listras: [[C((s*W*.35,-L*.45+k*L*.24+y0,H+W*1.02+b),(s*W*1.02,-L*.42+k*L*.24+y0,H+W*.1+b),.028,.006,'crina',5) for s in(-1,1)] for k in range(5)]
    # rabo
    q=G_+V3(0,L*.34,W*.38); w=.06*S(f*TAU) if mo in('corre','para') else 0; cai=-.12 if mt else -.1 if pa else 0
    if rabo=='peludo': pts=[q-V3(0,.06,0),q+V3(w*.3,.08,-.03+cai*.5),q+V3(w*.8,.19,-.05+cai),q+V3(w*1.3,.29,-.01+cai),q+V3(w*1.6,.39,.05+cai)]; tubo(pts,[.045,.07,.09,.066,.004],'pelo',9); C(pts[3],pts[4],.068,.004,'claro',9); [tufo(pts[2]+V3(s*.05,0,-.02),(s*.5,1,-.4),.12,.04,'pelo') for s in(-1,1)]
    if rabo=='fino': tubo([q-V3(0,.05,0),q+V3(w*.5,.12,-.02+cai*.6),q+V3(w,.25,.0+cai),q+V3(w*.4,.36,.1+cai),q+V3(-w*.6,.4,.22+cai)],[.034,.028,.025,.025,.02],'pelo',8); E(q+V3(-w*.6,.4,.23+cai),(.03,.03,.04),'crina')
    if rabo=='leao': m=q+V3(w,.18,.02+cai); C(q-V3(0,.04,0),m,.026,.02,'pelo',7); E(m+V3(0,.05,.05),(.045,.06,.045),'crina')
    if rabo=='curto': tufo(q-V3(0,.02,0),(0,1,.4),.13,.05,'claro'); E(q+V3(0,.02,0),(.045,.05,.05),'pelo')
    if rabo=='cavalo': C(q,q+V3(w,.12,-.08),.05,.06,'crina'); C(q+V3(w,.12,-.08),q+V3(w*2,.16,-.36 if not mt else -.12),.065,.02,'crina')
    if rabo=='lagarto':
        a=q-V3(0,.1,.05); pts=[a]; 
        for k in range(8): a=a+V3(.055*S(f*TAU+k*.8),.115*ta,max(-.05,(.045-a.z+.02)*.4)); pts.append(a)
        rr=[W*.72*(1-k/8.6) for k in range(9)]; tubo(pts,rr,'pelo',9); [C(pts[k]+V3(0,0,rr[k]*.7),pts[k]+V3(0,.055,rr[k]+.06*placas*(1-k/11)),.024,.003,'crina',5) for k in range(1,8)] if placas else 0; [E(lp(pts[k],pts[k+1],.5)-V3(0,0,rr[k]*.4),(rr[k]*.7,.06,rr[k]*.6),'claro') for k in range(3)]
        if 'ponta' in CR: C(a,a+V3(0,.12,.05),.05,.004,'ponta',6)
    if asas:
        fl=(.95 if mo!='bate' else [1.0,1.25,.35,.8][f])+(.18*S(f*TAU) if mo=='corre' else 0); fl=.05 if mt else fl
        for s in(-1,1): asa(0,s,P_+V3(s*W*.7,.06,W*.75),asas[0],('asa','membr'),fl,asas[1]*1.08)
    TI=Matrix()
    if falta is not None:   # manca: sem apoio na frente o corpo cai para o lado que falta e mergulha; quando a pata boa chega, levanta
        w=TAU*(f-.02); fa=.5+.5*S(w) if mo=='corre' else [.55,.25,.9,.6][f] if mo=='bate' else 0 if mt else .42
        TI=Matrix.Translation((0,L*.46,H*.55))@Matrix.Rotation(.20*fa,4,'X')@Matrix.Rotation(.25*fa-.03,4,'Y')@Matrix.Translation((0,-L*.46,-H*.55-.012*fa))
        bpy.context.view_layer.update()
        for o_ in VIV: o_.matrix_local=TI@o_.matrix_local
    Q_.update(n1=n1,G=G_,P=P_,rabo=q,cab=cab)
    for i in range(4):
        s=-1 if i%2==0 else 1; tr=i>=2; o=(G_ if tr else P_)+V3(s*(W*.62+aberto*.35),(L*.12 if tr else -L*.1),-W*.12); ph=(f+([0,.12,.5,.62] if falta is None else [0,0,.40,.64])[i])%1 if mo=='corre' else 0; amp=amp_ if H>.25 or amp_!=.23 else .14; st=Co(ph*TAU)*amp; al=max(0,S(ph*TAU))*.13*(H/.36)
        if mo!='corre': st=al=0
        if mo=='bate' and not tr: st=[.03,.07,-.18,-.08][f]; al=[0,.15 if s<0 else .05,.03,0][f]
        y_=o.y; o=TI@o
        pe=V3(o.x+s*aberto,(L*.6 if tr else -L*.42)+y0*.4+st,.032+al)
        if pa: pe=V3(o.x+s*(aberto+.012),y_+(.035 if tr else -.015),.032)
        if mt: pe=V3(s*(W+.2),y_+(.1 if tr else -.12),.035)
        if i==falta: coto(o,W,tp,f,mo); continue
        if falta is not None and not tr and not mt: pe.x=-.018   # a pata que sobrou pisa no meio, debaixo do peito
        if tr: k,h=lp(o,pe,.4)+V3(s*aberto*.4,-.07 if not pa else -.03,.02+aberto*.6),lp(o,pe,.76)+V3(0,.075 if not pa else .035,.015); rr=(W*.78,W*.5,W*.3,tp*.68)
        else: k,h=lp(o,pe,.45)+V3(s*aberto*.45,.05 if not pa else .012,.01+aberto*.6),lp(o,pe,.82)+V3(0,-.008,0); rr=(W*.62,W*.42,W*.31,tp*.72)
        C(o,k,rr[0],rr[1],'pelo',9); E(k,(rr[1],)*3,'pelo'); C(k,h,rr[1],rr[2],'pelo' if not casco else 'pata',8); E(h,(rr[2],)*3,'pata'); C(h,pe,rr[2],rr[3],'pata',8); mp='casco' if casco else 'garra' if 'garra' in CR else 'pata'; E(pe+V3(0,-.018,0),(tp*.95,tp*1.15,.034),mp)
        if not casco: [E(pe+V3(j*tp*.6,-tp*1.05,-.004),(tp*.4,tp*.5,.026),mp) for j in(-1,0,1)]; H>.2 and [tufo(pe+V3(j*tp*.6,-tp*1.4,0),(0,-1,-.3),.03,.01,'dente') for j in(-1,0,1)]
    if mt and aberto:   # bicho rasteiro caído: tomba de lado
        bpy.context.view_layer.update(); TB=Matrix.Translation((0,0,.17))@Matrix.Rotation(1.85,4,'Y')@Matrix.Translation((0,0,-W*.85))
        for o in VIV: o.matrix_local=TB@o.matrix_local
def asa(o,s,ba,tipo,m,abre,t=1.0):
    f=lambda u,w,k=0:V3(ba[0]+s*(u*Co(abre)-k*S(abre)),ba[1]+w,ba[2]+u*S(abre)+k*Co(abre))
    A,c,p=f(0,0),f(.36*t,-.12*t,.05),f(.62*t,-.02*t,.09); D=[f(1.08*t,.12*t,.0),f(.96*t,.38*t,-.03),f(.7*t,.5*t,-.05),f(.42*t,.52*t,-.05)]; raiz=f(.04*t,.4*t,-.02); V=[A,c,p,*D,raiz]
    vao=[lp(D[i],D[i+1],.5)+(p-lp(D[i],D[i+1],.5))*.2 for i in range(3)]+[lp(D[3],raiz,.5)+(c-lp(D[3],raiz,.5))*.2]; V+=vao   # borda recortada entre os dedos
    F(V,[(2,3,8),(2,8,4),(2,4,9),(2,9,5),(2,5,10),(2,10,6),(2,6,11,1),(1,11,7,0)],m[1]); C(A,c,.042*t,.034*t,m[0],8); E(c,(.036*t,)*3,m[0]); C(c,p,.034*t,.026*t,m[0],8); [C(p,d,.02*t,.004,m[0],6) for d in D]; tufo(p,(0,-1,.6),.07*t,.016,'chifre' if 'chifre' in CR else m[0])
def inseto(f,mo,t='aranha'):
    ca=mo=='corre'; b=(.018*S(f*TAU*2) if ca else 0); av=AV[f] if mo=='bate' else 0; H=dict(aranha=.27,escorpiao=.17,besouro=.21,caranguejo=.21)[t]; mt=mo=='morre'
    if mt: H*=.45
    y0=-av*.7; np_=dict(aranha=4,escorpiao=4,besouro=3,caranguejo=4)[t]; O_=lambda x,y,z:V3(x,y+y0,H+z+b)
    if t=='aranha':
        E(O_(0,.27,.1),(.215,.27,.2),'pelo'); C(O_(0,.5,.04),O_(0,.6,.0),.06,.01,'pata',7); E(O_(0,-.04,.03),(.135,.15,.105),'pelo'); E(O_(0,-.17,.02),(.1,.09,.085),'pata')
        [E(O_(x,y,z),(r,r*1.1,.03),'marca') for x,y,z,r in((0,.2,.285,.045),(0,.33,.29,.055),(0,.43,.235,.035))]; [C(O_(s*.02,.2+.115*k,.29-.02*k),O_(s*.15,.14+.13*k,.21-.02*k),.022,.007,'marca',5) for s in(-1,1) for k in range(3)]
        for k in range(14): a=k*2.4; r=.45+.5*(k/14); d=V3(S(a)*r,.35+.3*Co(a),.5+.5*Co(a*1.3)); tufo(O_(S(a)*.17*r,.27+Co(a)*.2,.1+.17*abs(Co(a*1.3))),d,.075,.016,'pelo',4)
        [E(O_(s*x,-.245+dy,z),(r,r*.8,r),'olho') for s in(-1,1) for x,z,r,dy in((.032,.055,.025,0),(.075,.075,.017,.03),(.03,.1,.014,.03),(.082,.035,.012,.02))]
        for s in(-1,1): m=.03 if mo=='bate' and f in(1,2) else 0; tubo([O_(s*.05,-.22,.0),O_(s*(.075+m),-.3,-.03),O_(s*(.045+m),-.33,-.14)],[.036,.03,.003],'dente',7); tubo([O_(s*.09,-.18,.02),O_(s*.14,-.31,.07),O_(s*.11,-.4,-.05)],[.024,.022,.012],'pelo',6)
    if t=='escorpiao':
        E(O_(0,-.06,.05),(.155,.2,.095),'pelo'); [(E(O_(0,.06+k*.075,.055-k*.006),(.165-k*.016,.06,.09-k*.006),'pelo'),B(O_(0,.03+k*.075,.12-k*.012),(.25-k*.03,.05,.045),'claro',(.35,0,0))) for k in range(4)]; E(O_(0,-.22,.04),(.12,.1,.075),'claro'); olhos(O_(0,-.28,.09),.042,0,0,.022); [E(O_(s*.085,-.25,.085),(.012,)*3,'olho') for s in(-1,1)]; [tufo(O_(s*.03,-.29,.02),(s*.2,-1,-.3),.07,.022,'pata') for s in(-1,1)]
        a=O_(0,.3,.05); g=[(.12,.1),(.08,.16),(-.02,.17),(-.13,.12),(-.16,.0)] if mo!='bate' or f in(0,3) else [(.09,.13),(-.01,.19),(-.15,.13),(-.22,.02),(-.2,-.09)] if f==2 else [(.15,.08),(.13,.15),(.05,.19),(-.07,.15),(-.12,.05)]; g=[(.12,0)]*5 if mt else g
        for k,(p,q) in enumerate(g): c=a+V3(.02*S(f*TAU+k),p,q); r=.066-.005*k; m=lp(a,c,.5); C(a,m,r*.72,r,'pelo',9); C(m,c,r,r*.68,'pelo',9); E(m,(r*1.08,r*.6,r*1.08),'claro'); d=(c-a).cross(V3(1,0,0)).normalized(); not mt and tufo(m-d*r*.6,-d,.05,.018,'claro',4); a=c
        E(a+V3(0,-.03,-.005),(.068,.085,.066),'ferrao'); tubo([a+V3(0,-.09,.0),a+V3(0,-.17,-.02),a+V3(0,-.2,-.11)],[.04,.026,.002],'ferrao',7)
    if t=='besouro':
        ab=.35 if mo=='bate' and f in(1,2) else .0
        for s in(-1,1): E(O_(s*(.075+ab*.12),.12,.1),(.145,.29,.165),'pelo',(0,s*(.14+ab),0)); C(O_(s*(.17+ab*.1),-.1,.13),O_(s*(.15+ab*.1),.34,.11),.012,.006,'claro',5); [E(O_(s*(.095+ab*.12),.02+k*.13,.245-k*.02),(.03,.04,.016),'marca') for k in(0,1,2)]
        E(O_(0,.12,.02),(.17,.28,.1),'pata'); E(O_(0,-.17,.07),(.165,.12,.125),'claro'); [E(O_(s*.08,-.2,.13),(.03,.04,.02),'pelo') for s in(-1,1)]; E(O_(0,-.3,.03),(.095,.085,.08),'pata'); olhos(O_(0,-.34,.065),.07,0,0,.026)
        h=av*.5; tubo([O_(0,-.33,.07),O_(0,-.45,.15+h),O_(0,-.53,.29+h),O_(0,-.5,.4+h)],[.045,.036,.024,.003],'dente',8); [tufo(O_(0,-.5,.25+h),(s*.8,-.2,.6),.1,.018,'dente') for s in(-1,1)]; tufo(O_(0,-.19,.17),(0,-.6,1),.13,.032,'dente',7); [tubo([O_(s*.05,-.36,-.0),O_(s*.09,-.45,-.01),O_(s*.02,-.51,-.01)],[.024,.02,.003],'dente',6) for s in(-1,1)]; [tubo([O_(s*.06,-.36,.07),O_(s*.17,-.45,.13),O_(s*.23,-.42,.18)],[.01,.009,.016],'pata',5) for s in(-1,1)]
    if t=='caranguejo':
        E(O_(0,.03,.06),(.3,.215,.135),'pelo'); E(O_(0,-.02,-.01),(.265,.2,.09),'claro'); [tufo(O_(S(a)*.28,.04+Co(a)*.19,.085),(S(a),Co(a),.35),.075,.034,'claro') for a in[-2.3,-1.75,-1.2,-.6,0,.6,1.2,1.75,2.3]]; [E(O_(x,y,z),(r,r,.022),'marca') for x,y,z,r in((-.13,.03,.175,.04),(.04,.08,.187,.05),(.15,-.02,.165,.034),(-.03,-.05,.18,.026))]
        for s in(-1,1): tubo([O_(s*.08,-.14,.12),O_(s*.095,-.19,.2),O_(s*.1,-.19,.27)],[.022,.018,.018],'pata',7); tufo(O_(s*.16,-.15,.12),(s*.4,-.5,1),.07,.026,'claro')
        olhos(O_(0,-.2,.29),.1,0,0,.042); [E(O_(s*.1,-.238,.29),(.016,.012,.026),'dente') for s in(-1,1)] if 0 else 0; [C(O_(x,-.19,.015),O_(x*.9,-.21,-.06),.02,.01,'pata',5) for x in(-.05,0,.05)]
    for i in range(np_*2):
        s=-1 if i%2==0 else 1; k=i//2; an=(-.8+k*.52) if np_==4 else (-.62+k*.6); ph=f*TAU+(k%2)*math.pi+(0 if s<0 else math.pi); st=S(ph)*.085 if ca else 0; al=max(0,Co(ph))*.075 if ca else 0; r0,r1=(.12,.47) if t!='caranguejo' else (.23,.48); L=1.0 if t!='besouro' else .84; oy=-.05 if t=='aranha' else .04
        a=V3(s*r0*Co(an),oy+r0*S(an)*1.4+y0,H+.02+b); p=V3(s*r1*L*Co(an),oy+r1*L*S(an)*1.25+st,.012+al)
        if t=='aranha' and mo=='bate' and k==0 and f in(1,2): p=V3(s*.2,-.46+y0,.42 if f==1 else .05)
        if mt: p=V3(s*.2*Co(an),.1+.25*S(an),.3)
        alt=(.24 if t=='aranha' else .11)*(1 if not mt else .4); j=lp(a,p,.38)+V3(s*.04,0,alt); j2=lp(a,p,.74)+V3(s*.045,0,alt*.62)
        C(a,j,.036,.032,'pata',7); E(j,(.037,)*3,'pelo'); C(j,j2,.032,.024,'pata',7); E(j2,(.027,)*3,'marca' if t=='aranha' else 'pelo'); C(j2,p,.024,.005,'pata',7); t in('besouro','aranha') and tufo(lp(j,j2,.5),(s*.6,.2,.9),.05,.012,'pata',4)
    if t in('escorpiao','caranguejo'):
        for s in(-1,1):
            ab=[0,.12,-.1,0][f] if mo=='bate' else .02*S(f*TAU+s); g=(1.75 if s>0 else 1.35) if t=='caranguejo' else 1.12; a=O_(s*.15,-.16,.03); c=a+V3(s*.2,-.08,.08+ab*.5); d=c+V3(-s*.03,-.17-max(0,-ab),.0+ab)
            if mt: c=a+V3(s*.2,-.05,-.05); d=c+V3(0,-.14,0)
            C(a,c,.036,.044,'pata',8); E(c,(.05,)*3,'claro'); C(c,d,.04,.05,'pata',8); E(d+V3(0,-.03,0),(.074*g,.105*g,.07*g),'pelo'); ap=.05 if mo!='bate' or f in(1,) else .0
            for q in(-1,1): tubo([d+V3(q*.038*g,-.1*g,0),d+V3(q*(.062+ap)*g,-.18*g,.01),d+V3(q*(.018+ap*.5)*g,-.275*g,.015)],[.044*g,.032*g,.004],'claro' if q*s<0 else 'pelo',7); tufo(d+V3(q*(.045+ap)*g,-.17*g,.01),(-q,-.2,0),.03*g,.012*g,'dente',4) if 'dente' in CR else 0
            tufo(d+V3(s*.06*g,-.0,.03),(s,.2,.6),.05*g,.02*g,'claro',4)
def lodo(f,mo):
    mt=mo=='morre'; q=S(f*TAU)*.13 if mo=='corre' else [.1,.28,-.2,0][f] if mo=='bate' else (-.74 if mt else 0); av=AV[f] if mo=='bate' else 0; H=.28*(1+q); W=.28*(1-q*.45); y=-av; ab=.5 if mo!='bate' else [.6,1.3,1.6,.7][f]
    E((0,y,H*.72),(W,W*.95,H),'pelo'); E((0,y+.03,H*1.25),(W*.72,W*.68,H*.62),'pelo'); E((0,y+.02,.035),(W*1.4,W*1.32,.055),'pelo')
    for k in range(11): a=k*TAU/11+.2; r=W*(1.15+.3*(k%3)); E((S(a)*r,y+.02+Co(a)*r*.95,.028),(.06+.022*(k%3),.06+.02*(k%2),.036),'pelo' if k%3 else 'claro')
    if not mt:
        for k in range(8): a=k*TAU/8+.5; z=H*(1.25-.3*(k%2)); p=V3(S(a)*W*.86,y+Co(a)*W*.82,z); C(p,p+V3(S(a)*.035,Co(a)*.035,-H*(.55+.2*(k%3))),.05,.03,'pelo',7); E(p+V3(S(a)*.035,Co(a)*.035,-H*(.55+.2*(k%3))),(.036,.036,.045),'claro' if k%4==0 else 'pelo')
    E((-W*.35,y-W*.42,H*1.5),(W*.2,W*.14,H*.12),'claro',(.5,-.4,0)); [E((W*x,y-W*.2+k,H*z),(r,r,r),'claro') for x,k,z,r in((-.5,.05,1.5,.045),(.42,.08,1.62,.06),(.12,.12,1.86,.036))]
    if not mt:
        olhos((0,y-W*.78,H*1.12),.1,0,0,.05); [C((s*.03,y-W*.95,H*1.2),(s*.17,y-W*.72,H*1.45),.032,.02,'pelo',6) for s in(-1,1)]
        E((0,y-W*.88,H*.66),(.125,.05,.05*ab+.018),'boca'); [tufo((x,y-W*.94,H*.66+.045*ab*Co(x*9)+.012),(0,-.1,-1),.04+.012*(i%2),.016,'dente') for i,x in enumerate((-.085,-.03,.03,.085))]; [tufo((x,y-W*.93,H*.66-.045*ab*Co(x*9)-.012),(0,-.1,1),.034,.014,'dente') for x in(-.055,0,.055)]
        for s in(-1,1): u=[.1,.9,-.1,.1][f] if mo=='bate' else .1*S(f*TAU+s); p=V3(s*W*1.35,y-.2-(.16 if mo=='bate' and f==2 else 0),H*(.62+u)); tubo([V3(s*W*.7,y-.02,H*.95),V3(s*W*1.2,y-.08,H*(.95+u*.7)),p],[.085,.066,.055],'pelo',8); E(p,(.075,.08,.066),'pelo'); [tufo(p+V3(j*.035,-.04,-.01),(j*.35,-1,-.35),.075,.028,'claro') for j in(-1,0,1)]
        [E((x,y+.02,H*z),(.02,.07,.02),'dente',(0,a,a)) for x,z,a in((W*.78,1.2,.6),(-W*.8,.85,-.5))]
def fungo(f,mo):
    b=.035*abs(S(f*TAU)) if mo=='corre' else 0; av=AV[f] if mo=='bate' else 0; y=-av; ro=.13*S(f*TAU) if mo=='corre' else 0; mt=mo=='morre'; z=0 if not mt else -.16
    for s in(-1,1): p=S(f*TAU)*s*.1 if mo=='corre' else 0; al=max(0,Co(f*TAU)*s)*.05 if mo=='corre' else 0; C((s*.085,y,.22+z+b),(s*.1,y-p,.05+al),.07,.055,'pata',8); E((s*.1,y-.035-p,.036+al),(.075,.1,.042),'pata'); [E((s*.1+j*.035,y-.12-p,.028+al),(.022,.03,.022),'claro') for j in(-1,0,1)]
    C((0,y+.01,.12+z+b),(0,y+.02,.58+z+b),.17,.13,'claro',14); E((0,y,.22+z+b),(.175,.16,.12),'claro'); [C((S(a)*.16,y+Co(a)*.15,.16+z+b),(S(a)*.125,y+Co(a)*.115,.44+z+b),.014,.008,'pata',5) for a in(1.0,1.9,2.8,3.6,4.5,5.3)]
    E((0,y-.135,.27+z+b),(.075,.035,.03 if mo!='bate' else .055),'boca'); [tufo((x,y-.165,.29+z+b),(0,0,-1),.032,.013,'marca') for x in(-.045,0,.045)]; olhos((0,y-.15,.37+z+b),.07,0,0,.04); [C((s*.02,y-.155,.4+z+b),(s*.13,y-.12,.445+z+b),.024,.014,'claro',6) for s in(-1,1)]
    c=V3(ro*.4,y+.07,.6+z+b); c,ro=(V3(.1,y-.16,.26),.75) if mt else (c,ro); E(c+V3(0,0,.02),(.32,.31,.19),'pelo',(-.22,ro,0)); E(c+V3(0,.04,.12),(.2,.2,.14),'pelo',(-.2,ro,0)); E(c-V3(0,.01,.045),(.285,.275,.055),'pata',(-.22,ro,0)); [C(c+V3(S(a)*.12,Co(a)*.12,-.075),c+V3(S(a)*.28,Co(a)*.27,-.05-.0*a),.012,.016,'claro',4) for a in[k*TAU/14 for k in range(14)]]
    [E(c+V3(.285*S(a)*q,.02+.28*Co(a)*q,.262*math.sqrt(max(.02,1-q*q))),(.056*h,.056*h,.03),'marca') for a,q,h in((.4,.12,1.4),(1.1,.75,1.1),(2.3,.66,1.2),(3.3,.8,1.0),(4.3,.6,1.3),(5.4,.8,1.0))]; 0
    for p,e in((V3(-.13,y+.08,.2),.62),(V3(.13,y+.09,.12),.45)): p=p+V3(0,0,z+b); C(p,p+V3((-.05 if p.x<0 else .05),.02,.12*e),.03*e,.026*e,'claro',7); E(p+V3((-.06 if p.x<0 else .06),.02,.14*e),(.1*e,.1*e,.065*e),'pelo')
    for s in(-1,1): u=[.05,.24,-.12,0][f] if mo=='bate' else .04*S(f*TAU+s); p=V3(s*.27,y-.12-(.14 if mo=='bate' and f==2 else 0),.25+u+z+b); tubo([V3(s*.13,y,.34+z+b),V3(s*.24,y-.0,.33+u*.5+z+b),p],[.042,.036,.042],'claro',8); E(p,(.055,.06,.05),'claro'); [tufo(p+V3(j*.03,-.03,-.01),(j*.3,-1,-.4),.055,.018,'pata') for j in(-1,0,1)]
def planta(f,mo):
    av=AV[f] if mo=='bate' else 0; w=.06*S(f*TAU) if mo=='corre' else 0; m=mo=='morre'
    for k in range(8): a=k*TAU/8+.3; u=.035*S(f*TAU+k*2) if mo=='corre' else 0; j=V3(S(a)*.19,Co(a)*.17,.13+u); e=V3(S(a+.2)*(.42+u),Co(a+.2)*(.38+u),.015); tubo([V3(0,0,.13),j,e],[.06,.046,.005],'pata',8); tufo(lp(j,e,.4),(S(a+1),Co(a+1),.6),.05,.014,'pata',4)
    E((0,0,.13),(.13,.12,.1),'pata')
    for k in range(7): a=k*TAU/7+.2; o=V3(S(a)*.05,Co(a)*.05,.17); p=V3(S(a)*.25,Co(a)*.23,.3); q=V3(S(a)*.37,Co(a)*.34,.19); t=V3(Co(a),-S(a),0)*.075; F([o,p-t,q,p+t],[(0,1,2,3)],'folha'); C(o,p,.014,.01,'folha',4)
    a=V3(0,0,.16); g=[(0,.09,.14),(w,.05,.15),(w,-.06-av*.4,.13)] if not m else [(.08,-.08,.02),(.1,-.12,-.02),(.05,-.1,-.02)]; pts=[a]
    for q in g: a=a+V3(*q); pts.append(a)
    tubo(pts,[.066,.056,.052,.06],'folha',9); [tufo(lp(pts[i],pts[i+1],.5)+V3(s*.045,0,0),(s,.2,.5),.055,.016,'marca',4) for i in range(3) for s in(-1,1)]
    if not m:
        for s in(-1,1): u=[.05,.28,-.12,0][f] if mo=='bate' else .05*S(f*TAU+s); p=V3(s*.36,-.2-(.14 if mo=='bate' and f==2 else 0),.34+u); tubo([pts[1],V3(s*.2,.02,.44+u*.5),V3(s*.32,-.06,.44+u),p],[.03,.026,.022,.012],'folha',7); [F([p,p+V3(j*.07,-.06,.03),p+V3(j*.03,-.17,-.03)],[(0,1,2)],'folha') for j in(-1,1)]; E(p,(.026,)*3,'marca')
    h=a+V3(0,-.08-av*.7,.06); ab=(.45 if mo!='bate' else [.6,1.15,.12,.5][f]) if not m else .15
    [F([h+V3(S(t)*.1,.1,Co(t)*.1),h+V3(S(t-.28)*.27,.12,Co(t-.28)*.25),h+V3(S(t)*.38,.16,Co(t)*.35),h+V3(S(t+.28)*.27,.12,Co(t+.28)*.25)],[(0,1,2,3)],'marca' if k%2 else 'pelo') for k,t in enumerate([i*TAU/9 for i in range(9)])]
    E(h+V3(0,0,.075+ab*.07),(.2,.245,.115),'pelo',(-ab*.6,0,0)); E(h-V3(0,0,.055),(.185,.235,.085),'pelo',(ab*.4,0,0)); E(h+V3(0,-.015,0),(.16,.2,.05+ab*.06),'boca'); [C(h+V3(s*.17,-.1,.02+ab*.05),h+V3(s*.05,-.25,.05+ab*.13),.02,.02,'marca',6) for s in(-1,1)]
    for k in range(9): u=-1.35+k*.34; x,y=S(u)*.17,-Co(u)*.21; l=.075+.03*(k%2); tufo(h+V3(x,y,.055+ab*.15*Co(u)),(0,-.15,-1),l,.026,'dente',5); k%2==0 and tufo(h+V3(x,y,-.06),(0,-.1,1),l*.9,.024,'dente',5)
    if not m and ab>.3: tubo([h+V3(0,-.05,-.02),h+V3(.02,-.24,-.03),h+V3(.04+w,-.34,-.11)],[.04,.034,.006],'marca',7)
    [E(h+V3(x,y,.175+ab*.07),(r,r,.02),'marca') for x,y,r in((-.09,.03,.04),(.08,-.05,.035),(.0,.11,.045),(-.02,-.1,.025))]
def elem(f,mo):
    b=.05*S(f*TAU); av=AV[f] if mo=='bate' else 0; y=-av; m=mo=='morre'; z=.0 if not m else -.34; g=f*TAU/6 if mo=='corre' else 0
    E((0,y,.5+b+z),(.13,.12,.15),'luz')
    for k in range(9): a=k*TAU/9+.2; d=V3(S(a),Co(a),.55*(-1)**k); lasca(V3(S(a)*.07,y+Co(a)*.06,.5+b+z+.05*(-1)**k),d,.2+.03*(k%3),.07,'pelo' if k%3 else 'claro',5) if not(Co(a)<-.8) else 0
    [lasca(V3(s*.075,y-.05,.47+b+z),(s*.5,-.55,1),.24,.058,'pelo') for s in(-1,1)]; lasca(V3(0,y+.06,.42+b+z),(0,.3,1),.42,.1,'pelo',6)
    h=V3(0,y-.05,.79+b+z*1.35); P(h,(.105,.1,.115),'claro',(0,0,.4),2); olhos(h+V3(0,-.095,.012),.048,0,0,.03); [lasca(h+V3(x,.03,.05),(x*3.2,.35,1),c,.04,'pelo' if x else 'claro',5) for x,c in((-.085,.17),(-.045,.23),(0,.29),(.045,.23),(.085,.17))]; lasca(h+V3(0,-.04,-.07),(0,-.3,-1),.1,.045,'pelo')
    for s in(-1,1):
        u=[.05,.34,-.12,0][f] if mo=='bate' else .04*S(f*TAU+s); c=V3(s*.27,y-.0,.62+b+z); d=V3(s*.35,y-.14-(.18 if mo=='bate' and f==2 else 0),.38+u+b+z)
        if m: d=V3(s*.36,y-.1,.07); c=V3(s*.25,y+.1,.09)
        P(c,(.1,.1,.085),'pelo',(.3*s,0,0),0); [lasca(c+V3(s*.02,.02*j,.03),(s*(.7+.2*j),.35*j,1),.2-.03*abs(j),.05,'claro' if j==0 else 'pelo') for j in(-1,0,1)]; C(c,d,.026,.03,'luz',6); P(d,(.085,.09,.09),'claro',(0,.4*s,0),3); [lasca(d+V3(j*.04,-.04,-.02),(j*.45,-1,-.7),.15,.034,'pelo') for j in(-1,0,1)]
    for k in range(7): a=k*TAU/7+g; r=.23-.03*(k%2) if not m else .37; q=V3(S(a)*r,y+Co(a)*r,(.13+.06*(k%3)+b*.5) if not m else .04); lasca(q,(S(a)*.4,Co(a)*.4,1 if not m else .2),.13+.03*(k%2),.038,'pelo' if k%2 else 'claro')
    if not m: C((0,y,.4+b),(0,y,.03),.1,.008,'luz',8); [C((S(a)*.05,y+Co(a)*.05,.36+b),(S(a)*.13,y+Co(a)*.13,.1),.045,.004,'pelo',5) for a in(.6,2.7,4.8)]
def espectro(f,mo):
    b=.05*S(f*TAU); av=AV[f] if mo=='bate' else 0; y=-av*.8; m=mo=='morre'; z=-.42 if m else 0; q=.06*S(f*TAU)
    if not m:
        C((0,y+.05,.24+b),(0,y+.01,.66+b),.17,.15,'pelo',12)
        for k in range(11): a=k*TAU/11; r=.15; l=.05+.09*(k%3); tubo([V3(S(a)*.13,y+.03+Co(a)*.12,.42+b),V3(S(a)*r*1.2+q*.4,y+.07+Co(a)*r*1.15,.22+b),V3(S(a)*r*1.45+q*1.4,y+.15+Co(a)*r*1.4,l+b*.5)],[.075,.066,.004],'pelo' if k%4 else 'claro',6,0)
        E((0,y+.06,.3+b),(.1,.1,.16),'boca')
    else: E((0,.05,.05),(.34,.28,.06),'pelo'); [tufo((S(a)*.26,.05+Co(a)*.2,.05),(S(a),Co(a),.1),.17,.07,'pelo') for a in(0,.9,1.8,2.7,3.6,4.5,5.4)]
    c=V3(0,y,.84+b+z*1.5); [C((s*.03,y+.02,.76+b+z*1.2),(s*.22,y+.01,.64+b+z),.12,.085,'pelo',9) for s in(-1,1)]; E((0,y+.02,.64+b+z),(.18,.14,.12),'pelo')
    E(c+V3(0,.03,0),(.14,.145,.165),'pelo'); tubo([c+V3(0,.08,.08),c+V3(0,.2,.12),c+V3(q*.6,.32,.0)],[.1,.06,.004],'pelo',8); C(c+V3(0,-.13,-.13),c+V3(0,-.13,.15),.02,.02,'pelo',5) if 0 else 0
    [C(c+V3(S(a)*.115,-.1,Co(a)*.14),c+V3(S(a+.55)*.115,-.1,Co(a+.55)*.14),.026,.026,'claro',6) for a in[-1.9+i*.55 for i in range(7)]] if 0 else 0; [C(c+V3(S(a)*.115,-.115,Co(a)*.135),c+V3(S(a+.55)*.115,-.115,Co(a+.55)*.135),.016,.016,'claro',6) for a in[-1.65+i*.55 for i in range(6)]]; E(c+V3(0,-.065,0),(.1,.1,.125),'boca'); olhos(c+V3(0,-.155,.02),.042,0,0,.03); [tufo(c+V3(x,-.15,-.045),(0,-.1,-1),.05,.014,'claro',4) for x in(-.04,0,.04)]
    for s in(-1,1):
        u=[.05,.3,-.08,0][f] if mo=='bate' else .035*S(f*TAU+s); p=V3(s*.2,y-.27-(.13 if mo=='bate' and f==2 else 0),.53+u+b) if not m else V3(s*.36,y-.16,.04); o=V3(s*.2,y,.66+b+z); j=lp(o,p,.55)+V3(s*.07,0,-.02); tubo([o,j],[.07,.085],'pelo',9); C(j,lp(j,p,.8),.085,.1,'pelo',9); not m and [tufo(lp(j,p,.7)+V3(s*.03*i,.0,-.06),(s*.2*i,.25,-1),.13,.04,'pelo') for i in(-1,0,1)]; E(p,(.034,.045,.03),'claro'); [tubo([p+V3(i*.026,-.03,0),p+V3(i*.045,-.09,.02 if not m else 0),p+V3(i*.05,-.15,-.045 if not m else 0)],[.014,.012,.003],'claro',5) for i in(-1,0,1)]
    if not m: E((0,y-.13,.62+b),(.05,.035,.055),'luz'); [C((s*.12,y-.11,.72+b),(0,y-.15,.63+b),.012,.012,'claro',5) for s in(-1,1)]; [E((S(a)*.3,y+Co(a)*.28,.35+.13*k+b*2),(.022,)*3,'luz') for k,a in enumerate((f*TAU+.5,f*TAU+2.6,f*TAU+4.6))]
def gigante(f,mo,pelo=0,arma=0):
    ca=mo=='corre'; b=.03*abs(S(f*TAU)) if ca else 0; av=AV[f] if mo=='bate' else 0; y=-av*.7; m=mo=='morre'; ro=.1*S(f*TAU) if ca else [-.05,-.15,.12,.0][f] if mo=='bate' else 0
    X=(lambda p,e,c,r=(0,0,0),k=0:E(p,(e[0]*1.03,e[1]*1.03,e[2]*1.03),c,r)) if pelo else P
    fr=(lambda p,n,r,l,c='pelo',ax=0:[tufo(Vector(p)+V3(S(a)*r,Co(a)*r,0),(S(a)*.7,Co(a)*.7,-1),l,r*.42,c,5) for a in[i*TAU/n+ax for i in range(n)]]) if pelo else (lambda *a,**k:0)
    if m:
        [X(p,e,c,(k,k*2,0),k) for k,(p,e,c) in enumerate((((0,.06,.14),(.27,.25,.15),'pelo'),((.28,-.04,.11),(.15,.14,.12),'claro'),((-.29,.0,.11),(.16,.14,.12),'pelo'),((.03,-.22,.13),(.14,.13,.13),'claro'),((.17,.25,.09),(.13,.13,.1),'pelo'),((-.17,.25,.09),(.13,.13,.1),'claro'),((-.17,-.17,.07),(.09,.09,.07),'pelo'),((.29,.13,.07),(.1,.1,.07),'claro')))]; 0
        if pelo: [tufo((S(a)*.24,.05+Co(a)*.22,.14),(S(a),Co(a),.1),.13,.07,'pelo' if k%2 else 'claro') for k,a in enumerate([i*TAU/11 for i in range(11)])]; [tubo([V3(.03+q*.1,-.2,.22),V3(.03+q*.21,-.18,.26),V3(.03+q*.24,-.22,.38)],[.042,.032,.003],'dente',7) for q in(-1,1)]; E((.03,-.33,.12),(.09,.05,.07),'cara')
        else: [C((x,y0_,.24),(x*1.5,y0_+.05,.24+h_),.06,.005,'marca',6) for x,y0_,h_ in((-.13,.1,.2),(0,.16,.26),(.13,.08,.17))]; E((-.05,-.02,.27),(.12,.09,.03),'marca'); lasca(V3(.28,-.02,.2),(.4,0,1),.15,.036,'luz'); C((-.12,-.12,.24),(.1,-.1,.27),.014,.006,'luz',5)
        return
    for s in(-1,1):
        p=S(f*TAU)*s*.15 if ca else 0; al=max(0,Co(f*TAU)*s)*.07 if ca else 0; X((s*.14,y*.6-p*.25,.4+b),(.115,.12,.11),'pelo',(0,0,s),1); C((s*.135,y*.5-p*.3,.38+b),(s*.155,y*.3-p*.8,.14+al),.075,.08,'pelo',8); X((s*.15,y*.35-p*.7,.23+b*.5+al*.7),(.1,.105,.1),'claro' if not pelo else 'pelo',(.3,0,s),3); X((s*.16,y*.3-p-.02,.07+al),(.12,.15,.08),'pelo',(0,0,0),2); fr((s*.15,y*.3-p*.8,.24+al),7,.08,.12)
        [(tufo if pelo else lambda p,d,c,r,k,n=5:P(p,(.035,.04,.035),k,(0,0,0),1))(V3(s*.16+j*.06,y*.3-p-.15,.045+al),(0,-1,-.1),.06,.026,'dente' if pelo else 'claro') for j in(-1,0,1)]
    X((0,y*.8,.45+b),(.185,.155,.12),'claro' if not pelo else 'pelo',(0,0,ro),3); X((0,y+.01,.67+b),(.3,.225,.21),'pelo',(.15,0,ro),0); X((0,y+.08,.83+b),(.24,.17,.13),'pelo',(.1,0,ro),2)
    h=V3(0,y-.14,.93+b); X(h,(.13,.13,.125),'claro' if not pelo else 'pelo',(0,0,.2+ro),1)
    E(h+V3(0,.05,.075),(.115,.1,.08),'marca' if not pelo else 'pelo')
    if not pelo:   # rocha: sobrancelha, mandíbula, rachaduras que brilham, musgo e cristais
        B(h+V3(0,-.1,.05),(.22,.09,.055),'pelo',(.25,0,ro)); B(h+V3(0,-.09,-.08),(.17,.11,.07),'pelo',(-.15,0,ro)); olhos(h+V3(0,-.132,.008),.055,0,0,.034); E((0,y-.2,.68+b),(.07,.05,.07),'luz'); [C((sx*.02,y-.205,.68+b+sz*.03),(sx*.17,y-.17,.68+b+sz*.13),.018,.004,'luz',5) for sx in(-1,1) for sz in(-1,1)]; [P((x,y-.16,z+b),(r,r*.7,r),'claro',(0,0,k),k) for k,(x,z,r) in enumerate(((-.15,.78,.075),(.16,.79,.08),(-.13,.58,.06),(.14,.57,.065)))]
        [C((x,y+.14,.84+b),(x*1.6,y+.27,1.05+b+q),.065,.005,'marca',6) for x,q in((-.15,0),(-.04,.09),(.07,.05),(.17,.0))]; [E((x,y+.06,.965+b),(r,r,.03),'marca') for x,r in((-.12,.075),(.1,.085))]
    else:   # pelagem em camadas, rosto azul, chifres curvos
        E(h+V3(0,-.075,-.01),(.095,.08,.09),'cara'); olhos(h+V3(0,-.145,.025),.048,0,0,.029); C(h+V3(-.09,-.13,.065),h+V3(.09,-.13,.065),.03,.03,'pelo',7); E(h+V3(0,-.14,-.055),(.06,.03,.028 if mo!='bate' else .045),'dente'); [tufo(h+V3(s*.045,-.15,-.075),(0,-.1,1),.07,.018,'dente') for s in(-1,1)]; [tubo([h+V3(s*.1,.0,.07),h+V3(s*.22,.02,.1),h+V3(s*.27,-.02,.21),h+V3(s*.22,-.05,.29)],[.045,.038,.024,.003],'dente',8) for s in(-1,1)]
        for a in[i*TAU/9 for i in range(9)]: tufo(V3(S(a)*.21,y+Co(a)*.16,.72+b),(S(a)*.8,Co(a)*.8,-1),.17,.075,'pelo'); tufo(V3(S(a+.3)*.17,y+Co(a+.3)*.14,.54+b),(S(a+.3)*.6,Co(a+.3)*.6,-1),.16,.07,'claro')
        [tufo(h+V3(S(a)*.09,.04+Co(a)*.06,.07),(S(a)*.9,.5+Co(a)*.4,.7),.13,.05,'claro') for a in(-1.4,-.7,0,.7,1.4)]; [tufo(h+V3(x,-.09,-.1),(x*2,-.2,-1),.13,.045,'claro') for x in(-.06,0,.06)]
    for s in(-1,1):
        u=([.1,.66,.17,.0][f] if mo=='bate' else 0); q=(-S(f*TAU)*s*.14 if ca else 0); o=V3(s*.35,y+.01,.78+b); c=o+V3(s*.09,-.08+q*.5-(.1 if u else 0),-.22+u*.55); d=c+V3(-s*.02,-.12+q-(.16 if mo=='bate' and f==2 else 0),-.21+u*.62)
        C(o,c,.09,.085,'pelo',8); C(c,d,.085,.09,'pelo',8); X(o+V3(0,0,.02),(.155,.155,.145),'claro' if not pelo else 'pelo',(s,0,0),2); X(c,(.105,.11,.115),'pelo',(0,0,0),1); X(d,(.135,.145,.13),'claro' if not pelo else 'pelo',(0,s,0),0); fr(o,7,.12,.15,'claro'); fr(lp(c,d,.3),7,.085,.13)
        if not pelo: P(o+V3(s*.07,.02,.12),(.08,.09,.075),'pelo',(1,s,0),3); [lasca(o+V3(s*(.03+.05*j),.03-.05*j,.1),(s*(.4+.3*j),.2,1),.15-.03*j,.036,'luz' if j==0 else 'marca') for j in(0,1)]; E(lp(c,d,.5)+V3(s*.03,-.075,0),(.03,.025,.045),'luz')
        [(P(d+V3(j*.065,-.11,-.03),(.045,.055,.05),'pelo',(0,0,j),1) if not pelo else tufo(d+V3(j*.06,-.09,-.04),(j*.2,-1,-.7),.1,.03,'dente')) for j in(-1,0,1)]
def cobra(f,mo,cap=0,cabs=1,naga=0,peixe=0):
    av=AV[f] if mo=='bate' else 0; m=mo=='morre'; n=18; pts=[]; nr=.115 if cabs>1 else .1
    for k in range(n+1): u=k/n; w=S(u*7.5-(f*TAU if mo=='corre' else 0))*(.2*(1-u*.72)); pts.append(V3(w,.56-u*.66-(av if u>.6 else 0)*(u-.6)*2,.07+.03*u))
    r=lambda j:(.012+nr*min(1,j/n*1.7))*(1 if j<n-1 else .95)
    for k in range(n): C(pts[k],pts[k+1],r(k),r(k+1),'pelo',10); E(pts[k+1],(r(k+1),)*3,'pelo'); k>3 and k%2==0 and E(pts[k]-V3(0,0,r(k)*.42),(r(k)*.86,.05,r(k)*.65),'claro')
    for k in range(3,n): p=pts[k]+V3(0,0,r(k)*.75); (F([p+V3(0,-.03,0),p+V3(0,.035,0),p+V3(0,.055,.075+.03*(k%2)),p+V3(0,.0,.07)],[(0,1,2,3)],'crina') if peixe else k%2 and C(p,p+V3(0,.055,.055),.032,.004,'crina',5))
    if not peixe: [E(pts[k]+V3(S(k)*r(k)*.55,0,r(k)*.75),(.03,.036,.02),'claro') for k in range(4,n,3)]
    else: F([pts[0]+V3(0,.02,0),pts[0]+V3(0,.16,.13),pts[0]+V3(0,.1,.0),pts[0]+V3(0,.16,-.05)],[(0,1,2,3)],'crina')
    b=pts[-1]
    if naga:
        z=0 if not m else -.3; t=b+V3(0,.0,.36+z); tubo([b+V3(0,.03,-.01),b+V3(0,.05,.14+z*.5),t],[.115,.1,.095],'pelo',11); [E(lp(b,t,u)+V3(0,-.05,.02),(.066,.05,.035),'claro') for u in(.25,.5,.75)]; E(t+V3(0,0,.1),(.15,.1,.14),'claro'); E(t+V3(0,-.03,.0),(.095,.08,.1),'claro'); E(t+V3(0,-.03,.11),(.158,.095,.075),'metal'); los_=t+V3(0,-.125,.1); E(los_,(.03,.02,.035),'crina'); [E(t+V3(s*.17,0,.18),(.075,.075,.06),'metal') for s in(-1,1)]; [tufo(t+V3(s*.19,.0,.2),(s,.2,.9),.1,.026,'crina') for s in(-1,1)]
        h=t+V3(0,-.03,.36); C(t+V3(0,0,.2),h,.052,.05,'claro'); E(h,(.092,.1,.11),'claro'); C(h+V3(0,-.06,-.03),h+V3(0,-.14,-.045),.06,.035,'claro',8); olhos(h,.047,-.088,.02,.027); [C(h+V3(s*.01,-.1,.055),h+V3(s*.09,-.07,.08),.018,.01,'pelo',5) for s in(-1,1)]
        [F([h+V3(s*.06,.02,.05),h+V3(s*(.17+.03*k),.08,.13-.08*k),h+V3(s*(.15+.03*k),.1,.04-.08*k)],[(0,1,2)],'crina') for s in(-1,1) for k in range(3)]; [C(h+V3(0,.03-.0*k,.09-.03*k),h+V3(0,.13+.03*k,.2-.09*k),.045,.004,'crina',5) for k in range(4)]; tubo([h+V3(0,.07,.03),h+V3(.02,.14,-.12),h+V3(-.02,.15,-.3)],[.075,.06,.006],'pelo',8)
        u=[.05,.32,-.05,0][f] if mo=='bate' else 0; p=t+V3(.23,-.2-(.16 if mo=='bate' and f==2 else 0),.04+u*.5); q_=t+V3(-.23,-.13,.02); tubo([t+V3(.15,0,.17),t+V3(.23,-.06,.06+u*.3),p],[.045,.038,.034],'claro',8); tubo([t+V3(-.15,0,.17),t+V3(-.24,-.03,.06),q_],[.045,.038,.032],'claro',8); [C(lp(t+V3(s*.23,-.06,.06),v,.4),lp(t+V3(s*.23,-.06,.06),v,.8),.044,.042,'metal',8) for s,v in((1,p),(-1,q_))]
        dr=V3(0,-.55,.75) if mo!='bate' or f in(0,3) else V3(0,-.2,1) if f==1 else V3(0,-1,.0); dr.normalize(); p0=p; p=p-dr*(.16 if mo=='bate' and f==2 else .05); C(p-dr*.4,p+dr*.44,.017,.017,'crina',6); C(p+dr*.42+V3(-.075,0,0),p+dr*.42+V3(.075,0,0),.018,.018,'metal',6); [C(p+dr*.42+V3(j*.07,0,0),p+dr*(.66 if j==0 else .6)+V3(j*.075,0,0),.022,.003,'metal',5) for j in(-1,0,1)]; E(q_+V3(0,-.03,.02),(.04,.04,.04),'claro'); return
    heads=[0] if cabs==1 else [-.27,0,.27]
    for i,x in enumerate(heads):
        z=(.36+(.13 if i==1 and cabs>1 else 0)) if not m else .02; on=.06*S(f*TAU+i*1.7) if mo=='corre' else 0; h=b+V3(x,-.12-av*1.2-(.05 if i==1 else 0),z+on*.6+(.09 if mo=='bate' and f==1 else 0)); c1=b+V3(x*.35,.09,z*.32); c2=b+V3(x*.85+on,.08,z*.78)
        tubo([b,c1,c2,h+V3(0,.05,0)],[.105,.095,.082,.075],'pelo',10); [E(lp(p,q,.5)+V3(0,-.045,0),(.058,.05,.04),'claro') for p,q in((c1,c2),(b,c1),(c2,h))]
        if cap:
            k_=lp(c2,h,.25)+V3(0,.03,-.02); E(k_,(.225,.05,.19),'pelo',(.3,0,0)); E(k_+V3(0,-.028,0),(.18,.045,.155),'claro',(.3,0,0)); [E(k_+V3(s*.1,-.065,.03),(.036,.02,.05),'crina',(.3,0,0)) for s in(-1,1)]; [C(k_+V3(0,-.075,-.1+.055*j),k_+V3(0,-.07,-.07+.055*j),.05,.05,'crina',6) for j in range(0)]
        ab=mo=='bate' and f>0; E(h,(.1,.115,.082),'pelo'); C(h+V3(0,-.07,.005),h+V3(0,-.23,-.015),.08,.05,'pelo',9); E(h+V3(0,-.23,-.012),(.052,.04,.036),'pelo'); C(h+V3(0,-.05,-.035),h+V3(0,-.21,-.05-(.07 if ab else 0)),.066,.036,'claro',8); ab and C(h+V3(0,-.06,-.02),h+V3(0,-.2,-.055),.06,.04,'boca',8)
        [tufo(h+V3(s*.034,-.2,-.025),(0,-.1,-1),.075,.017,'dente') for s in(-1,1)]; olhos(h,.066,-.085,.04,.027); [C(h+V3(s*.03,-.13,.06),h+V3(s*.1,-.02,.085),.024,.016,'crina',6) for s in(-1,1)]
        if not ab and not peixe and not m: C(h+V3(0,-.26,-.03),h+V3(0,-.32,-.05),.009,.009,'boca',4); [C(h+V3(0,-.32,-.05),h+V3(s*.025,-.36,-.055),.008,.003,'boca',4) for s in(-1,1)]
        if peixe: F([h+V3(0,-.02,.06),h+V3(0,.0,.2),h+V3(0,.16,.23),h+V3(0,.2,.06)],[(0,1,2,3)],'crina'); [F([h+V3(s*.08,.0,-.02),h+V3(s*.26,.06,.1),h+V3(s*.29,.13,-.01),h+V3(s*.2,.13,-.08)],[(0,1,2,3)],'crina') for s in(-1,1)]; [tubo([h+V3(s*.045,-.21,-.03),h+V3(s*.12,-.27,-.07),h+V3(s*.15,-.22,-.15)],[.012,.01,.003],'crina',5) for s in(-1,1)]
        if not cap and not peixe: [tubo([h+V3(s*.055,.02,.055),h+V3(s*.1,.1,.11),h+V3(s*.1,.17,.2)],[.03,.022,.003],'crina',7) for s in(-1,1)]; [F([h+V3(s*.08,.02,-.0),h+V3(s*.18,.1,.05),h+V3(s*.17,.11,-.06)],[(0,1,2)],'crina') for s in(-1,1)]
def olho(f,mo):
    b=.05*S(f*TAU); av=AV[f] if mo=='bate' else 0; m=mo=='morre'; z=.55+b if not m else .22; c=V3(0,-av,z); E(c,(.26,.26,.25),'pelo'); ab=0 if mo!='bate' else [.0,.05,.05,.02][f]
    E(c+V3(0,-.085,.02),(.195,.2,.18),'claro'); E(c+V3(0,-.205,.02),(.115,.09,.115),'luz'); E(c+V3(0,-.272,.02),(.032,.035,.078),'boca'); E(c+V3(-.05,-.275,.075),(.022,.02,.024),'claro'); [C(c+V3(S(a)*.175,-.18,.02+Co(a)*.155),c+V3(S(a+.15)*.11,-.262,.02+Co(a+.15)*.1),.011,.005,'luz',4) for a in(.7,1.7,2.5,3.7,4.6,5.5)]
    [C(c+V3(S(a)*.2,-.15-.03*abs(Co(a)),.02+Co(a)*(.185+ab)),c+V3(S(a+.45)*.2,-.15-.03*abs(Co(a+.45)),.02+Co(a+.45)*(.185+ab)),.045,.045,'pelo',7) for a in[i*TAU/14 for i in range(14)]]; [tufo(c+V3(S(a)*.2,-.2,.02+Co(a)*(.2+ab)),(S(a)*.9,-.5,Co(a)),.075,.022,'boca',4) for a in(-1.0,-.5,0,.5,1.0,2.4,3.14,3.9)]
    for k in range(9): a=k*TAU/9; o=c+V3(S(a)*.17,Co(a)*.15+.04,-.15); w=.05*S(f*TAU+k); l=(.05+.05*(k%3)) if not m else .03; e=V3(o.x*1.65+w,o.y*1.6,l); tubo([o,lp(o,e,.5)+V3(S(a)*.05-w,Co(a)*.05,0),e],[.055,.036,.005],'pelo',7); k%2 and E(lp(o,e,.55)+V3(S(a)*.06-w,Co(a)*.06,0),(.022,)*3,'luz')
    for k in range(7): a=-1.35+k*.45; o=c+V3(S(a)*.2,.05,Co(a)*.2); p=o+V3(S(a)*.17+.03*S(f*TAU*2+k),-.03+.04*S(f*TAU+k),Co(a)*.17); tubo([o,lp(o,p,.5)+V3(0,.04,0),p],[.034,.022,.02],'pelo',7); E(p,(.046,.046,.046),'claro'); E(p+V3(0,-.03,.005),(.026,.026,.03),'luz')
def ovo(f,mo):
    w=.07*S(f*TAU) if mo!='morre' else 0; h=1 if mo!='morre' else .35; E((w,0,.31*h),(.225,.215,.32*h),'pelo',(0,w,0)); [C((S(a)*.2+w,Co(a)*.2,(.16+.13*(k%3))*h),(S(a+.45)*.205+w,Co(a+.45)*.205,(.27+.1*(k%3))*h),.02,.014,'marca',5) for k,a in enumerate([i*TAU/9 for i in range(9)])]; [tufo((S(a)*.17+w,Co(a)*.17,(.42+.05*(k%2))*h),(S(a),Co(a),.6),.08,.035,'claro') for k,a in enumerate([i*TAU/6 for i in range(6)])]
    [P((S(a)*.28,Co(a)*.26,.05),(.095,.085,.075),'claro',(a,0,0),k) for k,a in enumerate((.3,1.2,2.1,3.0,3.9,4.8,5.7))]; [tufo((S(a)*.36,Co(a)*.33,.03),(S(a),Co(a),.5),.12,.035,'claro') for a in(.7,2.4,4.2,5.4)]

exec(open('hist_q.py').read())
