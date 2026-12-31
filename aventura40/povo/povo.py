"""Moradores e guardas em low poly liso (31/dez/2026). Cada tipo = um dicionário em TIPOS. As peças saem em cinza, cada uma com a sua CLASSE
(pele, cab, roupa...); o jogo (povo.js) pinta a classe com a cor do personagem. Usa malha.py e os movimentos CC0 de cena_lp.py."""
import os,sys,math,numpy as np
os.chdir('/home/claude/lowpoly'); sys.path.insert(0,'/home/claude/lowpoly')
import cena_lp as CB; from cena_lp import *; import cabeca as CA,inspect,random
CL=['pele','cab','roupa','sob','calca','bota','couro','avental','capa','aco','ouro','palha','olho','branco','madeira','boca','roupa2','cab2','escuro','osso']; N={c:i for i,c in enumerate(CL)}
CLARO=dict(olho=.75,escuro=.7,boca=.8)
_l=inspect.getsource(CA.monta_cabeca).split('\n'); _a=[i for i,l in enumerate(_l) if l.strip().startswith('P=dict(h0')][0]; _b=[i for i,l in enumerate(_l) if l.strip().startswith('ca=cab(')][0]
_g={}; exec('\n'.join(l.strip() for l in _l[_a:_b]),{},_g); P0,F0=_g['P'],_g['F']
W=CA.W; S=CA.S
def frente(m2,cont,o,pts,cl): return m2
class Gente:
    def __init__(s,**k):
        s.k=dict(sexo='h',alt=1.,larg=1.,braco=1.,perna=1.,barriga=0.,cabeca=1.,orelha=None,raca='')|k; s.PC={}; s.osso(); s.corpo(); s.cabeca(); s.roupas(); s.extras()
    def add(s,n,m): s.PC[n]=m; return m
    def dup(s,n,m): s.add(n+'_l',m); s.add(n+'_r',m.esp())
    def osso(s):
        k=s.k; f=k['sexo']=='m'; w=k['larg']; J={'Root':(V(0,0,0),V(0,.1,0)),'pelvis':(V(0,.01,.88),V(0,.01,.96)),'spine_01':(V(0,.01,.96),V(0,.01,1.06)),'spine_02':(V(0,.01,1.06),V(0,.01,1.18)),'spine_03':(V(0,.01,1.18),V(0,.015,1.36)),'neck_01':(V(0,.01,1.37),V(0,0,1.44)),'head':(V(0,0,1.44),V(0,0,1.62))}
        ox=(.178 if f else .212)*w; s.ox=ox
        for l,q in(('l',1),('r',-1)):
            v=lambda x,y,z:V(q*x,y,z); om,co,pu,no=v(ox,.015,1.318),v(ox+.085,.022,1.092),v(ox+.150,-.022,.886),v(ox+.176,-.036,.80); J.update({f'clavicle_{l}':(v(.04,.01,1.33),om),f'upperarm_{l}':(om,co),f'lowerarm_{l}':(co,pu),f'hand_{l}':(pu,no),f'middle_01_{l}':(no,no+(no-pu)*.6)})
            qx=(.092 if f else .098)*(.5+.5*w); qd,jo,to=v(qx,.01,.86),v(qx+.022,-.010,.49),v(qx+.036,.025,.115); J.update({f'thigh_{l}':(qd,jo),f'calf_{l}':(jo,to),f'foot_{l}':(to,v(qx+.042,-.10,.035)),f'ball_{l}':(v(qx+.042,-.10,.035),v(qx+.047,-.18,.035))})
        s.J=J
    def btr(s,p,i=0):
        z=p[2]; L=[('pelvis',.93),('spine_01',1.03),('spine_02',1.12),('spine_03',1.24)]
        if z<=.93: return [('pelvis',1.)]
        for (a,za),(b_,zb) in zip(L,L[1:]):
            if z<=zb: q=np.clip((z-za)/(zb-za),0,1); return [(a,1-q),(b_,q)]
        return [('spine_03',1.)]
    def corpo(s):
        k=s.k; f=k['sexo']=='m'; w=k['larg']; B=k['barriga']
        s.T=[(1.392,.064,.046,.066),(1.362,.130 if f else .148,.080,.098),(1.305,.166 if f else .198,.118,.120),(1.215,.166 if f else .196,.150 if f else .140,.122),(1.120,.132 if f else .174,.112+.05*B,.108),(1.035,.120 if f else .158,.104+.10*B,.102),(.960,.152 if f else .158,.114+.08*B,.116)]
        s.T=[(z,a*(w if z<1.38 else (w+1)/2)*(1+.18*B*(z<1.13)),b*(.4+.6*w),c*(.4+.6*w)) for z,a,b,c in s.T]
        s.add('tronco',loft([dict(c=(0,.008,z),rx=a,rf=b,rb=c,p=2.5) for z,a,b,c in s.T],8,N[k.get('tronco','roupa')],s.btr,tampa=(1,1)))
        if k.get('tronco')=='pele' and not k.get('peito'):
            m=M(); yf=lambda z:-s.raio(z,s.T)[1]+.008
            for l in(1,-1):
                m.junta(caixa((l*.092*w,yf(1.25)+.012,1.262),(.086*w,.034,.056),N['pele'],'spine_03',.026,CB.giro('y',l*8)))
                for j,z in enumerate((1.165,1.108,1.052)): m.junta(caixa((l*.040*w,yf(z)+.004,z),(.034*w,.020,.024),N['pele'],s.btr(V(0,0,z)),.012))
            s.add('musculo',m)
        # pescoço
        g=.052 if f else .066*w; s.add('pescoco',loft([dict(c=(0,.012,1.36),rx=g*1.25,ry=g*1.2),dict(c=(0,.0,1.47),rx=g,ry=g)],6,N['pele'],[('neck_01',.7),('head',.3)]))
        # braços
        J=s.J; a,c,p=J['upperarm_l'][0],J['upperarm_l'][1],J['lowerarm_l'][1]; r=(.054 if f else .068)*k['braco']; mg=k.get('manga','longa'); r2=.6*r+.4*(.054 if f else .068)
        cs=N[k.get('cmanga','roupa')]; bu=1.28 if mg=='bufante' else 1.
        up=membro(a-(c-a)*.10,c+(c-a)*.02,[(0,r*.95,r),(.18,r*1.22*bu,r*1.28*bu),(.5,r*1.16*bu,r*1.2*bu),(.62,r*1.05,r*1.1),(1.05,r*.92,r*.96)],6,cs if mg!='nua' else N['pele'],'upperarm_l',tampa=(1,1))
        if mg in('curta','bufante'): up=membro(a-(c-a)*.10,a+(c-a)*.56,[(0,r*.95,r),(.25,r*1.26*bu,r*1.3*bu),(.8,r*1.24*bu,r*1.28*bu),(1.,r*1.12,r*1.16)],6,cs,'upperarm_l',tampa=(1,1)); up.junta(membro(a+(c-a)*.5,c+(c-a)*.02,[(0,r*1.02,r*1.06),(1.05,r*.9,r*.94)],6,N['pele'],'upperarm_l',tampa=(1,1)))
        lo_=N['pele'] if mg!='longa' and mg!='larga' else cs; q=1.75 if mg=='larga' else 1.
        up.junta(membro(c-(p-c)*.10,p,[(0,r*.9,r*.94),(.2,r2*1.12,r2*1.16),(.45,r2*1.14*(1+(q-1)*.3),r2*1.18*(1+(q-1)*.3)),(.96,r2*.82*q,r2*.86*q)],6,lo_,'lowerarm_l',tampa=(1,1)))
        if mg in('longa','larga'): up.junta(membro(c+(p-c)*.82,p+(p-c)*.03,[(0,r2*.96*q,r2*1.0*q),(.12,r2*1.12*q,r2*1.16*q),(.9,r2*1.10*q,r2*1.14*q),(1,r2*.8,r2*.8)],6,N[k.get('punho','sob')],'lowerarm_l',tampa=(1,1)))
        if k.get('bracel'): up.junta(membro(c+(p-c)*.45,p+(p-c)*.05,[(0,r2*1.05,r2*1.1),(.04,r2*1.36,r2*1.42),(.9,r2*1.16,r2*1.2),(1,r2*.9,r2*.95)],6,N[k['bracel']],'lowerarm_l',tampa=(1,1)))
        s.dup('braco',up)
        d=un(p-c); X,Y=eixos(d); X=X*np.sign(X[0]); E=np.stack([X,Y,-d],1); h0=J['hand_l'][0]; hs=(.80 if f else .94)*(.35+.65*k['braco']); hh=N[k.get('mao','pele')]; ma=caixa(h0+d*.048*hs,np.array((.038,.056,.052))*hs,hh,'hand_l',.013,E); ma.junta(caixa(h0+d*.104*hs-X*.014*hs,np.array((.034,.052,.032))*hs,hh,'hand_l',.011,E)); ma.junta(caixa(h0+d*.060*hs-X*.018*hs-Y*.060*hs,np.array((.018,.016,.036))*hs,hh,'hand_l',.006,E)); s.dup('mao',ma); J['PEG_l']=h0+d*.088*hs-X*.036*hs; J['PEG_r']=J['PEG_l']*V(-1,1,1)
        # pernas e botas
        a,c,p=J['thigh_l'][0],J['calf_l'][0],J['calf_l'][1]; r=(.074 if f else .080)*k['perna']; ca=N[k.get('ccalca','calca')]
        pe=membro(a+V(0,0,.05),c-(c-a)*.02,[(0,r*.9,r),(.25,r*1.12,r*1.18),(.6,r*1.08,r*1.14),(1.,r*.88,r*.92)],6,ca,'thigh_l',tampa=(1,1)); pe.junta(membro(c-(p-c)*.05,p,[(0,r*.86,r*.9),(.3,r*1.0,r*1.12,.010),(.6,r*.86,r*.92,.006),(1,r*.62,r*.64)],6,ca,'calf_l',tampa=(1,1))); s.dup('perna',pe)
        cb=N[k.get('cbota','bota')]; alt=k.get('cano',.45); b=membro(c+(p-c)*alt,p+V(0,.004,-.03),[(0,r*1.0,r*1.08,.008),(.05,r*1.24,r*1.32,.008),(.22,r*1.18,r*1.26,.008),(.26,r*1.02,r*1.12,.006),(.8,r*.86,r*.98),(1,r*.84,r*1.0)],6,cb,'calf_l',tampa=(1,1))
        px=J['foot_l'][0][0]+.003; q=.84*(.5+.5*k['perna']); bf=lambda v,i:[('foot_l',1.)] if v[1]>-.11 else [('foot_l',.35),('ball_l',.65)]
        b.junta(loft([dict(c=(px,y,(zt+zb)/2),rx=w_*q,rf=(zt-zb)/2,rb=(zt-zb)/2,X=V(1,0,0),Y=V(0,0,-1),p=3.4) for y,w_,zb,zt in((.104,.058,.0,.074),(.070,.080,.0,.116),(.005,.084,.0,.146),(-.060,.086,.0,.118),(-.130,.094,.0,.090),(-.190,.078,.0,.066),(-.216,.05,.004,.044))],6,cb,bf,tampa=(1,1))); s.dup('bota',b)
    # ------- cabeça -------
    def cabeca(s):
        k=s.k; f=k['sexo']=='m'; P={n:list(p) for n,p in P0.items()}; orc=k['raca']=='orc'; elf=k['orelha']=='elfo'
        for n,p in P.items():
            x,d,z=p
            if f or elf: x*=.90 if z<130 else .95
            if f and z<60: x*=.80; z+=8
            if orc and z<130: x*=1.12; d*=1.03
            if orc and n in('g0','b0','b1'): d+=12
            if orc and n[0]=='n' and z<150: d-=22; x*=1.35
            if k['raca']=='skarn': x*=1.10
            P[n]=(x,d,z)
        m=CA.cab(P,F0,uv=lambda p:cel(N['pele'],.5,.5)); e1,e2,e3,e4=[np.array(P[q],float) for q in('e1','e2','e3','e4')]
        if f or elf: e1[2]+=4; e2[2]+=7
        q=dict(a=e1,b=e2,c=e3,d=e4); ce=sum(q.values())/4; g=lambda t,dz=5:{n:tuple(ce+(v-ce)*t+np.array((0,dz,0))) for n,v in q.items()}
        def pl(P,fc,cl): m2=CA.cab(P,[fc],uv=lambda p:cel(N[cl],.5,.5)); orienta(m2,(0,-1,0)); m.junta(m2)
        pl(g(1.0,4),'a b c d','branco' if not orc else 'ouro'); i=ce+np.array((-2,8,0)); u=9.5; pl(dict(a=(i[0]-u,i[1]+2,i[2]+11),b=(i[0]+u,i[1]-1,i[2]+11),c=(i[0]+u,i[1]-1,i[2]-11),d=(i[0]-u,i[1]+2,i[2]-11)),'a b c d','olho')
        # sobrancelha e cílio
        y0=208 if not f else 211; t=-9 if orc else 5 if f or elf else 0; gr=11 if f else 17; sb=N[k.get('csob','cab')]
        o=CA.cab(dict(a=(10,136,y0),b=(12,136,y0+gr),c=(64,122,y0+gr+6+t),d=(88,90,y0-2+t),e=(66,116,y0+3+t),A=(10,108,y0),B=(12,108,y0+gr),C=(64,96,y0+gr+6),D=(84,70,y0-2),E=(66,92,y0+3)),['a e d c b','b c C B','a A E e','e E D d','c d D C'],uv=lambda p:cel(sb,.5,.5)); orienta2(o,[W(46,100,208),W(-46,100,208)]); m.junta(o)
        if orc:   # presas
            for l in(1,-1): m.junta(membro(W(l*36,138,92),W(l*46,154,142),[(0,.012,.012),(.6,.009,.009),(1,.002,.002)],5,N['branco'],'head',tampa=(1,1)))
        s.add('rosto',m)
        # orelhas
        if k['orelha'] in('elfo','orc'):
            L=1. if elf else .72; o=membro(W(92,6,146),W(92+104*L,-46,146+ (62 if elf else 46)*L),[(0,.012,.030),(.25,.014,.036),(.6,.009,.022),(1,.002,.004)],5,N['pele'],'head',tampa=(1,1)); s.dup('orelha',o)
        elif k.get('orelhav',1): s.dup('orelha',membro(W(94,-6,104),W(112,-20,180),[(0,.007,.016),(.5,.011,.026),(1,.007,.016)],5,N['pele'],'head',tampa=(1,1)))
        # crânio (nuca) sempre por baixo
        cr='pele' if k.get('cabelo')=='careca' else 'cab'; s.add('nuca',loft([dict(c=W(0,d,z),rx=rx*S,rf=rf*S,rb=rb*S,p=2.4) for z,rx,rf,rb,d in((306,30,60,24,0),(284,68,92,58,-10),(250,90,112,94,-20),(190,94,-10,118,-24),(100,80,-10,96,-26),(30,60,-4,64,-20))],8,N[cr],'head',tampa=(1,1),fase=.5)); s.cabelo(); s.barba(); s.chapeu()
    def L(s,R,cl,osso='head',seg=8,p=2.4,**k): return loft([dict(c=W(0,d,z),rx=rx*S,rf=rf*S,rb=rb*S,p=p) for z,rx,rf,rb,d in R],seg,N[cl],osso,tampa=(1,1),fase=.5,**k)
    def cabelo(s):
        k=s.k; h=k.get('cabelo','curto'); c='cab'; bx=lambda p,i:[('head',1.)] if p[2]>1.44 else [('head',.45),('spine_03',.55)] if p[2]>1.36 else [('head',.15),('spine_03',.85)]
        if h=='careca': return
        tp=[(330,38,58,40,-8),(312,78,100,82,-14),(272,103,130,112,-24),(238,110,134,120,-24)]
        if h in('curto','raspado'):
            m=s.L(tp+[(206,108,-4,124,-24),(120,96,-14,110,-26),(84,80,-16,92,-28)],c)
            for x,d,z,a,b,e in((-44,98,268,40,22,26),(20,104,274,42,22,24),(66,80,262,30,26,28)): m.junta(caixa(W(x,d,z),(a*S,b*S,e*S),N[c],'head',.010))
            for l in(1,-1): m.junta(caixa(W(l*100,24,196),(9*S,26*S,42*S),N[c],'head',.006))
        elif h=='coque':
            m=s.L(tp+[(206,108,-4,124,-24),(120,96,-14,112,-26),(80,74,-16,90,-28)],c); m.junta(s.L([(396,28,28,28,-70),(380,56,56,56,-74),(346,64,62,62,-80),(312,44,44,44,-84)],c)); [m.junta(caixa(W(l*98,40,190),(8*S,20*S,54*S),N[c],'head',.006)) for l in(1,-1)]
        elif h in('longo','longuissimo'):
            fim=[(20,112,-22,128,-26),(-110,114,-40,132,-30),(-230,96,-56,138,-30)] if h=='longo' else [(20,112,-22,128,-26),(-110,116,-40,136,-30),(-300,112,-56,150,-34),(-470,70,-66,140,-38)]
            m=s.L(tp+[(206,112,-4,130,-24),(120,110,-14,128,-26)]+fim,c,bx)
            for l in(1,-1): m.junta(tubo([W(l*70,86,276),W(l*106,56,206),W(l*110,44,110),W(l*104,52,0),W(l*98,86,-104)],[.020,.026,.026,.024,.008],5,N[c],bx_(bx),ref=V(0,-1,.1),ach=1.1)); 
            m.junta(caixa(W(0,112,268),(44*S,16*S,20*S),N[c],'head',.008))
        elif h=='tranca':
            m=s.L(tp+[(206,110,-4,126,-24),(120,98,-14,114,-26),(60,80,-20,100,-28)],c)
            for j,(z,d) in enumerate(((60,-122),(0,-132),(-62,-142),(-124,-150),(-186,-154),(-246,-156))): m.junta(caixa(W(0,d,z),((34-j*2.6)*S,(26-j*1.6)*S,36*S),N[c],bx(W(0,d,z),0),.012))
            m.junta(caixa(W(0,-156,-290),(20*S,17*S,14*S),N['sob'],'spine_03',.004)); [m.junta(caixa(W(l*98,44,196),(9*S,20*S,50*S),N[c],'head',.006)) for l in(1,-1)]; m.junta(caixa(W(-20,108,270),(62*S,18*S,20*S),N[c],'head',.010))
        elif h=='trancas2':   # duas tranças na frente (gente do norte)
            m=s.L(tp+[(206,112,-4,130,-24),(120,110,-14,128,-26),(10,104,-24,124,-26),(-90,86,-50,116,-28)],c,bx); m.junta(caixa(W(0,110,268),(60*S,18*S,20*S),N[c],'head',.010))
            for l in(1,-1):
                m.junta(caixa(W(l*108,40,190),(16*S,30*S,60*S),N[c],'head',.010))
                for j in range(8): z=112-j*62; m.junta(caixa(W(l*(104-j*3),64+j*9 if j<4 else 100+j*2,z),((26-j*1.4)*S,(24-j)*S,36*S),N[c],bx(W(0,0,z),0),.010))
                m.junta(caixa(W(l*80,114,-350),(22*S,20*S,14*S),N['ouro'],'spine_03',.004))
        elif h=='topete':   # orc: cabeça raspada dos lados, rabo no alto
            m=s.L([(326,30,48,40,-20),(306,56,90,80,-24),(276,66,112,110,-30)],c); m.junta(s.L([(420,30,30,30,-96),(396,48,46,46,-90),(352,40,40,40,-70),(322,30,30,30,-56)],c)); m.junta(caixa(W(0,-62,338),(36*S,36*S,12*S),N['couro'],'head',.004)); m.junta(tubo([W(0,-110,400),W(0,-170,350),W(0,-190,250),W(0,-180,150)],[.030,.034,.028,.006],6,N[c],'head',ref=V(0,0,1)))
        s.add('cabelo',m)
    def barba(s):
        k=s.k; b=k.get('barba')
        if not b: return
        c='cab'; z1={'curta':-26,'cheia':-70,'longa':-230,'enorme':-330}[b]; bx=lambda p,i:[('head',1.)] if p[2]>1.36 else [('head',.55),('spine_03',.45)]
        g=1.0 if b!='enorme' else 1.22; R=[(128,96,56,20,30),(104,100*g,126,20,14),(52,96*g,140,16,14),(-6,74*g,138,40,14)]
        if b!='curta': R+=[(z1*.55,58*g,136,10,16),(z1,18*g,112,-40,18)]
        else: R+=[(z1,44,122,20,12)]
        m=s.L(R,c,bx); m.junta(CA.cab(dict(a=(0,158,128),b=(40,140,122),c=(70,108,104),d=(40,142,100),e=(0,156,108),A=(0,120,128),B=(40,110,122),C=(66,90,104)),['a e d b','b d c','a b B A','b c C B'],uv=lambda p:cel(N[c],.5,.5))) if b!='curta' else None
        s.add('barba',m)
    def chapeu(s):
        k=s.k; t=k.get('chapeu'); m=None
        if t=='palha': m=s.L([(352,58,58,58,-16),(338,92,96,96,-16),(286,112,124,120,-18),(276,206,214,206,-14),(262,214,222,214,-14),(256,206,214,206,-14),(262,100,110,108,-18)],'palha',seg=10,p=2.1); m.junta(s.L([(312,108,120,116,-17),(284,118,130,126,-18),(280,116,128,124,-18)],'couro',seg=10,p=2.1))
        elif t=='gorro': m=s.L([(372,30,40,40,-40),(356,74,84,80,-24),(300,110,128,120,-22),(262,116,140,128,-22)],'roupa'); m.junta(s.L([(272,120,144,132,-22),(236,121,146,132,-22),(230,112,136,122,-22)],k.get('caba','sob')))
        elif t=='toque': m=s.L([(392,50,50,50,-14),(380,108,112,110,-14),(318,116,122,120,-16),(300,100,118,112,-18),(250,106,130,120,-20)],'sob')
        elif t=='lenco': m=s.L([(334,44,62,48,-12),(312,86,106,90,-18),(262,110,136,122,-24),(240,112,136,124,-24),(200,108,-2,130,-26),(130,86,-20,112,-30)],'sob'); m.junta(caixa(W(0,-150,150),(26*S,18*S,30*S),N['sob'],'head',.010))
        elif t=='capuz':
            c=k.get('ccapuz','roupa'); bx=lambda p,i:[('head',1.)] if p[2]>1.42 else [('head',.3),('spine_03',.7)]
            m=s.L([(366,20,30,30,-60),(344,66,86,80,-38),(300,106,130,128,-30),(262,120,140,142,-30),(246,122,64,146,-30),(130,118,58,140,-30),(30,116,66,130,-24),(-20,124,140,136,-10),(-66,150,150,150,-6),(-90,140,140,140,-6)],c,bx)
        elif t=='veu':
            bx=lambda p,i:[('head',1.)] if p[2]>1.42 else [('head',.25),('spine_03',.75)]; m=s.L([(334,44,62,48,-12),(312,86,106,90,-18),(262,112,138,124,-24),(244,114,138,128,-24),(200,116,4,136,-26),(60,122,0,140,-26),(-90,136,-30,142,-26),(-230,126,-50,148,-28)],'cab',bx); m.junta(s.L([(262,116,142,128,-24),(238,118,144,132,-24),(234,110,136,124,-24)],'ouro'))
        elif t=='tiara': m=s.L([(252,114,140,124,-24),(238,116,142,126,-24),(234,108,132,118,-24)],'ouro'); m.junta(caixa(W(0,122,256),(12*S,8*S,18*S),N['ouro'],'head',.005))
        elif t=='mago':
            m=s.L([(560,8,8,8,-120),(480,34,34,34,-80),(400,68,74,74,-40),(300,112,124,120,-22),(276,122,136,130,-20),(270,196,206,200,-14),(258,200,210,204,-14),(258,100,110,110,-18)],'roupa',seg=10,p=2.1); m.junta(s.L([(306,116,128,124,-22),(282,125,139,134,-20),(276,122,136,130,-20)],'ouro',seg=10,p=2.1))
        elif t in('elmo','elmoorc','elmoelfo'):
            a='aco'; m=s.L([(352,26,34,32,-14),(336,76,92,84,-16),(290,112,134,126,-20),(236,120,146,136,-22),(228,122,148,138,-22),(222,112,20,130,-24),(120,106,10,128,-26),(70,100,-4,124,-28)],a); 
            m.junta(caixa(W(0,146,206),(9*S,8*S,44*S),N[a],'head',.004)); m.junta(s.L([(250,124,150,140,-22),(234,125,152,141,-22),(230,120,146,136,-22)],'ouro' if t!='elmoorc' else 'couro'))
            for l in(1,-1): m.junta(caixa(W(l*106,40,146),(10*S,44*S,70*S),N[a],'head',.008))
            if t=='elmo': m.junta(membro(W(0,90,346),W(0,-150,250),[(0,.010,.020),(.3,.012,.052),(.7,.012,.052),(1,.008,.022)],6,N['roupa'],'head',tampa=(1,1),ref=V(0,-.4,1)))
            elif t=='elmoelfo':
                for l in(1,-1): m.junta(membro(W(l*108,30,250),W(l*150,-120,392),[(0,.010,.034),(.4,.009,.032),(1,.002,.004)],5,N['ouro'],'head',tampa=(1,1)))
                m.junta(membro(W(0,40,350),W(0,-70,440),[(0,.012,.012),(.4,.020,.034),(1,.003,.004)],6,N['roupa'],'head',tampa=(1,1)))
            else:
                for l in(1,-1): m.junta(tubo([W(l*92,10,300),W(l*150,14,320),W(l*176,20,380)],[.026,.019,.003],6,N['osso'],'head',ref=V(0,-1,0)))
        elif t=='bandana': m=s.L([(334,42,60,46,-12),(314,84,106,90,-18),(264,109,136,124,-24),(238,111,138,126,-24),(212,104,-2,126,-26)],'sob'); m.junta(membro(W(20,-146,226),W(54,-186,120),[(0,.010,.022),(1,.004,.018)],4,N['sob'],'head',tampa=(1,1)))
        if m: s.add('chapeu',m)
    # ------- roupas -------
    def raio(s,z,T): zs=[t[0] for t in T][::-1]; return [np.interp(z,zs,[t[i] for t in T][::-1]) for i in(1,2,3)]
    def tira(s,T,xs,zs,cl,of,osso,tras=False,p=2.5,esp=.012):   # painel que acompanha a roupa (avental, capa, tabardo)
        m=M(); G=[]
        for z in zs:
            rx,rf,rb=s.raio(z,T); r=rb if tras else rf; lin=[]
            for x in xs(z): y=.008+(1 if tras else -1)*(r*max(0,1-abs(x/rx)**p)**(1/p)+of); lin.append((x,y,z))
            G.append(lin)
        for q,sg in((0,1),(esp,-1)):
            I=[[m.v(V(x,y-(1 if tras else -1)*q,z),osso(V(x,y,z),0)) for x,y,z in lin] for lin in G]
            for i in range(len(I)-1):
                for j in range(len(I[0])-1): fc=(I[i][j],I[i+1][j],I[i+1][j+1],I[i][j+1]); fc=fc if (sg>0)!=tras else fc[::-1]; m.f(fc,[cel(N[cl],.5,.5)]*4)
            if q==0: I0=I
        bd=[I0[0][j] for j in range(len(I0[0]))]+[I0[i][-1] for i in range(1,len(I0))]+[I0[-1][j] for j in range(len(I0[0])-2,-1,-1)]+[I0[i][0] for i in range(len(I0)-2,0,-1)]; b2=[I[0][j] for j in range(len(I[0]))]+[I[i][-1] for i in range(1,len(I))]+[I[-1][j] for j in range(len(I[0])-2,-1,-1)]+[I[i][0] for i in range(len(I)-2,0,-1)]
        for j in range(len(bd)): q=(j+1)%len(bd); fc=(bd[j],bd[q],b2[q],b2[j]); m.f(fc if tras else fc[::-1],[cel(N[cl],.5,.5)]*4)
        return m
    def roupas(s):
        k=s.k; T=s.T; w=k['larg']; f=k['sexo']=='m'
        def bs(z0,z1,g,e=.8):   # osso da saia: cintura presa, barra acompanha as pernas
            def o(p,i=0): u=np.clip((z0-p[2])/(z0-z1),0,1)**e*g; q=np.clip(.5+p[0]/.26,0,1); return [('pelvis',1-u),('thigh_l',u*q),('thigh_r',u*(1-q))]
            return o
        t=k.get('saia','tunica'); s.S=None
        if t in('tunica','curta','longa'):
            z1={'curta':.80,'tunica':.68,'longa':.36}[t]; b=T[-1]; a=(1.06,1.18,1.24,1.30) if t!='longa' else (1.06,1.22,1.42,1.62); R=[(z,b[1]*g+e,b[2]*g+e,b[3]*g+e) for z,g,e in((.985,a[0],0),(.90,a[1],.006),((.90+z1)/2,a[2],.012),(z1,a[3]+.05,.020))]; s.S=R; s.bs=bs(.96,z1,.93,.58) if t!='longa' else bs(.96,.45,.96,.55)
        elif t=='vestido': b=T[-1]; h=1.0 if w<1.3 else 1.12; R=[(z,b[1]*g+x*h,b[2]*g+y*h,b[3]*g+y*h) for z,g,x,y in((.990,1.0,.0,.0),(.90,1.1,.020,.024),(.72,1.1,.062,.066),(.44,1.1,.112,.116),(.16,1.1,.150,.150),(.075,1.1,.158,.158))]; s.S=R; s.bs=bs(.95,.12,.66)
        elif t=='robe': b=T[-1]; R=[(z,b[1]*g+x,b[2]*g+y,b[3]*g+y+.09*max(0,.9-z)) for z,g,x,y in((.990,1.0,.0,.0),(.88,1.1,.014,.020),(.60,1.1,.050,.066),(.30,1.1,.080,.098),(.075,1.1,.092,.104))]; s.S=R; s.bs=bs(.95,.30,.86,.55)
        if s.S:
            sg=12; s.add('saia',loft([dict(c=(0,.008,z),rx=a,rf=b,rb=c,p=2.3) for z,a,b,c in s.S],sg,N[k.get('csaia','roupa')],s.bs,tampa=(0,1)))
            if k.get('barra',1):
                z,a,b,c=s.S[-1]; h=.05 if t in('vestido','robe') else .034; a2,b2,c2=[np.interp(z+h,[q[0] for q in s.S][::-1],[q[i] for q in s.S][::-1]) for i in(1,2,3)]; s.add('barra',loft([dict(c=(0,.008,zz),rx=x+.007,rf=y+.007,rb=v+.007,p=2.3) for zz,x,y,v in((z+h,a2-.004,b2-.004,c2-.004),(z+h-.004,a2,b2,c2),(z-.004,a,b,c),(z-.004,a-.02,b-.02,c-.02))],sg,N[k.get('cbarra','sob')],s.bs))
        z=.975; rx,rf,rb=s.raio(1.0,T); ci=loft([dict(c=(0,.008,zz),rx=rx*g+.006,rf=rf*g+.006,rb=rb*g+.006,p=2.5) for zz,g in((1.022,1.0),(1.016,1.06),(.962,1.09),(.956,1.0))],8,N[k.get('ccinto','couro')],'pelvis'); ci.junta(caixa((0,.008-rf*1.09-.010,.989),(.026,.010,.026),N['ouro'],'pelvis',.006)); s.add('cinto',ci)
        TT=T[:-1]+(s.S or [T[-1]]); btr=lambda p,i=0:s.btr(p) if p[2]>.96 or not s.S else s.bs(p)
        if k.get('gola',1): m=loft([dict(c=(0,.006,z),rx=a*w**.5,rf=b*w**.5,rb=c*w**.5,p=2.4) for z,a,b,c in((1.404,.068,.056,.070),(1.400,.086,.074,.086),(1.352,.132 if not f else .118,.104,.112),(1.342,.118 if not f else .106,.090,.10))],8,N[k.get('cgola','sob')],[('spine_03',.8),('neck_01',.2)]); s.add('gola',m)
        if k.get('avental'):
            L=k['avental']; zb=.36 if L=='longo' else .50; m=s.tira(TT,lambda z:[x*(.088 if z>1.02 else .098+.10*np.clip((1.0-z)/.5,0,1)) for x in(-1,-.4,.4,1)],([1.27,1.18] if L!='meio' else [])+[1.05,.985,.90,.74,.60,zb],'avental',.018,btr); s.add('avental',m)
        if k.get('capa'):
            zb=k['capa']; m=s.tira([(1.40,.20*w,.1,.115),(1.30,.26*w,.1,.165),(1.0,.30*w,.1,.20),(.6,.36*w,.1,.30),(.2,.42*w,.1,.42)],lambda z:[x*np.interp(z,[.2,1.0,1.37],[.30,.235,.17])*w for x in(-1,-.55,0,.55,1)],[1.37,1.27,1.05,.80,(.80+zb)/2,zb],'capa',.012,lambda p,i=0:[('spine_03',1.)] if p[2]>1.15 else [('pelvis',.8),('thigh_l',.1),('thigh_r',.1)] if p[2]<.7 else [('spine_01',.6),('pelvis',.4)],tras=True); [m.junta(caixa((l*.125*w,-.085*w,1.345),(.022,.014,.022),N['ouro'],'spine_03',.007)) for l in(1,-1)]; m.junta(loft([dict(c=(0,.01,z),rx=a*w,rf=b*w,rb=c*w,p=2.5) for z,a,b,c in((1.392,.085,.062,.095),(1.376,.165,.092,.128),(1.338,.205,.112,.150),(1.328,.18,.09,.12))],8,N['capa'],[('spine_03',1.)])); s.add('capa',m)
        if k.get('peito'):   # couraça
            c=k['peito']; m=loft([dict(c=(0,.008,z),rx=a+.014,rf=b+.022,rb=cc+.016,p=2.4) for z,a,b,cc in T if 1.03<z<1.37],8,N[c],s.btr,tampa=(1,1)); zz,a,b,cc=T[2]; m.junta(caixa((0,.008-T[3][2]-.026,1.20),(.036,.012,.046),N['ouro'],'spine_03',.012)); s.add('peito',m)
        if k.get('ombreira'):
            c=k['ombreira']; g=(1.0 if not f else .85)*(.45+.55*k['braco']); om=s.J['upperarm_l'][0]; ob=[('clavicle_l',.36),('upperarm_l',.64)]; an=.62; X=V(math.cos(an),0,-math.sin(an)); Z=V(math.sin(an),0,math.cos(an)); Y=V(0,1,0); c0=om+X*.016-Z*.016
            m=loft([dict(c=c0+Z*h*g+X*.014*(i/3)**2,rx=.112*q*g,ry=.116*q*g,X=X,Y=Y) for i,(h,q) in enumerate(((.104,.42),(.084,.76),(.044,1.),(-.004,1.06)))],8,N[c],lambda p,i:ob,tampa=(1,1),p=2.6); m.junta(anel(c0+X*.014,.119*g,.123*g,.010,8,4,N[k.get('cfriso','ouro')],ob,X=X,Y=Y,gz=.012)); s.dup('ombreira',m)
        if k.get('peles'):   # gola de pele do norte
            m=M(); R=random.Random(3)
            for i in range(15):
                a=TAU*i/15
                if math.cos(a)>.55: continue
                m.junta(caixa((math.sin(a)*.185*w,.012-math.cos(a)*.135*w,1.362+R.uniform(-.012,.02)),(.052*w,.046*w,.050),N['sob'],'spine_03',.022,CB.giro('z',math.degrees(a)*1.0)@CB.giro('x',R.uniform(-20,20))))
            s.add('peles',m)
        if k.get('faixa'): T2=[(z,a+.004,b+.004,c+.004) for z,a,b,c in T]; m=M(); s.add('faixa',tubo([V(.13*w,-.060,1.375),V(.085*w,-.152*(.4+.6*w),1.25),V(-.02*w,-.156*(.4+.6*w),1.12),V(-.14*w,-.10,1.0)],[.024,.026,.026,.024],4,N[k['faixa']],lambda p,i:s.btr(p),ref=V(0,-1,.2),ach=.34))
    def extras(s):
        k=s.k; w=k['larg']; e=k.get('extra','')
        if 'bolsa' in e: m=caixa((s.T[-1][1]+.075,.0,.90),(.040,.070,.066),N['couro'],[('pelvis',.7),('thigh_l',.3)],.016); m.junta(caixa((s.T[-1][1]+.082,.0,.935),(.042,.074,.030),N['couro'],[('pelvis',.7),('thigh_l',.3)],.012)); m.junta(caixa((s.T[-1][1]+.128,0,.918),(.006,.014,.014),N['ouro'],[('pelvis',.7),('thigh_l',.3)],.004)); s.add('bolsa',m)
        if 'colar' in e: m=M(); [m.junta(caixa((math.sin(a)*.10,-.118-.028*math.cos(a*1.5),1.30-.062*math.cos(a*1.4)),(.014,.010,.014),N['ouro'],'spine_03',.005)) for a in np.linspace(-1.05,1.05,7)]; s.add('colar',m)
        if 'mochila' in e:
            o='spine_03'; m=caixa((0,.300,1.13),(.200,.120,.215),N['couro'],o,.035); m.junta(caixa((0,.300,1.30),(.215,.135,.050),N['palha'],o,.025)); m.junta(caixa((0,.428,1.08),(.110,.030,.085),N['palha'],o,.018)); m.junta(membro((-.27,.300,1.415),(.27,.300,1.415),[(0,.070,.070),(1,.070,.070)],8,N['capa'],o,tampa=(1,1)))
            for l in(1,-1): m.junta(membro((l*.15,.300,1.415),(l*.185,.300,1.415),[(0,.076,.076),(1,.076,.076)],8,N['couro'],o,tampa=(1,1))); m.junta(tubo([V(l*.13,.16,1.33),V(l*.135,.03,1.405),V(l*.140,-.120,1.31),V(l*.150,-.10,1.13),V(l*.165,.12,1.02)],[.020,.022,.022,.020,.018],4,N['couro'],o,ref=[V(0,.3,1),V(0,0,1),V(0,-1,.3),V(0,-1,0),V(0,-.5,-.5)],ach=.5))
            m.junta(membro((.222,.300,1.09),(.244,.300,1.09),[(0,.085,.085),(1,.070,.070)],8,N['aco'],o,tampa=(1,1))); m.junta(membro((-.255,.300,.96),(-.255,.300,1.14),[(0,.045,.045),(.6,.050,.050),(1,.022,.022)],6,N['osso'],o,tampa=(1,1))); s.add('mochila',m)
        a=k.get('arma'); s.arma=a
        if a=='lanca': m=membro((0,0,1.02),(0,0,-1.0),[(0,.015,.015),(1,.015,.015)],6,N['madeira'],'ARMA',tampa=(1,1)); m.junta(membro((0,0,.94),(0,0,1.30),[(0,.022,.022),(.18,.026,.020),(.24,.018,.014),(.40,.054,.014),(1,.002,.002)],4,N['aco'],'ARMA',tampa=(1,1))); m.junta(membro((0,0,.90),(0,0,.97),[(0,.024,.024),(1,.028,.028)],6,N['ouro'],'ARMA',tampa=(1,1))); s.add('arma',m)
        elif a=='glaive': m=membro((0,0,.90),(0,0,-1.0),[(0,.015,.015),(1,.015,.015)],6,N['madeira'],'ARMA',tampa=(1,1)); m.junta(tubo([V(0,0,.86),V(.02,0,1.0),V(.03,0,1.18),V(-.05,0,1.40)],[.030,.058,.050,.003],4,N['aco'],'ARMA',ref=V(1,0,0),ach=1.)); m.P=[p*V(1,.30 if p[2]>.87 else 1,1) for p in m.P]; m.junta(membro((0,0,.82),(0,0,.90),[(0,.024,.024),(1,.034,.026)],6,N['ouro'],'ARMA',tampa=(1,1))); s.add('arma',m)
        elif a=='machado':
            m=membro((0,0,.86),(0,0,-.95),[(0,.020,.020),(1,.020,.020)],6,N['madeira'],'ARMA',tampa=(1,1)); G=M()
            for l in(1,-1):
                q=[(l*.02,.10),(l*.16,.17),(l*.21,.04),(l*.21,-.06),(l*.15,-.17),(l*.02,-.09)]; I=[G.v((x,y,.64+z),[('ARMA',1.)]) for y in(-.016,.016) for x,z in q]; c=[cel(N['aco'],.5,.5)]
                for u in(0,1): f_=[I[u*6+j] for j in range(6)]; G.f(f_ if (u==0)==(l>0) and False else f_,c*6)
                for j in range(6): v=(j+1)%6; G.f((I[j],I[v],I[6+v],I[6+j]),c*4)
            m.junta(G); m.junta(membro((0,0,.52),(0,0,.76),[(0,.030,.030),(1,.034,.034)],6,N['couro'],'ARMA',tampa=(1,1))); s.add('arma',m)
        elif a=='cajado': m=membro((0,0,.72),(0,0,-1.0),[(0,.022,.022),(.5,.017,.017),(1,.015,.015)],6,N['madeira'],'ARMA',tampa=(1,1)); m.junta(loft([dict(c=(0,0,.80+z),rx=r,ry=r) for z,r in((.075,.012),(.045,.050),(0,.066),(-.045,.050),(-.075,.012))],6,N['ouro'],'ARMA',tampa=(1,1))); [m.junta(tubo([V(l*.012,0,.68),V(l*.075,0,.72),V(l*.088,0,.82),V(l*.05,0,.90)],[.016,.014,.012,.004],5,N['madeira'],'ARMA',ref=V(0,1,0))) for l in(1,-1)]; s.add('arma',m)
        elif a=='bengala': m=membro((0,0,.05),(0,0,-.92),[(0,.014,.014),(1,.011,.011)],6,N['madeira'],'ARMA',tampa=(1,1)); m.junta(caixa((0,-.015,.06),(.020,.050,.018),N['ouro'],'ARMA',.008)); s.add('arma',m)
        elif a=='martelo': m=membro((0,0,.30),(0,0,-.16),[(0,.014,.014),(1,.016,.016)],6,N['madeira'],'ARMA',tampa=(1,1)); m.junta(caixa((0,0,.30),(.085,.040,.040),N['aco'],'ARMA',.012)); s.add('arma',m)
