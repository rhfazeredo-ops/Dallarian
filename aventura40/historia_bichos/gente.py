"""Moradores: python3 gente.py id [id...]  -> id.png (célula 84, 12 colunas: parado 4 + andar 8; 8 linhas de direção; pé em 42,64). Acrescente 't' para rascunho."""
import sys
src=open('pala41.py').read(); a=src.index('# ombros mais largos'); b=src.index("C=dict(aco="); exec(src[:a].replace('PX=138','PX=84'))   # esqueleto e funções
rig.data.pose_position='REST'; bpy.context.view_layer.update(); c=src.index("def P(o,b,m=None)"); d=src.index("# tronco: malha"); exec(src[c:d])
G_=dict(
 odilon=dict(pele=(232,176,132),cab=(226,226,232),roupa=(150,96,60),sob=(214,190,140),calca=(92,84,88),bota=(96,62,44),barba='longa',chapeu='palha',K=1.0),
 rosalva=dict(f=1,pele=(250,200,160),cab=(196,84,48),roupa=(70,120,84),sob=(240,232,214),avental=(240,232,214),saia=1,coque=1,K=1.0),
 tonho=dict(pele=(222,160,116),cab=(74,50,42),roupa=(214,190,150),sob=(120,72,48),avental=(112,70,48),calca=(80,74,92),bota=(70,50,46),barba='cheia',careca=1,K=1.12,forte=1.18),
 lia=dict(f=1,pele=(252,208,170),cab=(244,210,120),roupa=(236,236,240),sob=(96,176,150),avental=(96,176,150),saia=1,longo=1,K=.99),
 zeca=dict(pele=(214,152,108),cab=(58,42,44),roupa=(178,70,62),sob=(240,226,196),calca=(96,76,60),bota=(80,54,42),barba='bigode',chapeu='boina',K=1.03,forte=1.08),
 dimas=dict(pele=(228,172,130),cab=(104,72,48),roupa=(82,112,66),sob=(124,88,58),calca=(98,80,62),bota=(84,58,44),capuz=1,barba='cheia',arco=1,K=1.05),
 juvencio=dict(pele=(206,146,104),cab=(196,196,204),roupa=(92,140,186),sob=(240,232,214),calca=(120,104,86),bota=(92,70,54),chapeu='palha',barba='bigode',K=1.0),
 iara=dict(f=1,pele=(150,98,70),cab=(46,34,40),roupa=(52,92,176),sob=(168,176,204),calca=(74,72,104),bota=(120,126,152),armadura=1,longo=1,lanca=1,K=1.06),
 elisa=dict(f=1,pele=(250,204,166),cab=(122,76,50),roupa=(66,112,190),sob=(240,232,214),calca=(108,84,66),bota=(104,66,46),longo=1,bolsa=1,K=.98),
 lyssa=dict(f=1,pele=(248,200,164),cab=(206,60,50),roupa=(120,46,52),sob=(204,164,92),calca=(70,58,70),bota=(66,48,48),longo=1,capa=(178,44,48),arco=1,K=1.04),
 ambulante=dict(pele=(224,164,120),cab=(150,144,150),roupa=(66,128,104),sob=(232,206,150),calca=(112,86,66),bota=(82,56,44),capa_=(196,64,56),barba='cheia',chapeu='palha',mochila=1,K=.94),
 irma=dict(f=1,pele=(248,206,172),cab=(240,240,246),roupa=(240,238,232),sob=(240,186,76),saia=1,veu=1,K=1.0))
