"""Animações das habilidades do paladino: python3 hab.py [t] -> paladino_hab.png (160 px, pé em 80,109, 12 colunas, 2 linhas por direção = 24 quadros)
0-4 escudo (crava o martelo) · 5-10 martelo sagrado (chama do céu) · 11-15 luz curadora (mão para o alto) · 16-18 investida · 19-23 avatar (flutua de braços abertos)"""
import sys; T_='t' in sys.argv; sys.argv=['x']; exec(open('heroi.py').read()); NOME={'pal':'paladino'}.get(HR,HR); KAZ=HR.startswith('kaz')
PX=160; camera(sc,PX/PP,(0,0,1.25),PX,ss=4,elev=40); idm=mat_id()
for o in G.children: o.visible_shadow=False   # o martelo não escurece o rosto
LUN=HR.startswith('lun')
if LUN:   # Lunara: 0-4 clarão (mão ao alto) · 5-10 raízes (crava o cajado) · 11-15 casca (cajado junto ao peito e abre) · 16-18 passo do cervo · 19-23 lua cheia (cajado ao céu)
    def q(t,i):
        R0.location=(0,0,0); rastro(-1)
        if t=='e': p,e,ln,sw=[((.4,.2,1.1),(-.36,.34,1.15),4,.04),((.42,.16,1.14),(-.42,.22,1.6),-5,.02),((.42,.14,1.16),(-.42,.14,1.86),-10,.05),((.42,.14,1.16),(-.42,.13,1.9),-11,.09),((.42,.15,1.14),(-.44,.18,1.8),-8,.06)][i]; corpo(ln,6,-.03,0); cajado(p,(.06,.04,1),e)
        if t=='m': p,dr,e,ln,dz,sw=[((.3,.24,1.4),(.02,.0,1),(-.32,.28,1.3),-4,-.01,.0),((.36,.2,1.5),(.02,-.05,1),(-.46,.2,1.46),-10,.0,.0),((.36,.19,1.54),(.02,-.06,1),(-.48,.18,1.52),-12,.0,.02),((.22,.44,.95),(.0,.1,1),(-.34,.4,.62),30,-.26,.34),((.22,.44,.93),(.0,.1,1),(-.36,.42,.52),34,-.3,.28),((.24,.4,.98),(.0,.08,1),(-.36,.4,.66),26,-.22,.14)][i]; corpo(ln,0,dz,.06 if i>2 else 0,av=.24); cajado(p,dr,e)
        if t=='l': p,dr,e,ln,sw=[((.16,.33,1.08),(-.24,.05,1),(-.2,.36,1.16),8,.04),((.14,.32,1.1),(-.24,.05,1),(-.2,.36,1.2),12,.02),((.14,.32,1.1),(-.24,.05,1),(-.2,.36,1.19),11,.04),((.52,.16,1.2),(.18,.0,1),(-.56,.14,1.24),-7,.26),((.52,.18,1.17),(.16,.0,1),(-.55,.17,1.18),-5,.18)][i]; corpo(ln,0,-.08,0); cajado(p,dr,e)
        if t=='i': base('Sprint_Loop',[0,.333,.667][i]); firma(); [gira_osso(pb[b],'X',math.radians(-6)) for b in('spine_01','spine_02')]; olha(28); c,Y=giro(); cajado(c+Y@Vector((.42,.02,-.2)),(.22,.9,.24),c+Y@Vector((-.4,.0,-.14)),c+Y@Vector((.8,-.7,-.2)),c+Y@Vector((-.8,-.4,-1.2)),0); sw=.46
        if t=='v': p,e,ln,dz,sw=[((.3,.28,1.1),(-.36,.32,1.05),10,-.1,.05),((.34,.22,1.44),(-.46,.24,1.4),-2,-.04,.02),((.36,.16,1.58),(-.52,.16,1.62),-12,.0,.1),((.36,.14,1.62),(-.53,.14,1.66),-14,.0,.16),((.36,.15,1.6),(-.53,.16,1.63),-13,.0,.12)][i]; corpo(ln,0,dz,0); cajado(p,(.03,-.04,1),e)
        acessorios(sw,i*1.3)