def orienta(m,d):
    for j in range(len(m.F)):
        P=[m.P[i] for i in m.F[j]]
        if np.cross(P[1]-P[0],P[2]-P[0])@V(*d)<0: m.F[j]=m.F[j][::-1]
def orienta2(m,cs):
    for j in range(len(m.F)):
        P=np.array([m.P[i] for i in m.F[j]]); c=P.mean(0); q=min(cs,key=lambda v:np.linalg.norm(c-v)); 
        if np.cross(P[1]-P[0],P[2]-P[0])@(c-q)<0: m.F[j]=m.F[j][::-1]
bx_=lambda f:lambda p,i:f(p,i)
ORC=dict(raca='orc',orelha='orc',alt=1.10,larg=1.34,braco=1.62,perna=1.28,csob='cab')
SK=dict(raca='skarn',alt=1.42,larg=1.42,braco=1.70,perna=1.45,barriga=.3,peles=1,bracel='couro',manga='nua',gola=0)
TIPOS=dict(
 ambulante=dict(chapeu='palha',barba='curta',extra='mochila',punho='sob'),
 dimas=dict(barba='curta',chapeu='gorro',extra='bolsa',faixa='couro'), tonho=dict(cabelo='careca',barba='cheia',avental='curto',manga='curta',larg=1.12,braco=1.28,bracel='couro',arma='martelo'),
 zeca=dict(chapeu='toque',manga='curta',avental='curto',barriga=.5,larg=1.04), odilon=dict(chapeu='palha',barba='cheia',extra='bolsa',alt=.97,arma='bengala'), juvencio=dict(chapeu='palha',manga='curta',barba='curta',faixa='couro'),
 nobre=dict(barba='curta',capa=.42,extra='colar',cano=.12,saia='curta',manga='bufante'), taverneiro=dict(cabelo='careca',barba='cheia',avental='longo',manga='curta',barriga=1.,larg=1.10,braco=1.15,cgola='avental'),
 marujo=dict(chapeu='bandana',barba='curta',manga='curta',saia='curta',cano=.12,braco=1.12,extra='',ccinto='sob'), mago=dict(saia='robe',barba='longa',chapeu='mago',manga='larga',arma='cajado',extra='colar'),
 rosalva=dict(sexo='m',alt=.95,saia='vestido',cabelo='coque',avental='longo',manga='bufante'), lia=dict(sexo='m',alt=.95,saia='vestido',cabelo='tranca',avental='meio',manga='longa',extra='bolsa'), dama=dict(sexo='m',alt=.96,saia='vestido',cabelo='longo',manga='larga',extra='colar'),
 elisa=dict(sexo='m',alt=.95,cabelo='tranca',saia='tunica',extra='bolsa',faixa='couro',cano=.10), lyssa=dict(sexo='m',alt=.96,chapeu='capuz',cabelo='curto',saia='curta',capa=.50,cano=.05,bracel='couro',ombreira='couro'), irma=dict(sexo='m',alt=.95,saia='vestido',cabelo='curto',chapeu='veu',manga='larga',extra='colar'),
 elfa=dict(sexo='m',orelha='elfo',alt=1.04,saia='vestido',cabelo='longuissimo',manga='larga',chapeu='tiara'), elfo=dict(orelha='elfo',alt=1.09,larg=.92,braco=.86,saia='longa',cabelo='longo',capa=.30,manga='longa'),
 guarda=dict(chapeu='elmo',cabelo='curto',barba='curta',peito='aco',ombreira='aco',bracel='aco',cbota='aco',cano=.05,capa=.55,arma='lanca',larg=1.10,braco=1.2,mao='couro'), iara=dict(sexo='m',chapeu='elmo',cabelo='curto',peito='aco',ombreira='aco',bracel='aco',cbota='aco',cano=.05,capa=.55,arma='lanca',mao='couro'),
 guardaelfo=dict(orelha='elfo',alt=1.08,larg=.96,chapeu='elmoelfo',cabelo='longo',peito='ouro',ombreira='ouro',bracel='ouro',cbota='bota',cano=.05,capa=.38,arma='glaive',cfriso='roupa',mao='couro'),
 orc=dict(cabelo='topete',tronco='pele',manga='nua',saia='tunica',faixa='couro',bracel='couro',gola=0,ombreira='couro',cfriso='osso',**ORC), orca=dict(ORC,sexo='m',larg=1.22,braco=1.45,perna=1.2,alt=1.06,cabelo='tranca',manga='nua',saia='tunica',bracel='couro',extra='colar'),
 guardaorc=dict(cabelo='topete',tronco='pele',chapeu='elmoorc',manga='nua',saia='tunica',peito='aco',ombreira='aco',cfriso='osso',bracel='aco',gola=0,arma='machado',**ORC),
 skarn=dict(SK,cabelo='trancas2',barba='enorme',saia='tunica',faixa='couro'), skarna=dict(SK,sexo='m',alt=1.34,larg=1.30,braco=1.4,perna=1.3,barriga=0,cabelo='trancas2',saia='vestido',chapeu='tiara'))