PV=0
def monta(n):
    global M,CORES,G,NMS
    g=dict(f=0,calca=(90,80,90),bota=(90,62,48),K=1.0,forte=1.0); g.update(G_[n]); NM=['pele','cab','roupa','sob','calca','bota','olho','avental','capa','couro','palha','aco','luz']; C=dict(olho=(44,40,60),avental=(240,232,214),capa=(178,44,48),couro=(124,78,50),palha=(232,200,112),aco=(170,178,206),luz=(255,236,170)); C.update({k:g[k] for k in NM if k in g}); M={k:mat(n+k,C[k]) for k in NM}; CORES=[C[k] for k in NM]
    man.data.materials.clear(); man.data.materials.append(M['calca']); man.hide_render=True; w=.86 if g['f'] else 1.0; w*=g['forte']; antes=set(bpy.data.objects); globals()['M']=M
    # tronco
    P(es((0,-.01,1.32),(.2*w,.135*w,.22)),'spine_03','roupa'); P(es((0,0,1.12),(.165*w,.13*w,.18)),'spine_01','roupa'); P(co((0,0,.93),(0,0,1.08),.18*w,.165*w,20),'pelvis','roupa'); t=P(to((0,0,1.03),.165*w,.024,(1.05,.84,1)),'pelvis','couro'); P(cx((0,.145*w,1.03),(.06,.03,.06)),'pelvis','luz')
    if g['f']: P(es((-.065,.1,1.31),(.075,.07,.075)),'spine_03','roupa'); P(es((.065,.1,1.31),(.075,.07,.075)),'spine_03','roupa')
    if g.get('avental'): P(cx((0,.165*w,1.25),(.2,.07,.28),(.1,0,0),.02),'spine_03','avental'); P(cx((0,(.25 if g.get('saia') else .185)*w,.74),(.27,.03,.5),(.24 if g.get('saia') else .04,0,0),.02),'pelvis','avental')
    elif not g.get('armadura'): P(to((0,.0,1.475),.1,.034,(1.15,1.0,.9)),'spine_03','sob')
    if g.get('armadura'): P(es((0,.0,1.31),(.21,.15,.2)),'spine_03','sob'); P(cx((0,.15,1.3),(.12,.03,.18),(.05,0,0)),'spine_03','roupa')
    if g.get('bolsa'): P(cx((.2,-.02,.95),(.1,.2,.18),(0,0,0),.02),'pelvis','couro'); o=P(to((0,0,1.24),.24,.018,(.8,.62,1),(0,.75,0)),'spine_03','couro')
    P(co((0,0,1.45),(0,.01,1.66),.062,.056),'neck_01','pele')
    if g.get('saia'):
        P(co((0,-.005,.07),(0,0,1.0),.4,.16,20),'pelvis','roupa'); P(to((0,-.005,.1),.385,.024,(1,1,1)),'pelvis','sob')
    else: P(co((0,0,.8),(0,0,.98),.215*w,.175*w,18),'pelvis','roupa')
    P(es((0,0,.93),(.17*w,.13*w,.12)),'pelvis','roupa' if g.get('saia') else 'calca'); P(es((0,-.0,1.2),(.18*w,.135*w,.16)),'spine_02','roupa')
    for s,l in((-1,'_l'),(1,'_r')):
        X=lambda x:(s*x,-.07,1.44); P(es((s*.2*w,-.05,1.44),(.085*w,.085*w,.085)),'clavicle'+l,'sob' if g.get('armadura') else 'roupa'); P(co(X(.2),X(.47),.074*w,.066*w),'upperarm'+l,'roupa'); P(es(X(.47),(.067*w,.067*w,.067*w)),'lowerarm'+l,'roupa'); P(co(X(.47),X(.7),.064*w,.052*w),'lowerarm'+l,'sob' if g.get('armadura') or g.get('saia') else 'pele' if g['forte']>1.1 else 'roupa'); P(to(X(.7),.054*w,.014,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'sob'); P(es(X(.76),(.05*w,.05*w,.045)),'hand'+l,'pele')
        x=s*.09
        if not g.get('saia'): P(co((x,0,.94),(x,0,.52),.1*w,.076*w),'thigh'+l,'calca'); P(es((x,0,.53),(.079*w,.08*w,.08)),'calf'+l,'calca'); P(co((x,-.01,.54),(x,-.03,.12),.078*w,.056*w),'calf'+l,'calca')
        if g.get('saia'): continue   # vestido longo: os pés ficam escondidos (senão a bota fura a saia)
        P(co((x,-.02,.34),(x,-.03,.05),.08,.064),'calf'+l,'bota'); P(es((x,.04,.045),(.062,.115,.052)),'foot'+l,'bota'); P(es((x,.11,.04),(.056,.07,.042)),'ball'+l,'bota')
    # cabeça
    H='Head'; q=1.14; z=lambda v:1.6+(v-1.6)*q+.04
    def h(o,m): P(o,H,m)
    h(es((0,.02,z(1.71)),(.108,.116,.135)),'pele'); h(cx((0,.05,z(1.632)),((.135 if g['f'] else .165),.14,.1),b=.035),'pele'); h(co((0,.13,z(1.7)),(0,.172,z(1.672)),.014,.022,6),'pele')
    for s in(-1,1): h(es((s*.114,0,z(1.69)),(.018,.026,.034)),'pele'); h(cx((s*.046,.134,z(1.7)),(.04,.03,.056),b=.004),'olho'); h(cx((s*.05,.136,z(1.742)),(.07,.024,.018),(0,s*.2,0),.004),'cab')
    ca=g.get('careca')
    if not ca and not g.get('capuz') and not g.get('veu'):
        h(es((0,-.045,z(1.775)),(.132,.13,.112)),'cab'); h(cx((0,.075,z(1.845)),(.18,.08,.04),(.5,0,0),.02),'cab')
        for s in(-1,1): h(es((s*.118,.01,z(1.73)),(.034,.07,.08)),'cab')
        h(es((0,-.09,z(1.69)),(.118,.07,.12)),'cab')
    if ca: h(es((0,-.09,z(1.65)),(.122,.07,.06)),'cab')
    if g.get('longo'):
        h(es((0,-.12,z(1.58)),(.125,.065,.17)),'cab'); h(co((0,-.14,z(1.5)),(0,-.17,z(1.26)),.1,.02,10),'cab')
        for s in(-1,1): h(co((s*.12,.03,z(1.74)),(s*.13,.03,z(1.52)),.036,.014,8),'cab')
    if g.get('coque'): h(es((0,-.13,z(1.86)),(.075,.075,.07)),'cab')
    B_=g.get('barba')
    if B_: h(cx((0,.142,z(1.655)),(.115,.03,.024),b=.008),'cab')
    if B_ in('cheia','longa'): h(es((0,.075,z(1.6)),(.105,.09,.07 if B_=='cheia' else .09)),'cab')
    if B_=='longa': h(co((0,.11,z(1.6)),(0,.12,z(1.38)),.075,.012,10),'cab')
    ch=g.get('chapeu')
    if ch=='palha': h(co((0,-.01,z(1.8)),(0,-.01,z(1.815)),.25,.24,22),'palha'); h(co((0,-.01,z(1.81)),(0,-.01,z(1.92)),.14,.11,18),'palha'); h(to((0,-.01,z(1.825)),.137,.014),'couro')
    if ch=='boina': h(es((0,-.0,z(1.84)),(.16,.17,.05)),'sob'); h(cx((0,.15,z(1.815)),(.16,.09,.02)),'couro')
    if g.get('capuz'): h(es((0,-.075,z(1.745)),(.15,.15,.165)),'roupa'); h(co((0,-.1,z(1.83)),(0,-.24,z(1.76)),.09,.01,10),'roupa'); P(to((0,-.01,1.5),.13,.05,(1.2,1.05,.9)),'spine_03','roupa')
    if g.get('veu'): h(es((0,-.06,z(1.755)),(.142,.135,.14)),'roupa'); h(co((0,-.1,z(1.72)),(0,-.16,z(1.32)),.13,.17,14),'roupa'); h(to((0,.0,z(1.785)),.138,.016,(1,1,1),(.25,0,0)),'sob')
    if g.get('armadura'): h(es((0,-.01,z(1.78)),(.145,.148,.115)),'sob'); h(co((0,-.02,z(1.86)),(0,-.05,z(2.0)),.03,.012,8),'roupa')
    if g.get('mochila'):   # mochilona de ambulante: saco, bolsos, rolo de cobertor, panela, lampião, pergaminhos e garrafas
        S_='spine_03'; P(cx((0,-.37,1.2),(.56,.36,.7),b=.07),S_,'couro'); P(cx((0,-.39,1.5),(.6,.42,.16),(.08,0,0),.06),S_,'sob'); P(cx((0,-.6,1.34),(.1,.03,.2),b=.01),S_,'luz')
        for q in(-1,1): P(cx((q*.35,-.37,1.05),(.17,.26,.32),b=.05),S_,'avental'); P(cx((q*.35,-.37,1.22),(.19,.28,.06),b=.02),S_,'couro'); P(cx((q*.13,.15,1.3),(.06,.03,.42),(.08,0,0),.01),S_,'couro'); P(cx((q*.17,-.57,1.0),(.2,.06,.22),b=.03),S_,'sob')
        P(co((-.42,-.38,1.68),(.42,-.38,1.68),.13,.13,14),S_,'capa'); [P(to((q*.24,-.38,1.68),.13,.022,(1,1,1),(0,1.5708,0)),S_,'couro') for q in(-1,1)]
        P(co((.1,-.32,1.6),(.18,-.36,1.94),.045,.045,8),S_,'avental'); P(co((-.05,-.3,1.6),(-.1,-.32,1.9),.04,.04,8),S_,'avental'); P(co((-.2,-.34,1.6),(-.3,-.36,1.9),.02,.02,6),S_,'palha')
        P(co((.36,-.56,1.42),(.36,-.6,1.42),.14,.14,14),S_,'aco'); P(co((.36,-.58,1.42),(.36,-.6,1.68),.018,.018,6),S_,'aco'); P(co((-.42,-.5,1.26),(-.42,-.5,1.42),.055,.05,8),S_,'luz'); P(co((-.42,-.5,1.42),(-.42,-.5,1.47),.07,.02,8),S_,'aco'); P(es((.46,-.42,.86),(.05,.05,.08)),S_,'capa')
    if g.get('capa'):
        P(to((0,-.01,1.49),.13,.045,(1.25,1.05,.9)),'spine_03','capa'); o=co((0,-.17,.5),(0,-.13,1.5),.3,.15,18); o.scale=(1,.34,1); P(o,'spine_03','capa')
    if g.get('arco'):
        pts=[(-.12+.0,-.22,.98),(.0,-.27,1.14),(.1,-.27,1.36),(.22,-.22,1.62)]; [P(co(a_,b_,.018,.018,7),'spine_03','couro') for a_,b_ in zip(pts,pts[1:])]; P(co((-.15,-.2,1.02),(.05,-.2,1.5),.05,.06,10),'spine_03','couro')
        for k in range(3): P(co((.04+k*.025,-.2,1.5),(.07+k*.025,-.2,1.6),.01,.014,6),'spine_03','sob')
    if g.get('lanca'): P(co((-.8,-.0,.15+.6),(-.8,-.0,2.2+.0),.018,.018,8),'hand_l','couro') if 0 else None
    return [o for o in bpy.data.objects if o not in antes],g
exec(src[src.index("rig.data.pose_position='POSE'"):src.index("DBG=[]")].replace("(rig,TB,CPV,G,RO)","(rig,)"))
i=src.index("def firma("); exec(src[i:src.index("def faz(t,i)")].replace("delta(H)","delta('Head')"))
def quadro(t,i):
    base('Idle_Loop' if t=='p' else ANDA,i/(4 if t=='p' else 8)); t=='a' and firma(.6)
    gira_osso(pb['neck_01'],'X',math.radians(16))   # rosto para cima, para a câmera ver
ANDA=[a for a in('Walk_Loop','Walk_Formal_Loop','Jog_Fwd_Loop') if a in AC][0]
if __name__=='__main__':
    camera(sc,PX/PP,(0,0,.95),PX,ss=4,elev=40); idm=mat_id(); teste='t' in sys.argv; ids=[a for a in sys.argv[1:] if a in G_] or list(G_); T=[]
    for n in ids:
        rig.data.pose_position='REST'; R0.scale=(1,1,1); R0.rotation_euler=(0,0,0); [setattr(b,'matrix_basis',Matrix()) for b in pb]; up(); novos,g=monta(n); rig.data.pose_position='POSE'; R0.scale=(1.2*g['K'],)*3; cels=[]
        L=[(0,('p',0)),(1,('a',2)),(6,('a',4)),(4,('p',0))] if teste else [(d,q) for d in range(8) for q in [('p',i) for i in range(4)]+[('a',i) for i in range(8)]]
        for d,(t,i) in L: quadro(t,i); R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); up(); cels.append(leve(sc,PX,CORES,(6,12),idm=idm,tmp=f'/tmp/g_{ids[0]}.png'))
        if teste: T.append(cels)
        else: W=Image.new('RGBA',(PX*12,PX*8)); [W.paste(Image.fromarray(c),(k%12*PX,k//12*PX)) for k,c in enumerate(cels)]; W.save(n+'.png'); print('OK',n,flush=True)
        for o in novos: bpy.data.objects.remove(o)
    if teste: W=Image.new('RGBA',(PX*4*4,PX*4*((len(T)+0)//1)//1),(96,130,72,255)); [W.alpha_composite(Image.fromarray(c).resize((PX*2,)*2,0),((r%2*4+k)*PX*2,r//2*PX*2)) for r,cs in enumerate(T) for k,c in enumerate(cs)]; W.crop((0,0,PX*16,PX*2*((len(T)+1)//2))).save('/tmp/gente.png')
    print('FIM')