elif HR.startswith('thr'):   # Thrakar: 0-4 golpe sedento (corte de volta) · 5-10 salto esmagador · 11-15 urro de guerra · 16-18 redemoinho (gira pelo jogo) · 19-23 fúria de sangue
    def q(t,i):
        R0.location=(0,0,0); rastro(-1); sw=.06; g=1.57
        if t=='e':
            p,dr,ln,tw,dz,dy,sw=[((-.3,.28,1.1),(-.9,-.1,.35),4,46,-.08,-.03,.06),((-.36,.1,1.14),(-.78,-.6,.1),-4,66,-.12,-.08,.08),((-.24,.44,1.04),(-.9,.42,-.12),14,24,-.18,.12,.4),((.06,.56,1.06),(.1,.99,.0),18,-18,-.18,.18,.45),((.36,.34,1.24),(.9,.3,.32),8,-52,-.1,.14,.3)][i]; corpo(ln,tw,dz,dy,av=.28); duas(p,dr,-1.57); rastro(i+2 if i>1 else -1,True,True,'sangue')
        if t=='m':
            p,dr,ln,dz,dy,sw=[((.2,.36,.95),(.45,-.35,.8),28,-.26,0,.1),((.1,.12,1.92),(.05,-.75,.65),-10,.02,0,.0),((.06,.0,1.97),(.03,-.95,.3),-18,.04,0,.3),((.05,.22,1.93),(.0,.1,1),4,.02,0,.45),((.0,.6,.78),(.32,.8,-.46),40,-.3,.16,.5),((.02,.58,.8),(.32,.84,-.4),34,-.27,.15,.2)][i]; corpo(ln,0,dz,dy,av=.3 if i in(0,4,5) else .1,abre=.2); duas(p,dr)
            if i in(1,2,3): [gira_osso(pb['thigh'+l],'X',math.radians(a)) for l,a in(('_l',-52),('_r',-18))]; [gira_osso(pb['calf'+l],'X',math.radians(a)) for l,a in(('_l',70),('_r',62))]
        if t=='l':
            p,dr,e,ln,dz,sw=[((.4,.3,1.0),(.5,.3,.7),(-.4,.32,1.0),20,-.16,.05),((.36,.32,.98),(.4,.4,.7),(-.34,.36,.98),26,-.2,.03),((.68,.06,1.1),(.85,-.15,.4),(-.74,.06,1.14),-14,-.1,.4),((.7,.02,1.08),(.88,-.2,.36),(-.76,.02,1.1),-20,-.1,.3),((.69,.05,1.09),(.87,-.18,.38),(-.75,.04,1.12),-17,-.1,.38)][i]; corpo(ln,0,dz,0,abre=.2,av=.12); uma(p,dr,e,1.57)
        if t=='i':
            base('Sprint_Loop',[.1,.43,.76][i]); firma(); [gira_osso(pb[b],'X',math.radians(8)) for b in('spine_01','spine_02')]; olha(12); c,Y=giro(); uma(c+Y@Vector((.46,.3,-.14)),Y@Vector((.93,.36,-.04)),c+Y@Vector((-.62,.0,.02)),1.57,c+Y@Vector((.9,-.6,-.2)),c+Y@Vector((-.9,-.5,-.2))); sw=.6
        if t=='v':
            p,dr,e,ln,dz,sw=[((.3,.34,1.0),(.3,.3,.85),(-.3,.36,1.0),24,-.2,.05),((.4,.2,1.4),(.2,.1,.97),(-.4,.26,1.2),0,-.08,.02),((.6,.1,1.6),(.42,-.02,.9),(-.62,.16,1.2),-14,.0,.3),((.62,.09,1.64),(.4,-.04,.9),(-.64,.14,1.18),-20,.01,.4),((.61,.1,1.62),(.42,-.02,.9),(-.63,.15,1.19),-17,.0,.34)][i]; corpo(ln,0,dz,0,abre=.2,av=.12); uma(p,dr,e)
        acessorios(sw,i*1.3)
