"""Humanoides inimigos em low poly liso, com o mesmo corpo dos moradores (povo5). QUEM=bandido,rei_g python3 bando5.py -> q/<nome>/<n>.png e _m.png
n = quadro*8+direção; quadros: 0-5 corre, 6-9 golpe, 10 caído, 11-14 parado. '_g' = versão grande (1,7x)."""
import sys,os; sys.path.insert(0,'/home/claude/povo5'); import povo as PV_
PV_.CL+=['luz','dente']; PV_.N.update({c:i for i,c in enumerate(PV_.CL)}); PV_.CLARO['luz']=1.2
from povo import *; import gera as GE; from gera import *; import json,time
O_=os.environ.get('SAIQ','/home/claude/mobs5/q/'); AM=int(os.environ.get('AM','24')); bx1=lambda p,i=0:[('head',1.)] if p[2]>1.44 else [('head',.4),('spine_03',.6)]
def pon(a,b,r,cl,o,n=5,ra=.05): return membro(a,b,[(0,r,r),(1,r*ra,r*ra)],n,N[cl],o,tampa=(1,1))
class Mob(Gente):
    def roupas(s):
        super().roupas()
        if 'capa' in s.PC: s.PC['capa'].P=[p+V(0,.022*np.clip((1.42-p[2])/.12,0,1) if p[1]>.03 else 0,0)+V(0,.16*np.clip((1.0-p[2])/.55,0,1) if p[1]>.03 and s.k.get('saia')!='robe' else 0,0) for p in s.PC['capa'].P]
    def cabeca(s):
        k=s.k; super().cabeca(); f=k.get('face')
        if f in('caveira','sombra','saco','mumia','fera','kob','drag'):
            m=M(); bo=N['pele']; e=N['escuro']; cz=lambda x,d,z,a,b,c,cl,ch=.008,R=None: m.junta(caixa(W(x,d,z),(a*S,b*S,c*S),N[cl],'head',ch,R) if R is not None else caixa(W(x,d,z),(a*S,b*S,c*S),N[cl],'head',ch))
            if f=='caveira':
                s.PC['nuca']=s.L([(326,34,50,40,-10),(300,82,96,84,-14),(256,104,122,118,-20),(200,106,124,116,-20),(150,92,112,92,-16),(118,70,104,60,-6)],'pele'); cz(0,66,72,58,52,26,'pele',.012); cz(0,112,108,44,18,16,'dente',.003)
                for l in(1,-1): cz(l*44,104,190,30,12,30,'escuro',.010); cz(l*44,115,188,12,6,13,'olho',.004); cz(l*82,60,138,18,46,14,'pele',.006)
                cz(0,113,146,12,8,18,'escuro',.004); [cz(x,130,108,3,4,17,'escuro',.0005) for x in(-28,-10,10,28)]
            if f=='sombra':
                s.PC['nuca']=s.L([(320,40,50,40,-10),(250,96,96,100,-20),(150,92,96,100,-20),(60,86,122,80,-20),(-30,64,100,70,-14)],'escuro')
                for l in(1,-1): cz(l*40,92,176,24,8,12,'olho',.004,CB.giro('y',l*14))
            if f=='saco':
                s.PC['nuca']=s.L([(330,40,52,46,-10),(290,96,108,100,-14),(210,116,132,124,-16),(120,108,126,112,-14),(50,74,90,76,-8),(20,58,66,60,-6),(-30,92,100,90,-6)],'pele'); 
                for l in(1,-1): cz(l*46,124,196,26,8,26,'escuro',.010); cz(l*46,131,194,10,6,10,'olho',.003)
                cz(0,122,112,62,6,7,'escuro',.002); [cz(x,127,112,4,5,17,'escuro',.001) for x in(-48,-24,0,24,48)]; cz(60,96,262,30,20,26,'sob',.004,CB.giro('y',18))
            if f=='mumia':
                R0=[(330,40,52,46,-10),(290,96,108,100,-14),(210,110,124,120,-18),(120,96,116,104,-16),(50,66,84,70,-10)]; s.PC['nuca']=s.L(R0,'pele'); cz(8,112,190,84,14,18,'escuro',.006); cz(-40,124,190,16,6,10,'olho',.003); cz(48,124,190,16,6,10,'olho',.003)
                for z,q in((272,8),(236,-7),(140,10),(96,-9),(52,6)): rx=np.interp(z,[r[0] for r in R0][::-1],[r[1] for r in R0][::-1]); m.junta(anel(W(0,2,z),rx*S*1.02,(rx+14)*S*1.02,.012,10,4,N['sob'],'head',X=V(math.cos(math.radians(q)),0,math.sin(math.radians(q))),Y=V(0,1,0),gz=.004))
            if f in('fera','kob','drag'):
                L={'fera':1.,'kob':.92,'drag':1.15}[f]; g={'fera':1.,'kob':.86,'drag':1.}[f]; R=[(d,w*g,h*g,z) for d,w,h,z in((40,96,84,176),(110,74,62,150),(190,50,42,134),(248,44,36,128),(268,30,24,126))]
                s.PC['nuca']=s.L([(318,34,46,40,-14),(290,84,92,90,-18),(230,110,116,116,-22),(160,106,104,112,-24),(90,84,60,96,-24)],'pele')
                sn=lambda R,cl:loft([dict(c=W(0,40+(d-40)*L,z),rx=w*S,rf=h*S,rb=h*S,X=V(1,0,0),Y=V(0,0,-1),p=2.6) for d,w,h,z in R],8,N[cl],'head',tampa=(1,1))
                m.junta(sn(R,'pele')); m.junta(sn([(60,66*g,20,104*g),(160,44*g,16,86*g),(232,32*g,12,84*g)],'sob' if f!='kob' else 'pele')); fx=40+(268-40)*L
                cz(0,fx-2,146,20,16,14,'escuro',.004) if f!='drag' else [cz(l*18,fx-8,150,6,10,6,'escuro',.002) for l in(1,-1)]
                for l in(1,-1): cz(l*62*g,92,206,16,18,16,'olho',.005); cz(l*60*g,84,232,30,34,10,'cab',.004,CB.giro('y',l*20)); m.junta(pon(W(l*30*g,fx-26,112),W(l*32*g,fx-22,56),.011,'dente','head',4)); m.junta(pon(W(l*34*g,fx-70*L,110),W(l*36*g,fx-70*L,74),.009,'dente','head',4))
                if f!='drag':
                    for l in(1,-1): q=1. if f=='fera' else 1.35; a=W(l*70,-20,280); b=W(l*(92 if f=='fera' else 210),-46,400 if f=='fera' else 350); m.junta(membro(a,b,[(0,.032*q,.018),(.35,.034*q,.018),(1,.003,.003)],5,N['pele'],'head',tampa=(1,1)))
                if f=='fera':
                    for a in np.linspace(.7,TAU-.7,9): m.junta(pon(W(math.sin(a)*96,math.cos(a)*80-26,200-20*math.cos(a)),W(math.sin(a)*176,math.cos(a)*150-50,60),.050,'cab','head',4))
                    [m.junta(pon(W(0,60-50*j,316-10*j),W(0,-10-62*j,388-22*j),.034,'cab','head',4)) for j in range(4)]
                if f=='drag':
                    for l in(1,-1): m.junta(tubo([W(l*66,-20,290),W(l*104,-110,356),W(l*108,-190,452)],[.030,.022,.003],6,N['dente'],'head',ref=V(0,0,1))); m.junta(pon(W(l*96,-20,140),W(l*170,-96,130),.022,'cab','head',4))
                    [m.junta(pon(W(0,40-56*j,316-20*j),W(0,-40-62*j,382-34*j),.026,'cab','head',4)) for j in range(4)]
            s.PC.pop('orelha_l',0); s.PC.pop('orelha_r',0); s.PC['rosto']=m
            if f in('fera','kob','drag'):   # pescoço grosso, que entra na cabeça e no peito
                w=k['larg']; s.PC['pescoco']=loft([dict(c=c_,rx=r_,ry=r_,p=2.4) for c_,r_ in((V(0,.05,1.27),.13*w),(V(0,.03,1.36),.115*w),(V(0,.02,1.44),.098*w**.6),(V(0,.0,1.54),.085))],8,N['pele'],lambda p,i=0:[('spine_03',1.)] if p[2]<1.40 else [('spine_03',.5),('head',.5)] if p[2]<1.5 else [('head',1.)],tampa=(1,1))
        if k.get('coroa'):
            c='ouro'; m=s.L([(296,112,130,120,-20),(262,120,140,130,-22),(258,114,134,124,-22)],c)
            for j in range(8): a=TAU*j/8; m.junta(pon(W(math.sin(a)*114,math.cos(a)*130-18,284),W(math.sin(a)*130,math.cos(a)*146-20,392 if j%2==0 else 344),.024,c,'head',4))
            m.junta(caixa(W(0,122,278),(16*S,8*S,18*S),N['luz'],'head',.005)); s.add('coroa',m)
        if k.get('mascara'): s.add('mascara',s.L([(142,108,158,100,-14),(104,104,184,98,-18),(30,86,160,84,-14),(-26,60,84,60,-10)],'sob'))
        if k.get('chifres'):
            m=M(); [m.junta(tubo([W(l*88,10,280),W(l*170,0,330),W(l*190,20,440)],[.032,.022,.003],6,N['dente'],'head',ref=V(0,-1,0))) for l in(1,-1)]; s.add('chifres',m)
        if k.get('vela'): m=membro(W(0,10,300),W(0,10,392),[(0,.034,.034),(1,.028,.028)],6,N['dente'],'head',tampa=(1,1)); m.junta(membro(W(0,10,388),W(0,10,470),[(0,.010,.010),(.35,.022,.022),(1,.002,.002)],5,N['luz'],'head',tampa=(1,1))); s.add('vela',m)
        if k.get('visor'): m=caixa(W(0,136,190),(70*S,10*S,10*S),N['escuro'],'head',.003); m.junta(s.L([(222,112,146,120,-22),(60,96,140,104,-20),(20,70,110,80,-14)],'aco')); s.add('visor',m)
    def extras(s):
        k=s.k; w=k['larg']; a=k.get('arma'); k2=dict(k); 
        if a not in('machado','cajado'): k['arma']=None
        super().extras(); k['arma']=a; s.arma=a; f=k.get('face'); J=s.J
        def lam(z0,z1,l,o='ARMA',cur=0): return membro((0,0,z0),(cur,0,z1),[(0,l,.012),(.75,l*.92,.011),(1,.002,.002)],4,N['aco'],o,tampa=(1,1),ref=V(0,1,0))
        def esp(o,L=.80,l=.040): m=membro((0,0,-.09),(0,0,.08),[(0,.017,.017),(1,.017,.017)],6,N['couro'],o,tampa=(1,1)); m.junta(caixa((0,0,.095),(.105,.020,.018),N['ouro'],o,.006)); m.junta(caixa((0,0,-.105),(.024,.024,.024),N['ouro'],o,.008)); m.junta(lam(.11,.11+L,l,o)); return m
        if a=='espada': s.add('arma',esp('ARMA',.80 if not k.get('nobre') else .95,.042))
        if a=='adagas': s.add('arma',esp('ARMA',.36,.032)); s.add('arma2',esp('ARMA2',.36,.032))
        if a=='adaga': s.add('arma',esp('ARMA',.38,.034))
        if a=='maca':
            m=membro((0,0,.62),(0,0,-.26),[(0,.022,.022),(1,.026,.026)],6,N['madeira'],'ARMA',tampa=(1,1)); m.junta(loft([dict(c=(0,0,.70+z),rx=r,ry=r) for z,r in((.14,.05),(.09,.115),(0,.140),(-.09,.115),(-.14,.05))],8,N['aco'],'ARMA',tampa=(1,1)))
            for q in range(6): an=TAU*q/6; d=V(math.cos(an),math.sin(an),.0); m.junta(pon(V(0,0,.70)+d*.12,V(0,0,.70)+d*.23,.034,'ouro','ARMA',4))
            m.junta(pon(V(0,0,.82),V(0,0,.96),.034,'ouro','ARMA',4)); s.add('arma',m)
        if a=='picareta':
            m=membro((0,0,.52),(0,0,-.26),[(0,.020,.020),(1,.022,.022)],6,N['madeira'],'ARMA',tampa=(1,1)); [m.junta(tubo([V(0,0,.50),V(l*.17,0,.48),V(l*.33,0,.36)],[.036,.028,.003],4,N['aco'],'ARMA',ref=V(0,1,0))) for l in(1,-1)]; m.junta(caixa((0,0,.50),(.045,.036,.045),N['couro'],'ARMA',.008)); s.add('arma',m)
        if a=='lanca2':
            m=membro((0,0,.80),(0,0,-.80),[(0,.018,.018),(1,.018,.018)],6,N['madeira'],'ARMA',tampa=(1,1)); m.junta(membro((0,0,.76),(0,0,1.18),[(0,.024,.024),(.18,.026,.020),(.30,.066,.016),(1,.002,.002)],4,N['aco'],'ARMA',tampa=(1,1))); [m.junta(tubo([V(l*.02,0,.80),V(l*.12,0,.84),V(l*.13,0,.98)],[.018,.014,.002],4,N['aco'],'ARMA',ref=V(0,1,0))) for l in(1,-1)]; s.add('arma',m)
        if a=='arco':
            P=[V(0,.20,-.56),V(0,.06,-.40),V(0,-.03,-.16),V(0,-.03,.16),V(0,.06,.40),V(0,.20,.56)]; m=tubo(P,[.008,.020,.024,.024,.020,.008],5,N['madeira'],'ARMA2',ref=V(1,0,0)); meio=V(0,.20,0); c1=membro(P[0],meio,[(0,.005,.005),(1,.005,.005)],4,N['dente'],'ARMA2',tampa=(1,1)); c2=membro(meio,P[-1],[(0,.005,.005),(1,.005,.005)],4,N['dente'],'ARMA2',tampa=(1,1))
            for c_ in(c1,c2): c_.B=[[('CORDA',1.)] if abs(p[2])<.05 else b for p,b in zip(c_.P,c_.B)]; m.junta(c_)
            fl=membro(V(0,.18,0),V(0,-.52,0),[(0,.009,.009),(1,.009,.009)],4,N['madeira'],'CORDA',tampa=(1,1),ref=V(0,0,1)); fl.junta(membro(V(0,-.50,0),V(0,-.62,0),[(0,.028,.028),(1,.002,.002)],4,N['aco'],'CORDA',tampa=(1,1),ref=V(0,0,1))); fl.junta(membro(V(0,.20,0),V(0,.08,0),[(0,.030,.006),(1,.020,.005)],4,N['sob'],'CORDA',tampa=(1,1),ref=V(0,0,1))); fl.B=[[('FLECHA',1.)]]*len(fl.P); s.add('flecha',fl); s.add('arma',m)
            m=membro((-.10,.21,1.02),(.10,.23,1.44),[(0,.052,.052),(1,.064,.064)],6,N['couro'],'spine_03',tampa=(1,1)); [m.junta(membro((.09+x,.23+y,1.42),(.125+x,.235+y,1.60),[(0,.008,.008),(.6,.008,.008),(.62,.026,.010),(1,.022,.008)],4,N['sob'],'spine_03',tampa=(1,1))) for x,y in((-.03,0),(.02,.03),(.03,-.02))]; s.add('aljava',m)
        if k.get('escudo'):
            c,p=J['lowerarm_l'][0],J['lowerarm_l'][1]; d=un(p-c); o=c+(p-c)*.55+V(.075,0,0); X=V(0,1,0); Z=-d; Nn=un(np.cross(X,Z)); Nn=Nn*np.sign(Nn[0]); r=.27*k['escudo']
            m=loft([dict(c=o+Nn*h,rx=r*q,ry=r*q*1.12,X=X,Y=Z) for h,q in((0,.97),(.012,1.),(.034,.95),(.050,.55))],8,N['roupa' if f!='caveira' else 'madeira'],'lowerarm_l',tampa=(1,1),fase=.5); m.junta(anel(o+Nn*.018,r*.93,r*1.05,.018,8,4,N['aco'],'lowerarm_l',X=X,Y=Z,gz=.012)); m.junta(loft([dict(c=o+Nn*h,rx=q,ry=q,X=X,Y=Z) for h,q in((.045,.075),(.070,.060),(.085,.025))],6,N['ouro'],'lowerarm_l',tampa=(1,1))); s.add('escudo',m)
        T=s.T; r_=lambda z:s.raio(z,T); vt=lambda z,g,cl,h,q=0,o=None: anel((0,.008,z),1.,1.,.01,10,4,N[cl],o)
        def cinta(z,cl,h=.022,g=.010,inc=0):   # faixa em volta do tronco
            R=[]
            for dz,e in((h,-.004),(h*.8,g),(-h*.8,g),(-h,-.004)): rx,rf,rb=r_(min(1.38,z+dz)); R.append(dict(c=(0,.008,z+dz),rx=rx+e,rf=rf+e,rb=rb+e,p=2.5,X=V(math.cos(inc),0,math.sin(inc)),Y=V(0,1,0)))
            return loft(R,8,N[cl],s.btr,tampa=(1,1))
        if f=='caveira':
            m=M(); [m.junta(cinta(z,'pele',.020,.014)) for z in(1.335,1.265,1.195,1.125)]; m.junta(caixa((0,.008-r_(1.23)[1]-.016,1.235),(.022,.012,.13),N['pele'],'spine_03',.006)); [m.junta(caixa((0,.05,z),(.040,.045,.024),N['pele'],s.btr(V(0,0,z)),.008)) for z in(1.06,1.0)]; s.add('costelas',m)
        if f=='mumia':
            m=M(); [m.junta(cinta(z,'sob',.020,.010,q)) for z,q in((1.33,.10),(1.25,-.12),(1.17,.10),(1.09,-.10),(1.02,.08))]; s.add('faixas',m)
            for pc,o,q0,q1 in(('upperarm','upperarm',.3,.9),('lowerarm','lowerarm',.2,.95),('thigh','thigh',.45,.95),('calf','calf',.2,.9)):
                a_,b_=J[pc+'_l']; m=M(); rr=(.066 if 'arm' in pc else .088); [m.junta(membro(a_+(b_-a_)*(u-.05),a_+(b_-a_)*(u+.05),[(0,rr*.95,rr*.95),(.2,rr*1.12,rr*1.12),(.8,rr*1.12,rr*1.12),(1,rr*.95,rr*.95)],6,N['sob'],o+'_l',tampa=(1,1))) for u in np.linspace(q0,q1,3)]; s.dup('fx_'+pc,m)
            s.dup('tira',membro(J['lowerarm_l'][1],J['lowerarm_l'][1]+V(.03,.10,-.28),[(0,.030,.008),(1,.012,.005)],4,N['sob'],'lowerarm_l',tampa=(1,1)))
        if f=='saco':
            a_,b_=J['lowerarm_l']; c_,d_=J['calf_l']; m=M(); [m.junta(pon(b_+V(math.sin(q)*.03,math.cos(q)*.03,.05),b_+V(math.sin(q)*.12,math.cos(q)*.12,-.05+.02*math.sin(3*q)),.024,'palha','lowerarm_l',4)) for q in np.arange(0,TAU,TAU/6)]; [m.junta(pon(d_+V(math.sin(q)*.05,math.cos(q)*.05,.16),d_+V(math.sin(q)*.13,math.cos(q)*.13,.02),.026,'palha','calf_l',4)) for q in np.arange(0,TAU,TAU/6)]; s.dup('palhas',m)
            m=M(); [m.junta(pon(V(math.sin(q)*.09,math.cos(q)*.08,1.39),V(math.sin(q)*.25*w,math.cos(q)*.20,1.30),.036,'palha','spine_03',4)) for q in np.arange(0,TAU,TAU/9)]; m.junta(caixa((.07,.008-r_(1.2)[1]-.008,1.19),(.045,.010,.045),N['sob'],'spine_03',.003,CB.giro('y',14))); s.add('gola2',m)
        if f in('kob','drag','fera'):
            q=dict(kob=(.050,'pele'),drag=(.085,'pele'),fera=(.060,'cab'))[f]; r=q[0]; P=[V(0,.10,.92),V(0,.26,.80),V(0,.44,.62),V(0,.62,.52),V(0,.80,.50)] if f!='fera' else [V(0,.10,.94),V(0,.26,.84),V(0,.42,.66),V(0,.54,.50),V(0,.60,.36)]; g=(1,.9,.66,.4,.05) if f!='fera' else (.7,1.3,1.6,1.2,.05); s.add('cauda',tubo(P,[r*x for x in g],6,N[q[1]],'pelvis',ref=V(1,0,0)))
            if f=='drag': m=M(); [m.junta(pon(P[j]+V(0,0,r*g[j]*.6),P[j]+V(0,.05,r*g[j]+.07),.026,'cab','pelvis',4)) for j in range(1,4)]; [m.junta(pon(V(0,.10+.01*j,1.36-.1*j),V(0,.22+.01*j,1.42-.1*j),.030,'cab','spine_03' if j<2 else 'spine_01',4)) for j in range(4)]; s.add('crista',m)
            if f=='fera':
                m=M(); [m.junta(pon(V(math.sin(q)*.17*w,.02+math.cos(q)*.12,1.36),V(math.sin(q)*.30*w,.05+math.cos(q)*.24,1.16),.075,'cab','spine_03',4)) for q in np.arange(0,TAU,TAU/9)]; s.add('juba',m); a_,b_=J['lowerarm_l']; m=M(); [m.junta(pon(a_+(b_-a_)*u+V(.03,.02,0),a_+(b_-a_)*u+V(.13,.10,-.06),.034,'cab','lowerarm_l',4)) for u in(.1,.4,.7)]; s.dup('tufo',m)
            if f in('fera','drag'):
                h0=J['PEG_l']; m=M(); [m.junta(pon(h0+V(.0,-.045+.030*j,-.03),h0+V(-.01,-.075+.042*j,-.13),.013,'dente','hand_l',4)) for j in range(4)]; s.dup('garra',m) if a is None else None
                px=J['foot_l'][0][0]; m=M(); [m.junta(pon(V(px+x,-.20,.035),V(px+x*1.2,-.30,.012),.020,'dente','ball_l',4)) for x in(-.045,0,.045)]; s.dup('unha',m)
        if k.get('asas'):
            for l,n_ in((1,'l'),(-1,'r')):
                v=lambda x,y,z:V(l*x,y,z); o='spine_03'; A=[v(.07,.13,1.34),v(.42,.30,1.72),v(.98,.40,1.50),v(.78,.36,1.18),v(.62,.33,.92),v(.42,.28,1.02),v(.24,.22,.88),v(.08,.14,1.06)]; m=M()
                for q in(0,1):
                    I=[m.v(p+V(0,.008*(1 if q else -1),0),[(o,1.)]) for p in A]; [m.f(((I[x],I[y],I[z]) if (q==0)==(l>0) else (I[z],I[y],I[x])),[cel(N['capa'],.5,.5)]*3) for x,y,z in((0,1,7),(1,6,7),(1,5,6),(1,4,5),(1,3,4),(1,2,3))]
                for x,y,ra,rb in((0,1,.038,.030),(1,2,.028,.004),(1,3,.018,.004),(1,4,.018,.004),(1,6,.018,.004)): m.junta(membro(A[x],A[y],[(0,ra,ra),(1,rb,rb)],5,N['cab'],o,tampa=(1,1)))
                m.junta(pon(A[1],A[1]+V(0,0,.12),.022,'dente',o,4)); s.add('asa_'+n_,m)
        if k.get('espinhos'): om=J['upperarm_l'][0]; m=M(); [m.junta(pon(om+V(.02+.05*j,y,.09-.02*j),om+V(.07+.09*j,y*1.6,.24-.05*j),.032,'dente',[('clavicle_l',.36),('upperarm_l',.64)],4)) for j,y in((0,0),(1,-.05),(1,.05))]; s.dup('espinho',m)
        if k.get('tabardo'): m=s.tira(T[:-1]+(s.S or [T[-1]]),lambda z:[x*.085*w for x in(-1,-.4,.4,1)],[1.30,1.18,1.06,.96,.84,.70],k['tabardo'],.030,lambda p,i=0:s.btr(p) if p[2]>.96 or not s.S else s.bs(p)); s.add('tabardo',m)
        if k.get('saia') in('robe','vestido'):
            s.PC.pop('perna_l',0); s.PC.pop('perna_r',0)
            for n in('saia','barra','tabardo','avental'):
                if n in s.PC: s.PC[n].B=[[(b.replace('thigh_','sai_'),w_) for b,w_ in B] for B in s.PC[n].B]
        if k.get('manto2'): s.add('manto2',loft([dict(c=(0,.008,z),rx=a_*w,rf=b_,rb=c_,p=2.4) for z,a_,b_,c_ in((1.41,.09,.075,.09),(1.37,.20,.125,.15),(1.27,.27,.165,.19),(1.17,.29,.180,.21),(1.165,.27,.165,.19))],10,N[k['manto2']],[('spine_03',1.)]))
