"""Humanoides: python3 bando.py mob|npc id... [t]. mob -> 11 colunas (correr 6, atacar 4, caído 1), célula 108, pé (54,72); com g: chefe, célula 176. npc -> formato dos moradores (84, 12 colunas)."""
import sys
MODO=sys.argv[1]; ARGS=sys.argv[2:]; sys.argv=['x']; exec(open('gente.py').read().split("if __name__=='__main__':")[0].replace("PV=0","PV=0"))
_monta=monta
def el(a,b,r0,r1,n=8): return co(a,b,r0,r1,n)
def arma(k,l='_r',s=1):
    X=s*.78; y=-.05; z=1.44; Hd='hand'+l
    if k=='espada': P(co((X,y-.1,z),(X,y+.1,z),.022,.022,8),Hd,'couro'); P(cx((X,y+.12,z),(.2,.04,.05)),Hd,'luz'); P(cx((X,y+.5,z),(.085,.72,.028)),Hd,'aco'); P(el((X,y+.86,z),(X,y+.98,z),.045,.004,4),Hd,'aco')
    if k=='adaga': P(co((X,y-.07,z),(X,y+.07,z),.022,.022,8),Hd,'couro'); P(cx((X,y+.08,z),(.12,.03,.04)),Hd,'luz'); P(el((X,y+.08,z),(X,y+.42,z),.04,.004,5),Hd,'aco')
    if k in('machado','maca','picareta','martelo'):
        P(co((X,y-.2,z),(X,y+.62,z),.026,.026,8),Hd,'couro')
        if k=='machado': [P(cx((X+q*.13,y+.52,z),(.18,.26,.03),(0,0,0),.02),Hd,'aco') for q in(-1,1)]
        if k=='maca': P(es((X,y+.66,z),(.13,.16,.13)),Hd,'aco'); [P(el((X+math.cos(a)*.1,y+.66,z+math.sin(a)*.1),(X+math.cos(a)*.22,y+.66,z+math.sin(a)*.22),.035,.004,5),Hd,'luz') for a in(0,1.57,3.14,4.71)]
        if k=='picareta': P(el((X,y+.58,z),(X+.32,y+.44,z),.045,.006,6),Hd,'aco'); P(el((X,y+.58,z),(X-.32,y+.44,z),.045,.006,6),Hd,'aco')
        if k=='martelo': P(cx((X,y+.6,z),(.36,.2,.2),(0,0,0),.03),Hd,'aco')
    if k=='lanca' and MODO=='npc': P(co((s*1.4,y+.08,z),(-s*.02,y+.08,z),.02,.02,8),Hd,'couro'); P(el((-s*.0,y+.08,z),(-s*.24,y+.08,z),.055,.004,5),Hd,'aco'); P(cx((s*.0,y+.08,z),(.04,.14,.04)),Hd,'luz')
    elif k=='lanca': P(co((X,y-.7,z),(X,y+.85,z),.022,.022,8),Hd,'couro'); P(el((X,y+.85,z),(X,y+1.12,z),.055,.004,5),Hd,'aco'); P(cx((X,y+.84,z),(.14,.04,.04)),Hd,'luz')
    if k=='cajado': P(co((s*1.32,y+.08,z),(s*.2,y+.08,z),.024,.024,8),Hd,'couro'); P(es((s*.14,y+.08,z),(.075,.075,.075)),Hd,'luz')
    if k=='arco':
        pts=[(X+.02,y-.0,z-.0)]; q=[(X-.52,y-.12,z),(X-.3,y+.1,z),(X,y+.14,z),(X+.3,y+.1,z),(X+.52,y-.12,z)]; [P(co(a,b,.024,.024,7),Hd,'couro') for a,b in zip(q,q[1:])]; P(co(q[0],q[-1],.007,.007,5),Hd,'luz')
    if k=='tocha': P(co((X,y-.1,z),(X,y+.4,z),.025,.035,8),Hd,'couro'); P(el((X,y+.38,z),(X,y+.62,z),.075,.01,7),Hd,'luz')
    if k=='escudo': P(es((X-.02,y+.06,z+.07),(.24,.24,.05)),Hd,'sob'); P(es((X-.02,y+.06,z+.115),(.08,.08,.04)),Hd,'luz')