elif HR.startswith('ela'):   # Elarion: 0-4 rede mágica (arremessa) · 5-10 chuva de flechas (atira para o céu) · 11-15 olhar de falcão · 16-18 salto élfico (cambalhota) · 19-23 fênix
    def larga(p,z,y,e,pe=(-.9,-.4,.6),pr=(.9,-.5,.6)): arco(p,z,y); braco('_l',Vector(p),pe); braco('_r',Vector(e),pr); rede()
    def q(t,i):
        global ROLA; ROLA=0; R0.location=(0,0,0); rastro(-1); sw=.06
        if t=='e':
            p,e,ln,tw,dz,dy,r,sw=[((-.38,.3,1.02),(.26,.2,1.0),8,-10,-.06,0,.05,.05),((-.42,.34,1.1),(.52,-.18,1.4),-4,-36,-.05,-.04,.09,.04),((-.44,.36,1.14),(.5,-.34,1.56),-10,-46,-.05,-.07,.13,.1),((-.42,.02,1.06),(-.02,.66,1.42),18,22,-.12,.12,0,.36),((-.4,-.04,1.0),(-.14,.6,1.12),20,28,-.12,.12,0,.2)][i]; corpo(ln,tw,dz,dy,av=.26); larga(p,(.1,.1,1),(-.4,1,0),e); rede(Vector(e)+Vector((0,.02,.09)),r) if r else rede()
        if t=='m':
            p,m_,fl,ln,tw,dz,sw,en=[((-.12,.46,1.44),(.0,.24,1.36),1,-4,-30,-.05,.04,0),((-.1,.36,1.76),(.1,.0,1.44),1,-14,-44,-.04,.05,0),((-.1,.33,1.82),(.12,-.08,1.4),1,-20,-48,-.04,.08,.7),((-.1,.34,1.82),(.12,-.09,1.39),1,-21,-48,-.05,.14,1.),((-.1,.35,1.8),(.34,-.2,1.3),0,-14,-48,-.05,.34,0),((-.14,.36,1.7),(.36,-.1,1.16),0,-8,-40,-.04,.16,0)][i]; corpo(ln,tw,dz,0,av=.24); d=(Vector(p)-Vector((.12,-.08,1.4))).normalized(); atira(p,m_,(.05,-d.z,d.y),d,fl,en,(.9,-.9,1.0))
        if t=='l':
            p,e,ln,dz,sw=[((-.36,.34,1.08),(.18,.3,1.56),10,-.08,.05),((-.36,.34,1.08),(.12,.26,1.78),6,-.1,.03),((-.38,.34,1.06),(.12,.26,1.8),4,-.1,.03),((-.6,.16,1.22),(.56,.2,1.5),-8,-.05,.3),((-.58,.18,1.18),(.54,.22,1.42),-6,-.05,.2)][i]; corpo(ln,0,dz,0); larga(p,(.05,.1,1),(-.3,1,0),e)
        if t=='i':
            corpo(34,0,0,0,pes=0); [gira_osso(pb['thigh'+l],'X',math.radians(-a)) for l,a in(('_l',-112),('_r',-96))]; [gira_osso(pb['calf'+l],'X',math.radians(a)) for l,a in(('_l',-122),('_r',-112))]; c,Y=giro(); carrega(c,Y,(-.4,.3,-.22),(.3,.7,.6),(-.6,.5,-.4),(.36,.36,-.26),(.9,-.4,-.4)); sw=.5; ROLA=-math.radians([20,140,260][i])
        if t=='v':
            p,e,ln,dz,sw=[((-.3,.36,1.0),(.28,.36,.96),24,-.18,.05),((-.32,.28,1.4),(.36,.3,1.2),2,-.06,.03),((-.4,.12,1.74),(.56,.08,1.3),-14,.0,.24),((-.42,.1,1.8),(.6,.06,1.34),-18,.0,.4),((-.41,.11,1.77),(.58,.08,1.31),-16,.0,.34)][i]; corpo(ln,0,dz,0,abre=.17,av=.14); larga(p,(-.12,.0,1),(-.3,1,0),e)
        acessorios(sw,i*1.3)
