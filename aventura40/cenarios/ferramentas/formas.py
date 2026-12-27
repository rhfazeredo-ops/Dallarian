"""Formas de fera do Fenric: python3 formas.py tigre|urso [t] -> fen_<nome>.png
Célula 200 px, 12 colunas x 16 linhas (2 por direção), 24 quadros: 0-3 parado, 4-9 corrida, 10-14 ataque, 15-19 especial (bote / pancada em pé), 20-23 urro. Desenho original, na cor da pele dele."""
import os,sys,re
NOME=sys.argv[1]; T_='t' in sys.argv[2:]; sys.argv=['montaria.py','tigre']+(['t'] if T_ else [])
_s=open('montaria.py').read(); _s=_s[:_s.index('def frente(')]
UR=NOME.startswith('urso')
# uma paleta por roupa do herói: <forma> = a base; outras skins entram aqui (ex.: tigre_xxx)
PALS=dict(tigre='pelo=(172,108,188),dorso=(134,80,156),claro=(228,204,234),crina=(66,34,88),crina2=(94,52,122),pata=(148,90,168),olho=(255,200,40),marca=(246,246,255),boca=(150,34,64),lingua=(232,110,130)',
 urso='pelo=(160,104,176),dorso=(128,80,148),claro=(228,204,234),crina=(74,40,96),crina2=(110,66,134),pata=(138,86,158),olho=(255,200,40),marca=(246,246,255),boca=(150,34,64),lingua=(232,110,130)')
# skins: lobo do luar (juba branca, marcas azuis) e guardião dos ursos (juba castanha, marcas de mel); o corpo segue roxo, da cor dele
_t=lambda b,**k: ','.join(f'{a}={k.get(a,v)}' for a,v in re.findall(r'(\w+)=(\([^)]*\))',PALS[b]))
for b_ in('tigre','urso'):
    PALS[b_+'_lobo']=_t(b_,crina='(240,242,252)',crina2='(186,192,222)',claro='(242,242,252)',marca='(120,214,255)',olho='(120,220,255)'); PALS[b_+'_mel']=_t(b_,crina='(150,90,52)',crina2='(100,58,38)',claro='(236,212,186)',marca='(255,214,130)')
    PALS[b_+'_estr']=_t(b_,crina='(58,66,170)',crina2='(38,42,120)',claro='(222,206,246)',marca='(255,222,120)',olho='(140,214,255)'); PALS[b_+'_pant']=_t(b_,pelo='(132,86,164)',dorso='(94,58,126)',pata='(108,68,140)',claro='(196,170,216)',crina='(56,32,92)',crina2='(74,48,130)',marca='(80,224,226)',olho='(90,236,236)'); PALS[b_+'_gelo']=_t(b_,crina='(92,150,214)',crina2='(62,104,170)',claro='(222,238,252)',marca='(150,232,255)',olho='(150,236,255)'); PALS[b_+'_luar']=_t(b_,pelo='(118,78,176)',dorso='(82,52,134)',pata='(96,62,150)',claro='(206,198,226)',crina='(196,196,216)',crina2='(140,136,172)',marca='(64,232,196)',olho='(110,246,214)')