def monta(n):
    novos,g=_monta(n); antes=set(bpy.data.objects); H='Head'; q=1.14; z=lambda v:1.6+(v-1.6)*q+.04; h=lambda o,m:P(o,H,m); w=(.86 if g['f'] else 1.0)*g['forte']
    if g.get('orelha'): [h(el((s*.11,-.01,z(1.7)),(s*(.11+.17*g['orelha']),-.07,z(1.70+.085*g['orelha'])),.036,.004,6),'pele') for s in(-1,1)]
    if g.get('presas'): [h(el((s*.045,.15,z(1.625)),(s*.052,.165,z(1.675)),.017,.004,5),'dente') for s in(-1,1)]; h(cx((0,.12,z(1.61)),(.15,.08,.05)),'pele')
    if g.get('mascara'): h(cx((0,.1,z(1.645)),(.2,.12,.085),(0,0,0),.03),'sob')
    if g.get('sombra'): h(es((0,.055,z(1.7)),(.105,.1,.115)),'preto'); [h(cx((s*.045,.158,z(1.71)),(.05,.02,.024),(0,0,0),.004),'olho') for s in(-1,1)]
    if g.get('chifres'): [h(el((s*.08,.02,z(1.82)),(s*.17,-.02,z(1.98)),.034,.018,7),'dente') or h(el((s*.17,-.02,z(1.98)),(s*.15,.06,z(2.09)),.018,.003,7),'dente') for s in(-1,1)]
    if g.get('coroa'): h(to((0,-.01,z(1.83)),.13,.022),'luz'); [h(el((math.sin(a)*.13,math.cos(a)*.13-.01,z(1.84)),(math.sin(a)*.14,math.cos(a)*.14-.01,z(1.95)),.03,.004,4),'luz') for a in[k*math.tau/6 for k in range(6)]]
    if g.get('focinho'): h(co((0,.08,z(1.67)),(0,.27,z(1.64)),.085,.055,10),'pele'); h(es((0,.275,z(1.655)),(.03,.02,.02)),'preto')
    if g.get('orelhona'): [h(el((s*.09,-.01,z(1.74)),(s*.27,-.04,z(1.86)),.07,.01,6),'pele') for s in(-1,1)]
    if g.get('vela'): h(cx((0,.05,z(1.9)),(.06,.06,.1)),'dente'); h(el((0,.05,z(1.95)),(0,.05,z(2.06)),.03,.004,6),'luz')
    if g.get('ombreira'): [P(es((s*.23*w,-.06,1.5),(.13*w,.12*w,.1)),'clavicle'+l,'aco') for s,l in((-1,'_l'),(1,'_r'))]
    if g.get('elmo'): h(es((0,-.01,z(1.76)),(.142,.148,.135)),'aco'); h(cx((0,.13,z(1.7)),(.21,.05,.035)),'preto'); g['elmo']==2 and [h(el((s*.12,0,z(1.8)),(s*.27,.02,z(1.95)),.045,.005,7),'dente') for s in(-1,1)]
    mu=g.get('musculo')
    if mu:   # corpo de orc: pele à mostra, peitoral, barriga marcada, ombros e braços grandes
        nu=('upperarm','lowerarm','clavicle')+(('spine_01','spine_02','spine_03') if mu==1 else ('spine_01','spine_02') if mu==2 else ())
        for o in novos:
            if o.parent_bone.startswith(nu) and o.data.materials and o.data.materials[0] in(M['roupa'],M['sob']): o.data.materials[0]=M['pele']
        for s,l in((-1,'_l'),(1,'_r')):
            if mu==1: P(es((s*.088*w,.1,1.37),(.105*w,.075,.085),(0,0,s*.25)),'spine_03','pele')
            mu!=3 and P(es((s*.23*w,-.05,1.47),(.115*w,.11*w,.105)),'clavicle'+l,'pele'); P(es((s*.1*w,-.05,1.53),(.13*w,.09,.07)),'spine_03','pele')
            P(es((s*.36,-.03,1.45),(.12,.088*w,.082*w)),'upperarm'+l,'pele'); P(es((s*.34,-.11,1.43),(.1,.06*w,.07*w)),'upperarm'+l,'pele'); P(es((s*.56,-.07,1.44),(.12,.082*w,.078*w)),'lowerarm'+l,'pele'); P(to((s*.69,-.07,1.44),.07*w,.024,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'couro')
            mu!=3 and [P(es((s*.045*w,.115*w+.012*(k==1),1.12+k*.075),(.046*w,.032,.036)),'spine_01' if k<1 else 'spine_02','pele') for k in range(3)]
        if mu==1: P(to((0,.0,1.28),.235*w,.026,(.78,.66,1),(0,.72,0)),'spine_03','roupa')
        P(cx((0,.17*w,.8),(.2,.03,.34),(.06,0,0),.02),'pelvis','roupa'); P(cx((0,-.15*w,.8),(.22,.03,.36),(-.06,0,0),.02),'pelvis','roupa')
    if g.get('faixas'):
        for k in range(5): P(to((0,0,1.02+k*.1),.165*w,.02,(1.05,.82,1),(.15*(-1)**k,0,0)),'spine_02','sob')
        [h(to((0,.01,z(1.64+k*.07)),.118,.014,(1,1.05,1),(.2*(-1)**k,.1,0)),'sob') for k in range(3)]
        for s,l in((-1,'_l'),(1,'_r')): [P(to((s*x_,-.07,1.44),.066*w,.013,(1,1,1),(0,math.pi/2+.25,0)),b+l,'sob') for x_,b in((.3,'upperarm'),(.42,'upperarm'),(.55,'lowerarm'),(.65,'lowerarm'))]
    if g.get('osso'):
        for k in range(4): P(to((0,.0,1.14+k*.085),.15*w+.01*k,.016,(1.0,.8,1)),'spine_02' if k<2 else 'spine_03','pele')
        [h(cx((s*.046,.135,z(1.705)),(.06,.035,.07),(0,0,0),.012),'preto') for s in(-1,1)]; [h(cx((s*.046,.155,z(1.705)),(.026,.02,.03),(0,0,0),.004),'olho') for s in(-1,1)]; h(cx((0,.14,z(1.618)),(.1,.03,.03)),'preto')
    if g.get('manto'):   # túnica longa aberta por cima da calça
        P(co((0,-.02,.3),(0,0,1.0),.3*w,.18*w,18),'pelvis','roupa'); P(to((0,-.02,.32),.29*w,.022,(1,1,1)),'pelvis','sob')
    if g.get('arma'): [arma(k) for k in([g['arma']] if isinstance(g['arma'],str) else g['arma'][:1])]
    if g.get('arma2'): arma(g['arma2'],'_l',-1)
    if g.get('asas'): 
        for s in(-1,1): o=[(s*.08,-.15,1.4),(s*.5,-.3,1.75),(s*.95,-.32,1.5),(s*.72,-.3,1.15),(s*.45,-.27,1.05),(s*.12,-.17,1.05)]; me=bpy.data.meshes.new('a'); me.from_pydata(o,[],[(0,1,5),(1,4,5),(1,3,4),(1,2,3)]); ob=bpy.data.objects.new('a',me); sc.collection.objects.link(ob); P(ob,'spine_03','capa'); P(co(o[0],o[1],.03,.022,7),'spine_03','roupa'); P(co(o[1],o[2],.022,.006,7),'spine_03','roupa')
    return novos+[o for o in bpy.data.objects if o not in antes],g
_g0=globals()['monta']
# materiais extras
src2=open('gente.py').read(); exec(src2[src2.index('def monta(n):'):src2.index("exec(src[src.index(\"rig.data.pose_position='POSE'\")")].replace('def monta(n):','def _monta(n):').replace("NM=['pele'","NM=['dente','preto','pele'").replace("C=dict(olho=","C=dict(dente=(248,238,214),preto=(30,22,34),olho="))
RUBRO=(186,58,44)   # regra do dono: orcs sempre vermelhos e musculosos
G_.update(
 # moradores
 taverneiro=dict(pele=(238,182,140),cab=(140,72,44),roupa=(236,226,204),sob=(120,72,48),avental=(120,72,48),calca=(90,76,70),bota=(70,50,44),barba='bigode',careca=1,forte=1.2,K=1.04),nobre=dict(pele=(246,200,164),cab=(120,84,58),roupa=(120,60,130),sob=(236,196,96),calca=(70,58,86),bota=(66,46,52),capa=(92,44,104),barba='cheia',K=1.04),
 mago=dict(pele=(238,190,152),cab=(224,224,234),roupa=(70,84,160),sob=(236,196,96),saia=1,barba='longa',capuz=1,arma='cajado',K=1.02),guarda=dict(pele=(232,180,140),cab=(84,56,44),roupa=(52,92,176),sob=(168,176,204),calca=(74,72,104),bota=(120,126,152),armadura=1,arma='lanca',barba='cheia',K=1.08),
 dama=dict(f=1,pele=(250,206,172),cab=(92,58,44),roupa=(176,70,96),sob=(244,222,190),saia=1,longo=1,K=1.0),marujo=dict(pele=(216,156,112),cab=(66,46,42),roupa=(236,236,240),sob=(64,104,170),calca=(56,66,104),bota=(70,50,46),barba='cheia',mascara=0,forte=1.08,K=1.04),
 elfo=dict(pele=(250,214,178),cab=(246,220,140),roupa=(196,70,56),sob=(246,206,110),calca=(120,60,54),bota=(96,56,44),orelha=1.2,longo=1,manto=1,K=1.08),elfa=dict(f=1,pele=(252,216,184),cab=(248,226,150),roupa=(204,74,60),sob=(248,212,120),saia=1,longo=1,orelha=1.2,K=1.05),
 guardaelfo=dict(pele=(250,214,178),cab=(246,220,140),roupa=(196,70,56),sob=(236,196,110),calca=(120,60,54),bota=(150,110,70),armadura=1,longo=1,orelha=1.2,arma='lanca',capa=(176,50,46),K=1.1),
 orc=dict(pele=RUBRO,cab=(36,28,36),roupa=(104,72,50),sob=(226,196,150),calca=(92,66,54),bota=(66,48,44),olho=(255,214,90),presas=1,orelha=.7,forte=1.3,careca=1,coque=1,musculo=1,K=1.16),orca=dict(f=1,pele=(200,74,54),cab=(40,30,38),roupa=(104,72,50),sob=(226,196,150),calca=(92,66,54),bota=(66,48,44),olho=(255,214,90),presas=1,orelha=.7,longo=1,forte=1.26,musculo=2,K=1.1),
 guardaorc=dict(pele=RUBRO,cab=(36,28,36),roupa=(70,62,72),sob=(110,104,116),calca=(84,62,54),bota=(74,64,70),olho=(255,214,90),armadura=1,presas=1,orelha=.7,ombreira=1,forte=1.32,musculo=3,arma='machado',K=1.14),
 # inimigos
 bandido=dict(pele=(222,166,124),cab=(66,46,44),roupa=(120,58,52),sob=(66,52,60),calca=(84,70,70),bota=(62,46,44),capuz=1,mascara=1,arma='espada',K=1.04),bandida=dict(f=1,pele=(240,190,150),cab=(196,72,48),roupa=(96,60,72),sob=(206,150,84),calca=(70,58,70),bota=(62,46,50),longo=1,mascara=1,arma='adaga',arma2='adaga',K=1.02),
 bruto=dict(pele=(216,152,112),cab=(74,46,40),roupa=(140,92,60),sob=(96,64,50),calca=(82,72,84),bota=(66,48,44),careca=1,barba='cheia',forte=1.34,ombreira=1,arma='maca',K=1.16),arqueiro=dict(pele=(226,172,130),cab=(110,74,50),roupa=(94,104,62),sob=(120,84,56),calca=(88,72,60),bota=(70,50,44),capuz=1,arma='arco',K=1.03),
 capitao=dict(pele=(226,170,130),cab=(44,34,42),roupa=(140,36,44),sob=(190,196,214),calca=(66,58,78),bota=(56,44,52),armadura=1,ombreira=1,capa=(150,30,40),barba='bigode',arma='espada',forte=1.1,K=1.1),cavaleiro=dict(pele=(226,170,130),cab=(44,34,42),roupa=(140,40,46),sob=(120,124,148),calca=(86,88,112),bota=(110,114,138),aco=(150,156,182),armadura=1,elmo=1,ombreira=1,arma='espada',arma2='escudo',forte=1.14,K=1.1),
 cultista=dict(pele=(196,170,170),cab=(40,30,40),roupa=(74,44,92),sob=(196,60,72),saia=1,capuz=1,sombra=1,olho=(255,96,84),arma='adaga',K=1.04),feiticeiro=dict(pele=(196,170,170),cab=(40,30,40),roupa=(120,34,50),sob=(236,176,70),saia=1,capuz=1,sombra=1,olho=(255,206,84),luz=(255,150,70),arma='cajado',chifres=1,K=1.08),
 esqueleto=dict(pele=(226,220,196),cab=(226,220,196),roupa=(96,84,92),sob=(150,60,56),calca=(206,198,174),bota=(110,96,92),olho=(120,240,255),careca=1,osso=1,forte=.74,arma='espada',arma2='escudo',K=1.04),mumia=dict(pele=(206,188,146),cab=(206,188,146),roupa=(196,176,132),sob=(230,214,176),calca=(196,176,132),bota=(206,188,146),olho=(255,150,60),careca=1,faixas=1,K=1.06),
 kobold=dict(pele=(176,116,78),cab=(110,72,56),roupa=(104,84,72),sob=(150,60,52),calca=(92,72,62),bota=(140,92,64),focinho=1,orelhona=1,careca=1,vela=1,arma='picareta',forte=.92,K=.8),draconato=dict(pele=(150,62,58),cab=(92,34,42),roupa=(74,60,78),sob=(226,160,96),calca=(110,44,48),bota=(92,34,42),olho=(255,226,90),focinho=1,chifres=1,careca=1,asas=1,capa=(196,84,66),ombreira=1,forte=1.22,arma='lanca',K=1.12),
 lobisomem=dict(pele=(96,86,100),cab=(64,56,72),roupa=(96,86,100),sob=(150,138,146),calca=(88,64,58),bota=(74,66,80),olho=(255,206,74),focinho=1,orelhona=1,capuz=0,forte=1.32,K=1.18),espantalho=dict(pele=(222,196,136),cab=(214,170,84),roupa=(150,96,60),sob=(196,70,54),calca=(96,84,104),bota=(222,186,104),chapeu='palha',careca=1,arma='machado',K=1.1),
 rei=dict(pele=(210,206,200),cab=(230,230,238),roupa=(70,64,110),sob=(196,176,120),calca=(60,54,84),bota=(130,120,140),olho=(120,240,255),armadura=0,saia=1,ombreira=1,coroa=1,barba='longa',capa=(110,36,60),arma='espada',forte=1.12,K=1.12),rainha=dict(f=1,pele=(206,214,232),cab=(236,240,250),roupa=(70,110,176),sob=(196,226,244),saia=1,longo=1,coroa=1,capa=(56,76,140),olho=(120,240,255),arma='cajado',K=1.1))
ATQ=dict(espada='Sword_Attack',adaga='Sword_Regular_A',maca='TreeChopping_Loop',machado='TreeChopping_Loop',picareta='TreeChopping_Loop',martelo='TreeChopping_Loop',lanca='Sword_Attack',cajado='Spell_Simple_Shoot',arco='Pistol_Shoot')
def pose_mob(g,m,i):
    a=g.get('arma'); an=ATQ.get(a,'Zombie_Scratch')
    if m=='corre': base('Zombie_Walk_Fwd_Loop' if g.get('faixas') else 'Jog_Fwd_Loop',i/6); firma(.6)
    if m=='bate': base(an,(.12,.3,.5,.72)[i] if an!='Sword_Attack' else (.1,.24,.38,.6)[i])
    if m=='morre': base('Death01',.98)
    m!='morre' and gira_osso(pb['neck_01'],'X',math.radians(16))
if __name__=='__main__' or 1:
    T='t' in ARGS; GG='g' in ARGS; ids=[a for a in ARGS if a in G_]; import json,os
    if MODO=='mob': PX=172 if not GG else 296
    PPx=PP; PX=108 if MODO=='npc' else PX; alvo=1.05
    camera(sc,PX/PPx,(0,0,alvo*(1.7 if GG else 1)),PX,ss=4 if not GG else 3,elev=40); idm=mat_id(); out=[]
    for n in ids:
        rig.data.pose_position='REST'; R0.scale=(1,1,1); R0.rotation_euler=(0,0,0); R0.location=(0,0,0); [setattr(b,'matrix_basis',Matrix()) for b in pb]; up(); novos,g=monta(n); rig.data.pose_position='POSE'; R0.scale=(1.2*g['K']*(1.7 if GG else 1),)*3; cels=[]
        FR=([('p',i) for i in range(4)]+[('a',i) for i in range(8)]) if MODO=='npc' else [('corre',i) for i in range(6)]+[('bate',i) for i in range(4)]+[('morre',0)]
        if T: FR=[FR[0],FR[5]]+([FR[7],FR[8],FR[10]] if MODO=='mob' else [])
        DS=(1,6) if T else range(8); im={}
        for q in FR:
            quadro(*q) if MODO=='npc' else pose_mob(g,*q)
            for d in DS: R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); up(); im[d,q]=leve(sc,PX,CORES,(NMS_.index('olho'),NMS_.index('luz')) if 0 else tuple(i for i,k in enumerate(M) if k in('olho','luz')),ss=sc.render.resolution_x//PX,idm=idm,tmp=f'/tmp/b_{ids[0]}{GG}.png')
        W=Image.new('RGBA',(PX*len(FR),PX*len(DS))); [W.paste(Image.fromarray(im[d,q]),(i*PX,j*PX)) for i,q in enumerate(FR) for j,d in enumerate(DS)]
        nome=n+('_g' if GG else '')
        if T: out.append(W)
        else:
            W.save(nome+'.png'); J=json.load(open('cores2.json')) if os.path.exists('cores2.json') else {}; J[n]={k:list(c) for k,c in zip(M,CORES)}; J.setdefault('_cel',{})[nome]=[PX,len(FR),round(PX/2+alvo*(1.7 if GG else 1)*PPx*math.cos(math.radians(40)))]; json.dump(J,open('cores2.json','w')); print('OK',nome,flush=True)
        for o in novos: bpy.data.objects.remove(o)
    if T:
        nc=3 if MODO=='mob' else 6; w,h=out[0].size; V=Image.new('RGBA',(w*nc,h*((len(out)+nc-1)//nc)),(96,130,72,255)); [V.alpha_composite(o,(k%nc*w,k//nc*h)) for k,o in enumerate(out)]; V.save(f'/tmp/bando_{MODO}.png')
    print('FIM')