elif not KAZ:
    def corpo(lean,tw,dz,dy,pes=1,abre=.12):
        base('A_TPose',0); FE={l:Matrix.Translation((sx*abre,sy,0))@ler('foot'+l) for l,sx,sy in(('_l',-1,.2),('_r',1,-.16))}; m=ler('pelvis'); pb['pelvis'].matrix=RI@Matrix.Translation((0,dy,dz))@m; up()
        for b,k in(('spine_01',.35),('spine_02',.35),('spine_03',.3)): gira_osso(pb[b],'X',math.radians(-lean*k)); gira_osso(pb[b],'Z',math.radians(tw*k))
        gira_osso(pb['neck_01'],'X',math.radians(lean*.5+10)); gira_osso(pb['neck_01'],'Z',math.radians(-tw*.6))
        for l,s in(('_l',-1),('_r',1)):
            if pes: f=FE[l]; braco(l,f.translation,(f.translation.x+s*.05,3,.6),('thigh','calf')); pb['foot'+l].matrix=RI@f; up()
    def duas(pos,dr): martelo(pos,dr); d=Vector(dr).normalized(); braco('_r',Vector(pos)-d*.2,(.9,-.4,.7)); braco('_l',Vector(pos)-d*.02,(-.9,-.3,.7))
    def uma(pos,dr,esq,polo=(-.9,-.3,.6)): martelo(pos,dr); braco('_r',Vector(pos)-Vector(dr).normalized()*.12,(.9,-.6,.8)); braco('_l',Vector(esq),polo)
    def q(t,i):
        R0.location=(0,0,0); rastro(-1); sw=.06
        if t=='e':
            z,ln,dz=[(1.42,-6,-.02),(1.62,-10,.0),(1.0,14,-.14),(.98,16,-.17),(.98,14,-.15)][i]; corpo(ln,0,dz,0); duas((0,.42,z),(0,.04,-1) if i>=2 else (0,.25,1)); sw=[.05,.08,.3,.2,.1][i]
        if t=='m':
            pos,dr,ln,tw,e,sw=[((.3,.25,1.35),(.1,.15,1),2,-8,(-.4,.25,1.15),.05),((.32,.12,1.92),(.0,-.05,1),-10,-6,(-.45,.3,1.3),.1),((.32,.12,1.96),(-.04,.0,1),-12,-4,(-.42,.36,1.4),.12),((.32,.12,1.96),(.04,.0,1),-12,-4,(-.42,.38,1.42),.14),((.15,.56,1.3),(-.05,.96,-.2),16,14,(-.5,-.1,1.05),.35),((.12,.56,1.1),(-.05,.9,-.42),20,14,(-.5,-.15,1.0),.3)][i]; corpo(ln,tw,-.06 if i<4 else -.12,.0 if i<4 else .1); uma(pos,dr,e)
        if t=='l':
            e,ln=[((-.55,.3,1.35),4),((-.62,.1,1.8),-6),((-.6,.0,1.98),-10),((-.6,-.01,2.0),-11),((-.62,.04,1.94),-8)][i]; corpo(ln,8,-.05,0); uma((.52,.1,.93),(.22,.12,-.96),e,(-.9,.1,1.2)); sw=.08+.03*i
        if t=='i':
            base('Sprint_Loop',[0,.333,.667][i]); firma(); [gira_osso(pb[b],'X',math.radians(-2)) for b in('spine_01','spine_02')]; olha(24); c=delta('spine_03')@Vector((0,0,1.2)); uma(c+Vector((.42,-.12,-.28)),Vector((.4,-.86,-.1)),c+Vector((-.06,.46,.02)),c+Vector((-.9,.2,-.4))); sw=.62
        if t=='v':
            a,h=[(.3,0),(.65,0),(1,0),(1.1,0),(1.04,0)][i]; corpo(-10*a,0,0,0,pes=0); [gira_osso(pb['thigh'+l],'X',math.radians(8*a*(1 if l=='_l' else 2))) for l in('_l','_r')]; uma(Vector((.45,.2,1.05)).lerp(Vector((.62,.02,1.72)),a),(.42*a,.1,.95),Vector((-.45,.2,1.05)).lerp(Vector((-.66,.02,1.66)),a),(-.9,-.6,.8)); R0.location=(0,0,h*K); sw=.1+.25*a
        acessorios(sw,i*1.3)