PAL=PALS[NOME]
_s=_s.replace("PX=240 if VOO else 200 if BA in('varano','galhado') else 150","PX=200").replace("Z0=.6 if VOO else .6 if BA=='galhado' else .5","Z0=.62").replace("K0=1.2","K0=%s"%(1.42 if UR else 1.36))
_i=_s.index(" tigre=dict(pelo="); _j=_s.index("\n",_i)
_s=_s[:_i]+" tigre=dict(%s),"%PAL+_s[_j:]
exec(_s)
CR.update(dente=(252,240,214),focinho=(34,28,46),garra=(236,224,200)); M['garra']=mat('garra2',CR['garra']); M['focinho']=mat('focinho2',CR['focinho']); CORES=list(CR.values())
H,L,W=(.5,.48,.165) if not UR else (.53,.46,.24)
def lerp(a,b,u): return a+(b-a)*u
PE0=[V3(-W*.62-.015,-L*.5-.02,.045),V3(W*.62+.015,-L*.5+.0,.045),V3(-W*.62-.015,L*.6+.12,.045),V3(W*.62+.015,L*.6+.05,.045)]
def pose(t,i):   # pit = nariz para cima; dy<0 = para a frente; pés: (dx,dy,dz) ou 'c' = preso ao corpo
    o=dict(pit=0,dz=0,dy=0,hd=0,hz=0,tw=0,boca=.12,pe=[(0,0,0)]*4,solto=[0]*4,rab=0,f=i/4)
    if t=='p': b=S(i*TAU/4); o.update(dz=.012*b,hz=.012*b,rab=i/4)
    if t=='c':
        f=(i+.25)/6; o['f']=f; a=.36 if not UR else .3; q=[]
        for k in range(4): ph=(f+FASE[k])%1; q.append((0,Co(ph*TAU)*a-(.07 if k>1 else 0),max(0,S(ph*TAU))*(.2 if not UR else .16)))
        o.update(pe=q,dob=[max(0,S(((f+FASE[k])%1)*TAU)) for k in range(4)],dz=.05*S(f*TAU*2+.6),pit=.12*S(f*TAU+.5),hd=.06*S(f*TAU+2),rab=f,boca=.2)
    if t=='a':   # patada
        o.update([dict(pit=.1,dz=-.06,dy=.1,hd=.05,boca=.2),dict(pit=.36,dz=-.02,dy=.06,tw=.22,hd=-.1,boca=.5,pe=[(0,0,0),(.12,-.12,.62),(0,0,0),(0,0,0)]),dict(pit=.12,dz=-.05,dy=-.2,tw=-.05,hd=-.1,boca=.8,pe=[(0,-.16,0),(.04,-.5,.34),(0,0,0),(0,0,0)]),dict(pit=-.1,dz=-.08,dy=-.24,tw=-.28,hd=.05,boca=.6,pe=[(0,-.16,0),(-.26,-.36,.05),(0,0,0),(0,0,0)]),dict(pit=0,dz=-.03,dy=-.08,tw=-.1,boca=.3,pe=[(0,-.06,0),(-.05,-.14,.0),(0,0,0),(0,0,0)])][i])
    if t=='e' and not UR:   # bote
        o.update([dict(pit=-.06,dz=-.17,dy=.12,hd=.1,boca=.2,pe=[(0,-.05,0),(0,-.05,0),(0,-.02,0),(0,-.02,0)]),dict(pit=.5,dz=.16,dy=-.05,hd=-.15,boca=.6,pe=[(0,-.2,.5),(0,-.3,.56),(0,.1,.0),(0,.05,.0)]),dict(pit=.06,dz=.34,dy=-.15,hd=-.05,boca=.95,pe=[(-.03,-.42,.52),(.03,-.46,.56),(0,.38,.44),(0,.34,.4)]),dict(pit=-.3,dz=.2,dy=-.2,hd=.12,boca=.9,pe=[(-.05,-.38,.1),(.05,-.42,.12),(0,.2,.46),(0,.16,.42)]),dict(pit=-.12,dz=-.14,dy=-.12,hd=.1,boca=.4,pe=[(-.05,-.2,0),(.05,-.22,0),(0,-.08,0),(0,-.1,0)])][i])
    if t=='e' and UR:   # sobe nas patas de trás e desaba
        o.update([dict(pit=.5,dz=.0,dy=.02,hd=-.1,boca=.3,pe=[(0,-.02,.34),(0,-.04,.38),(0,-.08,0),(0,-.06,0)]),dict(pit=1.02,dz=.03,dy=.0,hd=-.12,boca=.7,pe=[(-.14,-.14,1.16),(.14,-.14,1.16),(-.05,-.12,0),(.05,-.1,0)]),dict(pit=1.12,dz=.05,dy=.02,hd=-.25,boca=.95,pe=[(-.17,-.06,1.32),(.17,-.06,1.32),(-.05,-.12,0),(.05,-.1,0)]),dict(pit=-.2,dz=-.06,dy=-.12,hd=.1,boca=.9,pe=[(-.05,-.26,0),(.05,-.26,0),(0,0,0),(0,0,0)]),dict(pit=-.1,dz=-.05,dy=-.06,hd=.05,boca=.4,pe=[(-.03,-.16,0),(.03,-.16,0),(0,0,0),(0,0,0)])][i])
    if t=='u' and not UR: o.update([dict(pit=.0,dz=-.06,hd=.15,boca=.2),dict(pit=.14,dz=-.02,hd=-.3,boca=.9),dict(pit=.17,dz=-.02,hd=-.38,boca=1.1),dict(pit=.13,dz=-.02,hd=-.3,boca=.95)][i],rab=i/4)
    if t=='u' and UR: o.update([dict(pit=.45,dz=.0,hd=.05,boca=.3,pe=[(0,-.02,.3),(0,-.04,.32),(0,-.08,0),(0,-.06,0)]),dict(pit=1.02,dz=.03,hd=-.25,boca=1.0,pe=[(-.3,-.1,.78),(.3,-.1,.78),(-.05,-.12,0),(.05,-.1,0)]),dict(pit=1.06,dz=.04,hd=-.36,boca=1.15,pe=[(-.36,-.04,.84),(.36,-.04,.84),(-.05,-.12,0),(.05,-.1,0)]),dict(pit=1.0,dz=.03,hd=-.25,boca=1.0,pe=[(-.32,-.08,.8),(.32,-.08,.8),(-.05,-.12,0),(.05,-.1,0)])][i])
    return o