NU=dict(manga='nua',gola=0)
TIPOS=dict(
 bandido=dict(chapeu='capuz',mascara=1,cabelo='curto',saia='tunica',faixa='couro',bracel='couro',arma='espada',extra='bolsa',ombreira='couro',cfriso='sob',cano=.2),
 bandida=dict(sexo='m',alt=.97,cabelo='longo',mascara=1,saia='curta',faixa='couro',bracel='sob',cano=.05,arma='adagas',extra='bolsa',cinto=1),
 bruto=dict(alt=1.12,larg=1.32,braco=1.6,perna=1.25,cabelo='careca',barba='cheia',manga='nua',tronco='roupa',gola=0,ombreira='aco',cfriso='couro',espinhos=1,bracel='couro',faixa='couro',saia='tunica',arma='maca',barriga=.3),
 arqueiro=dict(chapeu='capuz',barba='curta',cabelo='curto',saia='curta',bracel='couro',cano=.1,arma='arco',faixa='couro',alt=1.02),
 feiticeiro=dict(face='sombra',chapeu='capuz',chifres=1,saia='robe',cano=.80,manga='larga',manto2='sob',arma='cajado',tabardo='sob',alt=1.06),
 cultista=dict(face='sombra',chapeu='capuz',saia='robe',cano=.80,manga='larga',arma='adaga',tabardo='sob',cbarra='sob',alt=1.02),
 cavaleiro=dict(chapeu='elmo',visor=1,peito='aco',ombreira='aco',bracel='aco',cbota='aco',cano=.05,mao='aco',ccalca='calca',arma='espada',escudo=1.15,saia='curta',tabardo='roupa',larg=1.12,braco=1.25,alt=1.08,cabelo='curto'),
 capitao=dict(cabelo='curto',barba='cheia',peito='aco',ombreira='aco',bracel='couro',cano=.05,capa=.60,arma='espada',nobre=1,larg=1.10,braco=1.22,alt=1.09,mao='couro',faixa='ouro'),
 esqueleto=dict(face='caveira',cabelo='careca',orelhav=0,tronco='escuro',manga='nua',gola=0,larg=.92,braco=.52,perna=.56,saia='curta',csaia='sob',ccalca='pele',cbota='roupa',cano=.5,ombreira='aco',cfriso='couro',arma='espada',escudo=1.,alt=1.03,cbarra='sob'),
 mumia=dict(face='mumia',cabelo='careca',orelhav=0,manga='longa',cmanga='pele',punho='pele',tronco='pele',peito=0,gola=0,ccalca='pele',cbota='pele',saia='curta',csaia='sob',cbarra='ouro',ccinto='ouro',alt=1.05,braco=.95),
 espantalho=dict(face='saco',cabelo='careca',orelhav=0,chapeu='palha',manga='longa',saia='tunica',gola=0,mao='palha',cbota='palha',cano=.6,braco=.85,perna=.85,arma='machado',alt=1.07),
 kobold=dict(face='kob',cabelo='careca',vela=1,alt=.80,larg=.96,braco=.95,cabeca=1.1,manga='curta',saia='curta',faixa='couro',bracel='couro',arma='picareta',extra='bolsa',cano=.2),
 draconato=dict(face='drag',cabelo='careca',asas=1,larg=1.24,braco=1.45,perna=1.25,alt=1.10,tronco='pele',manga='nua',gola=0,ombreira='aco',bracel='aco',saia='tunica',arma='lanca2',cbota='pele',ccinto='couro',tabardo=None),
 lobisomem=dict(face='fera',cabelo='careca',larg=1.36,braco=1.65,perna=1.25,alt=1.15,tronco='pele',manga='nua',gola=0,saia='curta',csaia='calca',cbarra='calca',ccalca='pele',cbota='pele',cano=.6,bracel=None),
 rei=dict(coroa=1,cabelo='longo',barba='longa',saia='robe',cano=.80,manga='larga',ombreira='ouro',capa=.14,arma='espada',nobre=1,larg=1.08,braco=1.15,alt=1.10,tabardo='sob',extra='colar'),
 rainha=dict(sexo='m',coroa=1,cabelo='longuissimo',saia='vestido',cano=.80,manga='larga',arma='cajado',alt=1.06,extra='colar',tabardo='sob'))