def poeArma(h,G,x,andando):
    a=G.arma
    if not a: return
    A=h.T['spine_03'][0]; h.tr=A; o=h.p('spine_03',h.J['spine_03'][0]); w=G.k['larg']
    if a in('lanca','glaive','machado','cajado'):
        c=o+V(-.33*max(1,w*.92),-.17,-.13 if a!='cajado' else -.10); c[2]+=.012*math.sin(TAU*2*x) if andando else 0; z=un(V(-.05,-.07 if andando else -.02,1)); h.leva('r',c,z)
    elif a=='bengala': c=o+V(-.30,-.17,-.30); z=un(V(.02,.12+.10*math.sin(TAU*x) if andando else .04,1)); h.leva('r',c,z)
    c,zz=h.peg('r'); z=z if a!='martelo' else un(zz*.4+V(0,-.9,.35)); X=un(np.cross(V(0,1,0),z)); Y=np.cross(z,X); X2=X if a!='machado' and a!='glaive' else X; h.T['ARMA']=(np.stack([X2,Y,z],1),c)
CLP=dict(parado=('Idle_Loop',4),andar=('Walk_Loop',8),falar=('Idle_Talking_Loop',6))
def clip(h,G,n,i):
    ac,q=CLP[n]; L=len(MOV[ac]); x=i/q; vest=G.k.get('saia') in('vestido','robe')
    if n=='andar' and G.k['sexo']=='m' or n=='andar' and vest: ac='Walk_Formal_Loop'; L=len(MOV[ac])
    T=h.pose(ac,x*(L-1)); h.tr=T['spine_03'][0]
    af=(.05+.05*(G.k['larg']-1)*3+(.05 if G.k.get('manga')=='larga' else 0))
    for l,g in(('l',-1),('r',1)):   # braço longe do corpo
        R=T['spine_03'][0]@giro('y',g*(-7+34*max(0,G.k['braco']-1)*.6+(6 if vest else 0)+(4 if G.k.get('manga')=='larga' else 0)+(6 if G.k.get('ombreira') else 0)))@T['spine_03'][0].T; h.gira('upperarm_'+l,R)
    lg=G.k.get('saia')=='longa'; orc=G.k['raca']=='orc'
    if vest or lg or n!='andar':   # pés: debaixo da saia o passo é curto e mais para a frente (o de trás não fura o pano); parado, quase juntos
        for l in'lr':
            p_=h.p('foot_'+l,h.J['foot_'+l][0]); z0=h.J['foot_'+l][0][2]; F=h.T['foot_'+l][0]; f0=un(F@V(0,-1,0)); a,b,c=(-.085,.26,.10) if G.k.get('saia')=='robe' else (-.055,.40,.15) if vest else (-.02,.62,.35) if lg else (0,1,1)
            if n!='andar': a,b,c=(-.075,.20,0) if G.k.get('saia')=='robe' else (-.04,.30,0) if vest else (0,.70 if orc else .42,0)
            h.perna(l,V(p_[0],a+p_[1]*b,z0+(p_[2]-z0)*c),rot(V(0,-1,0),un(V(f0[0],f0[1],f0[2]*(.10 if vest else .35)*(n=='andar')))))
    if n!='andar':   # gente comum fica de pernas mais fechadas
        q=11 if G.k['raca']!='orc' and 'guarda' not in G.k.get('id','') else 6; T0=T['pelvis'][0]
        for l,g in(('l',1),('r',-1)): F=h.T['foot_'+l][0].copy(); h.gira('thigh_'+l,giro('y',g*q)); p_=h.p('foot_'+l,h.J['foot_'+l][0]); A,t=h.T['foot_'+l]; h.gira('foot_'+l,F@A.T)
        dz=min(h.p('ball_'+l,h.J['ball_'+l][0])[2] for l in'lr')-.035; h.T={b:(A,t-V(0,0,dz)) for b,(A,t) in h.T.items()}
    poeArma(h,G,x,n=='andar'); return h.T