def fera(t,i):
    o=pose(t,i); PV=V3(0,L*.62,H); pit,tw=o['pit'],o['tw']; RX=Matrix.Rotation(-pit,3,'X'); RZ=Matrix.Rotation(tw,3,'Z'); D=V3(0,o['dy'],o['dz'])
    c=lambda x,y,z: RZ@(RX@(V3(x,y,z)-PV))+PV+D
    inv=lambda p: (A(p,float)-A(PV+D))@A((RZ@RX))+A(PV)
    # tronco inclinado: esferas em fila (elipse não gira, então o volume vem de cápsulas)
    k=1.0 if not UR else 1.06
    cap(c(0,-L*.44,H),c(0,-L*.12,H+.01),W*1.2*k,W*1.06*k,'pelo'); cap(c(0,-L*.12,H+.01),c(0,L*.34,H+.02),W*1.06*k,W*.98*k,'pelo'); cap(c(0,L*.34,H+.02),c(0,L*.66,H+.02),W*1.0*k,W*1.08*k,'pelo'); cap(c(0,-L*.5,H+W*.55),c(0,-L*.2,H+W*(.6 if not UR else .85)),W*.6,W*.62,'pelo')
    if UR: eli(c(0,-L*.25,H+W*.75),(W*.8,W*.85,W*.62),'pelo')
    rf,rt=((.12,.086,.068,.066),(.14,.09,.062,.062)) if not UR else ((.165,.13,.108,.1),(.18,.135,.105,.095)); q=[]
    for n in range(4):
        s=-1 if n%2==0 else 1; tr=n>1; a=c(s*W*(.62 if not UR else .68),L*.6 if tr else -L*.5,H-.05); r=rt if tr else rf; h1=H*(.33 if tr else .24); dx,dy,dz=o['pe'][n]; p=PE0[n]+V3(dx,dy,dz)+V3(0,D.y*(.0 if not tr else .0),0); dob=o.get('dob',[0]*4)[n]
        alto=dz>.25 and not tr; ang=(.5+.5*dob) if tr else (.08-1.05*dob); te=p+V3(0,S(ang)*h1,Co(ang)*h1) if not alto else p+(a-p).normalized()*h1
        mx=(a-te).length; ll=max((H-h1-.045)*.56,mx*.515); j=ik(a,te,ll,ll,-1 if tr else 1)
        cap(a+V3(-s*.03,0,.02),j,r[0],r[1],'pelo'); cap(j,te,r[1]*.92,r[2],'pelo'); cap(te,p+V3(0,0,.02),r[2]*.95,r[3],'pata'); d=V3(0,-1,0) if not alto else ((p-te).normalized()+V3(0,-.6,0)).normalized()
        cap(p+V3(0,0,.005),p+d*r[3]*1.25,r[3]*1.12,r[3]*1.0,'pata'); g=2.2 if not UR else 2.5
        for w in(-1,0,1): b=p+d*r[3]*1.75+V3(w*r[3]*.72,0,.0); C(b,b+d*r[3]*(g-1.2)+V3(w*.01,0,-.035),r[3]*.3,.003,'garra',6)
        q.append((p,te,tr,s,j))
    # cabeça: gira por conta própria, olhando para a frente
    hd=o['hd']; HR_=Matrix.Rotation(-hd,3,'X')@Matrix.Identity(3); HR_=RZ@HR_; n0=c(0,-L*.74,H+(.09 if not UR else .12)); e_=max(0,pit); n1=n0+V3(0,-.2+.1*min(1,e_),(.13 if not UR else .06)+.18*min(1,e_)+o['hz']); n1=PV+D+RZ@(n1-PV-D) if tw else n1
    h=lambda x,y,z: n1+HR_@V3(x,y,z); bo=o['boca']
    cap(n0,n1,(.165 if not UR else .22),(.118 if not UR else .16),'pelo')
    if not UR:
        cap(h(0,.02,.01),h(0,-.05,.0),.128,.118,'pelo'); cap(h(0,-.1,.0),h(0,-.19,-.015),.072,.056,'claro'); [cap(h(k*.032,-.17,-.035),h(k*.036,-.13,-.04),.042,.045,'claro') for k in(-1,1)]; cap(h(0,-.05,.075),h(0,-.15,.045),.05,.036,'pelo'); [eli(h(k*.092,-.02,-.05),(.05,.055,.06),'claro') for k in(-1,1)]
        mj=lambda y,z:h(0,y,-.06+z-bo*.085*(-y)/.19); cap(mj(-.03,-.03),mj(-.16,-.03),.052,.036,'claro')
    else:
        cap(h(0,.03,.02),h(0,-.06,.01),.165,.15,'pelo'); cap(h(0,-.12,-.02),h(0,-.27,-.045),.092,.064,'claro'); cap(h(0,-.06,.1),h(0,-.2,.02),.06,.045,'pelo')
        mj=lambda y,z:h(0,y,-.1+z-bo*.1*(-y)/.24); cap(mj(-.04,-.02),mj(-.21,-.02),.066,.044,'claro')
    f=o['rab']; tp=[c(0,L*1.0,H+W*.5)]
    if not UR:
        # de costas o rabo erguido some atrás do próprio corpo: nas direções 3 e 5 ele fica mais baixo, e na 4 cai para o lado (CT)
        CV=(((0,.13,.0),(0,.13,.05),(0,.1,.1),(0,.04,.12),(0,-.04,.08)),((0,.14,-.03),(0,.15,-.02),(0,.14,.02),(0,.11,.07),(0,.04,.1)),((.08,.09,-.01),(.13,.06,-.04),(.13,.05,.0),(.1,.02,.08),(.03,.0,.12)))[CT]
        for k,(x,y,z) in enumerate(CV): tp.append(tp[-1]+V3(x+(.055 if CT<2 else .03)*S(f*TAU-k*.8),y,z))
        for k in range(5): cap(tp[k],tp[k+1],(.046,.042,.038,.036,.036)[k],(.042,.038,.036,.038,.026)[k],('pelo','pelo','dorso','pelo','crina')[k])
    else: eli(c(0,L*1.16,H+W*.35),(.07,.07,.07),'pelo')
    def pinta(p,n,tg):
        tg=tg.astype('<U8').copy(); e=tg=='pelo'; t0=tg.copy(); v=inv(p); nv=n@A(RZ@RX); cima=v[:,2]+.03*np.sin(v[:,1]*30+np.sin(v[:,0]*24)*2)
        tg[e&(v[:,2]<H-.07)&(nv[:,2]<-.5)&(np.abs(v[:,0])<.15)]='claro' if not UR else 'dorso'
        tr=v[:,1]>-L*.8
        tg[e&tr&(cima>H+W*(.62 if not UR else .8))]='dorso'
        lado=np.abs(v[:,0])>W*.5
        def risco(y0,z0,a,w,g_): u=(v[:,1]-y0); z=(v[:,2]-z0); q=(z-u*1.15); return (np.abs(((q/g_+.5)%1)-.5)<w)&(np.abs(q)<g_*1.5)&(np.abs(u*1.0+z*.8)<a)
        tg[(tg!='claro')&(t0=='pelo')&lado&risco(-L*.46,H-.0,.13,.17,.075)]='marca'
        fr=(np.linalg.norm(p-A(n1),axis=1)>(.2 if not UR else .27))&(v[:,1]<-L*.7)&(nv[:,1]<-.3); u=v[:,0]; q=(v[:,2]-(H-.03)-u*1.1); tg[(t0=='pelo')&fr&(np.abs(((q/.06+.5)%1)-.5)<.2)&(np.abs(q)<.09)&(np.abs(u)<.075)]='marca'
        return tg
    funde(pinta)
    # rosto
    z=1 if not UR else 1.25
    for s in(-1,1):
        if not UR:
            E(h(s*.056,-.122,.034),(.036,.026,.026),'olho'); E(h(s*.092,.02,.105),(.042,.028,.055),'pelo',(0,s*.35,0)); E(h(s*.092,-.002,.105),(.024,.012,.034),'crina',(0,s*.35,0))
            C(h(s*.045,-.185,-.05),h(s*.05,-.2,-.205),.021,.003,'dente',7); [tufo(h(s*.1,-.01,-.03-j*.035),HR_@V3(s*.8,.35,-.5),.13,.032,'claro',j%2) for j in range(3)]
            C(mj(-.15,0)+HR_@V3(s*.03,0,.0),mj(-.15,0)+HR_@V3(s*.032,-.005,.05),.012,.002,'dente',5); tufo(h(s*.03,-.1,.065),HR_@V3(s*.9,.15,.35),.09,.02,'crina',4)
        else:
            E(h(s*.072,-.158,.05),(.036,.028,.028),'olho'); E(h(s*.135,.03,.13),(.05,.032,.052),'pelo'); E(h(s*.135,.004,.13),(.028,.014,.03),'crina'); C(h(s*.05,-.25,-.075),h(s*.054,-.265,-.17),.02,.003,'dente',7); C(mj(-.2,0)+HR_@V3(s*.036,0,.01),mj(-.2,0)+HR_@V3(s*.04,-.01,.075),.017,.002,'dente',5); tufo(h(s*.04,-.13,.1),HR_@V3(s*.9,.1,.3),.1,.026,'crina',4)
    E(h(0,-.243 if not UR else -.325,.0 if not UR else -.02),(.03*z,.02*z,.022*z),'focinho')
    if bo>.35: E(mj(-.09 if not UR else -.13,.022),(.036*z,.07*z,.014),'lingua'); E(h(0,-.09 if not UR else -.12,-.06 if not UR else -.1),(.045*z,.07*z,.012+.02*bo),'boca')
    # juba azul-escura, como o cabelo dele, descendo pelo dorso
    for r_ in range(5 if not UR else 6):
        u=r_/(4 if not UR else 5); o_=n1.lerp(n0,min(1,u*1.5)) if u<.67 else n0.lerp(c(0,-L*.2,H+W*.6),(u-.67)*3); ra=(.1+.05*u) if not UR else (.13+.09*u)
        for k in range(9 if not UR else 11):
            a=(-1.8 if not UR else -1.9)+k*((3.6/8) if not UR else .38); d=V3(S(a),0,Co(a)); tufo(o_+V3(0,.03,0)+V3(d.x*ra,0,d.z*ra*(1 if not UR else .95)),V3(d.x*.6,1,.12+d.z*.25-(.5 if abs(a)>1.4 else 0)),(.19 if not UR else .21)*(1.15 if abs(a)<.5 else 1),.045 if not UR else .06,'crina2' if (k+r_)%3==0 else 'crina',10+r_*2+k%2,.12)
    for k in range(5 if not UR else 6): y=-L*.15+k*L*.17; tufo(c(.012*(-1)**k,y,H+W*(1.0 if not UR else 1.12)),c(0,y+1,H+W+.45)-c(0,y,H+W),.15 if not UR else .19,.036 if not UR else .05,'crina' if k%2 else 'crina2',40+k%2,.1)
    if UR:   # pelo grosso nos lados e nas ancas
        for s in(-1,1):
            for a_ in range(3):
                for b_ in range(6): tufo(c(s*W*(.98+.05*(a_==1)),-L*.5+b_*L*.24,H+W*(.55-.5*a_)),RZ@(RX@V3(s*.35,.55,-.8)),.15,.05,('pelo','dorso','crina2')[(a_+b_)%3],60+(a_+b_)%2,.0)
    if UR: [tufo(c(s*W*1.05,-L*.62+j*.08,H-.02+.05*j),V3(s*.5,.5,-.8),.17,.045,'dorso',50+j%2,.0) for s in(-1,1) for j in range(3)]
    for a in[-2.5+k_*.5 for k_ in range(11)]:   # lua crescente na testa
        ra=.04*z; w=.017*z*max(.25,1-abs(a)/2.9); cc=h(0,-.1 if not UR else -.125,.1 if not UR else .135); E(cc+HR_@V3(ra*S(a),-ra*Co(a)*.45*-1-.01,-ra*Co(a)*.9),(w,w*.8,w),'marca')