ATQ=dict(espada=('Sword_Attack',(.10,.24,.45,.60)),adaga=('Sword_Attack',(.10,.24,.45,.60)),adagas=('Sword_Attack',(.10,.24,.45,.60)),cajado=('Sword_Attack',(.10,.24,.45,.60)),lanca2=('Sword_Attack',(.10,.24,.45,.60)),maca=('TreeChopping_Loop',(.62,.12,.36,.48)),machado=('TreeChopping_Loop',(.62,.12,.36,.48)),picareta=('TreeChopping_Loop',(.62,.12,.36,.48)))
def empunha(h,G,l,osso,incl=.45,rz=None):   # arma presa na mão, apontando um pouco para a frente do punho
    c,zz=h.peg(l); o=h.T['spine_03'][0]; z=rz if rz is not None else un(zz*(1-incl)+un(h.T['lowerarm_'+l][0]@un(h.J['lowerarm_'+l][1]-h.J['lowerarm_'+l][0]))*incl); X=np.cross(V(0,1,0),z); X=un(X if np.linalg.norm(X)>.05 else V(1,0,0)); Y=np.cross(z,X); h.T[osso]=(np.stack([X,Y,z],1),c)
def pose(h,G,q):   # 0-5 corre, 6-9 golpe, 10 caído, 11-14 parado
    k=G.k; a=k.get('arma'); vest=k.get('saia') in('vestido','robe'); mu=k.get('face')=='mumia'; andando=q<6; gol=6<=q<10
    if andando: ac='Zombie_Walk_Fwd_Loop' if mu else 'Jog_Fwd_Loop'; x=q/6
    elif gol:
        ac,t=ATQ.get(a,('Zombie_Scratch',(.12,.30,.50,.72))); x=t[q-6]
        if a=='arco': ac='Idle_Loop'; x=0
        if k.get('face')=='fera' : ac='Zombie_Scratch'
    elif q==10: ac='Death01'; x=.98
    else: ac='Zombie_Idle_Loop' if mu else 'Idle_Loop'; x=(q-11)/4
    T=h.pose(ac,x*(len(MOV[ac])-1)); h.tr=T['spine_03'][0]; ab=0 if gol and a!='arco' or q==10 else 1
    for l,g in(('l',-1),('r',1)): R=T['spine_03'][0]@giro('y',g*(-7*ab+34*max(0,k['braco']-1)*(.6 if ab else .35)+(6 if vest and ab else 0)+(6 if k.get('ombreira') and ab else 0)))@T['spine_03'][0].T; h.gira('upperarm_'+l,R)
    if vest and q!=10 or q>10:
        for l in'lr':
            p_=h.p('foot_'+l,h.J['foot_'+l][0]); z0=h.J['foot_'+l][0][2]; F=h.T['foot_'+l][0]; f0=un(F@V(0,-1,0)); A,b,c=(-.07,.30,.22) if vest and andando else (-.06,.25,0) if vest else (0,.42 if k['larg']<1.2 else .7,0); h.perna(l,V(p_[0],A+p_[1]*b,z0+max(0,p_[2]-z0)*c),rot(V(0,-1,0),un(V(f0[0],f0[1],f0[2]*(.2 if andando else 0)))))
        if q>10 or vest: dz=min(h.p('ball_'+l,h.J['ball_'+l][0])[2] for l in'lr')-.035; h.T={b:(A,t-V(0,0,dz if not andando else 0)) for b,(A,t) in h.T.items()}
    if k.get('face') in('fera','kob','drag') and q!=10: h.gira('head',giro('x',6 if k['face']!='fera' else 10)); 
    if k.get('face')=='fera' and q!=10: h.gira('spine_02',giro('x',12)); 
    if k.get('face')=='mumia' and q!=10: h.gira('spine_02',giro('x',-20)); h.gira('head',giro('x',-26))
    if vest:   # a saia segue a linha quadril-pé, não a coxa: o joelho dobrado não a joga para a frente
        for l in'lr':
            hp,fp=h.J['thigh_'+l][0],h.J['foot_'+l][0]; a_,b_=h.p('thigh_'+l,hp),h.p('foot_'+l,fp); Rr=h.T['pelvis'][0]; Rr=rot(Rr@un(fp-hp),un(b_-a_))@Rr; h.T['sai_'+l]=(Rr,a_-Rr@hp)
    if vest and q!=10:   # pés recolhidos: debaixo da saia comprida só atrapalham
        for l in'lr':
            hp=h.p('thigh_'+l,h.J['thigh_'+l][0])
            for b in('calf_','foot_','ball_'): h.T[b+l]=(np.eye(3)*1e-4,hp)
    h.tr=h.T['spine_03'][0]; o=h.p('spine_03',h.J['spine_03'][0]); w=k['larg']; b2=.012*math.sin(TAU*2*x) if andando else 0
    if a=='arco':
        gr={6:.02,7:.34,8:.06,9:.12}.get(q)
        if gol: h.leva('l',o+V(.20,-.52,.20),V(0,0,1)); h.leva('r',o+V(-.10+(.0 if gr>.2 else .1),-.40+gr*1.0,.21),V(0,0,1)); h.gira('head',giro('z',0))
        elif q!=10: h.leva('l',o+V(.30,-.20,-.16+b2),V(.12,.35,1))
        c,z=h.peg('l'); empunha(h,G,'l','ARMA2',rz=z if q==10 else V(0,0,1) if gol else un(V(.12,.35,1))); A_,t_=h.T['ARMA2']; h.T['CORDA']=(A_,t_); h.T['FLECHA']=(np.eye(3)*1e-4,t_)
        if q in(6,7): cr,_=h.peg('r'); h.T['CORDA']=(A_,cr-A_@V(0,.20,0)); h.T['FLECHA']=h.T['CORDA']
        return h.T
    if a in('cajado','lanca2','machado') and not gol and q!=10:
        c=o+V(-.33*max(1,w*.92),-.17,-.12+b2); z=un(V(-.05,-.10 if andando else -.02,1)) if a!='machado' or not andando else un(V(-.1,-.5,1)); h.leva('r',c,z); empunha(h,G,'r','ARMA',rz=z)
    elif a in('maca','picareta') and not gol and q!=10: c=o+V(-.30*max(1,w*.95),-.24,-.10+b2); z=un(V(-.05,.55,1)); h.leva('r',c,z); empunha(h,G,'r','ARMA',rz=z)
    elif a: 
        if a in('espada','adaga','adagas') and not gol and q!=10:
            for l,g in(('r',-1),)+((('l',1),) if a=='adagas' else ()): c=o+V(g*.30*max(1,w*.95),-.20-(.06*math.sin(TAU*x) if andando else 0),-.24+b2); z=un(V(g*.10,-.75,.62)); h.leva(l,c,z); empunha(h,G,l,'ARMA' if l=='r' else 'ARMA2',rz=z)
        else:
            empunha(h,G,'r','ARMA',.55); a=='adagas' and empunha(h,G,'l','ARMA2',.55)
            if gol and a in('cajado','lanca2'): A_,t_=h.T['ARMA']; h.T['ARMA']=(A_,t_+A_@V(0,0,.55))   # pega mais embaixo no golpe: a ponta de trás não atravessa o corpo
    if a=='adagas' and 'ARMA2' not in h.T: empunha(h,G,'l','ARMA2',.55)
    return h.T