else:   # Kazhra: 0-4 totem (levanta e finca no chão) · 5-10 tempestade (braços ao céu) · 11-15 escudo de raios (cruza e abre) · 16-18 corrida do lobo · 19-23 fúria (urro)
    def q(t,i):
        R0.location=(0,0,0); rastro(-1); sw=.06
        if t=='e':
            ln,dz,dy,z,y,sw=[(-4,-.05,0,.42,.3,.04),(-14,-.02,-.04,.72,.12,.0),(26,-.22,.1,-.1,.5,.5),(38,-.33,.14,-.38,.42,.42),(36,-.32,.13,-.38,.42,.2)][i]; corpo(ln,0,dz,dy,av=.26); ab=[.2,.34,.17,.14,.14][i]; maos((ab,y,z),(-ab,y,z),(.9,.1,.1),(-.9,.1,.1))
        if t=='m':
            ln,dz,r,sw=[(20,-.16,(.42,.2,-.45),.1),(6,-.08,(.62,.12,-.02),.2),(-12,-.03,(.58,-.02,.54),.16),(-20,-.02,(.54,-.12,.6),.12),(-22,-.02,(.56,-.13,.6),.2),(-8,-.05,(.55,.1,.3),.3)][i]; corpo(ln,0,dz,0); maos(r,(-r[0],r[1],r[2]),(.95,-.2,.2),(-.95,-.2,.2))
        if t=='l':
            ln,dz,r,sw=[(12,-.1,(-.16,.34,.1),.05),(16,-.14,(-.2,.32,.12),.03),(14,-.13,(-.18,.32,.12),.05),(-8,-.08,(.62,.08,-.1),.3),(-6,-.07,(.6,.1,-.14),.22)][i]; corpo(ln,0,dz,0); maos(r,(-r[0],r[1]+.05,r[2]-.05),(.9,-.2,-.1),(-.9,-.2,-.1))
        if t=='i': base('Sprint_Loop',[0,.333,.667][i]); firma(); [gira_osso(pb[b],'X',math.radians(-7)) for b in('spine_01','spine_02')]; olha(30); maos((.52,-.26,.0),(-.52,-.26,.0),(.9,-.2,.3),(-.9,-.2,.3)); sw=.56
        if t=='v':
            ln,dz,r,sw=[(30,-.24,(.18,.34,-.2),.1),(34,-.28,(.14,.34,-.18),.06),(-16,-.06,(.6,.0,-.1),.42),(-22,-.05,(.62,-.04,-.13),.34),(-19,-.06,(.63,-.01,-.09),.42)][i]; corpo(ln,0,dz,0,abre=.17,av=.1); maos(r,(-r[0],r[1],r[2]),(.9,-.5,-.2),(-.9,-.5,-.2))
        acessorios(sw,i*1.3)
F=[('e',i) for i in range(5)]+[('m',i) for i in range(6)]+[('l',i) for i in range(5)]+[('i',i) for i in range(3)]+[('v',i) for i in range(5)]
DS=(1,6) if T_ else range(8); W=Image.new('RGBA',(PX*12,PX*2*len(DS)))
for n,f in enumerate(F):
    q(*f)
    for k,d in enumerate(DS): rol=globals().get('ROLA',0); z_=math.pi+math.radians(45*d); R0.rotation_euler=(rol,0,z_); piv=Vector((0,0,.95*K)); R0.location=(R0.location if not rol else Matrix.Rotation(z_,3,'Z')@(piv-Matrix.Rotation(rol,3,'X')@piv)); up(); W.paste(Image.fromarray(leve(sc,PX,CORES,BRI,idm=idm,tmp=f'/tmp/hb_{HR}.png')),(n%12*PX,(k*2+n//12)*PX))
if T_: V=Image.new('RGBA',W.size,(96,130,72,255)); V.alpha_composite(W); V.save(f'/tmp/hab_{HR}_t.png')
else: W.save(NOME+'_hab.png')
print('OK')