Q_=[('p',i) for i in range(4)]+[('c',i) for i in range(6)]+[('a',i) for i in range(5)]+[('e',i) for i in range(5)]+[('u',i) for i in range(4)]
FU=[('p',0),('c',1),('c',4),('a',1),('a',2),('a',3),('e',0),('e',1),('e',2),('e',3),('u',2)] if T_ else Q_; DS=[int(x) for x in os.environ['DIRS'].split(',')] if 'DIRS' in os.environ else (0,1,2,4) if T_ else range(8); cels={}; CT=0; GR=[[d for d in DS if (0 if UR else {3:1,5:1,4:2}.get(d,0))==g] for g in(0,1,2)]
for q_ in FU:
  for CT in(0,1,2):
    if not GR[CT]: continue
    [bpy.data.objects.remove(o) for o in VIV]; VIV.clear(); PR.clear(); fera(*q_); solta()
    for d in GR[CT]: R.rotation_euler=(0,0,math.radians(45*d)); bpy.context.view_layer.update(); cels[d,q_]=leve(sc,PX,CORES,BR,ss=SS,idm=idm,tmp=f'/tmp/fo_{NOME}.png')
if T_: V=Image.new('RGBA',(PX*len(FU),PX*len(DS)),(96,130,72,255)); [V.alpha_composite(Image.fromarray(cels[d,q_]),(i*PX,j*PX)) for i,q_ in enumerate(FU) for j,d in enumerate(DS)]; V.save(f'/tmp/fo_{NOME}_t.png')
else:
    W_=Image.open(f'fen_{NOME}.png').convert('RGBA') if 'DIRS' in os.environ else Image.new('RGBA',(PX*12,PX*16)); [W_.paste(Image.fromarray(cels[d,q_]),(i%12*PX,(d*2+i//12)*PX)) for i,q_ in enumerate(FU) for d in DS]; W_.save(f'fen_{NOME}.png'); print('pe',round(PX/2+Z0*PP*Co(math.radians(40))))
print('OK',NOME,flush=True)