if __name__=='__main__':
    SO={int(x) for x in os.environ['SO'].split(',')} if os.environ.get('SO') else None
    for nm_ in os.environ['QUEM'].split(','):
        t0=time.time(); t=nm_.replace('_g',''); g=1.7 if nm_.endswith('_g') else 1.; G=Mob(**{x:y for x,y in TIPOS[t].items()}); h=Heroi(G.J); h.prep(); sc=cena(); sc.render.film_transparent=True; mt,mi=material(); R,O,tri=GE.poe(G,mt); R.scale=(G.k['alt'],)*3
        CEL=260 if G.k['alt']<1.09 and not G.k.get('asas') else 300; AY=CEL*.62; E=41*g; KR=2.5 if g==1 else 2.2/1.*1.0; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; c40=math.cos(math.radians(40)); cam(sc,CEL/41.,(0,0,((AY-CEL/2)/41.)/c40),int(round(CEL*g*KR)),40); D=O_+nm_; os.makedirs(D,exist_ok=True); sc.cycles.use_denoising=False; sc.cycles.max_bounces=0; sc.objects['sol'].data.angle=.03
        json.dump(dict(cl=PV_.CL,cor={},PX=CEL*g,KR=KR,ay=AY*g,gente=1),open(D+'/cl.json','w'))
        for q in range(15):
            ns=[q*8+d for d in range(8) if SO is None or q*8+d in SO]; ns=[n for n in ns if SO or not os.path.exists(f'{D}/{n}_m.png')]
            if not ns: continue
            aplica(G.PC,O,pose(h,G,q))
            for n in ns:
                d=n%8; a=math.radians(45*d); R.rotation_euler=(0,0,a); R.location=(0,0,0)
                if q==10:   # caído: centraliza o corpo no pé
                    v=np.vstack([m.P for m in ()]) if 0 else None; b=h.p('pelvis',h.J['pelvis'][0])*G.k['alt']; R.location=(-(b[0]*math.cos(a)-b[1]*math.sin(a)),-(b[0]*math.sin(a)+b[1]*math.cos(a)),0)
                GE.borda(sc,O,CEL/41.); foto2(sc,mi,f'{D}/{n}',AM)
        print('OK',nm_,tri,round(time.time()-t0),'s',flush=True)
