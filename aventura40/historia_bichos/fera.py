"""Bichos e monstros por família: python3 fera.py <id> [g] [t]  -> <id>.png (célula 96; com g = <id>_g.png, célula 176, para chefes).
11 colunas (andar 6, atacar 4, caído 1) x 8 direções. Pé em (cel*.5, cel*.604). As cores ficam em cores.json para o jogo repintar."""
import sys,json,os
from cena3d import *
from pix import *
N=sys.argv[1]; G='g' in sys.argv[2:]; T='t' in sys.argv[2:]; PP=54; PX=240 if G else 132; K0=1.75 if G else 1.0; Z0=(.36*1.75 if G else .36); S=math.sin; Co=math.cos; TAU=math.tau
sc=zera(); bpy.data.objects['sol'].data.energy=3.3; camera(sc,PX/PP,(0,0,Z0),PX,ss=4 if not G else 3,elev=40); idm=mat_id()
R=bpy.data.objects.new('r',None); sc.collection.objects.link(R); VIV=[]; CR={}; M={}; MALHA={}
def cores(**k):
    CR.update(k); [M.setdefault(n,mat(n,c)) for n,c in k.items()]
def malha(nome,f):
    if nome not in MALHA:
        f(); o=bpy.context.object; bpy.ops.object.shade_flat() if nome!='cubo' else None; MALHA[nome]=o.data; bpy.data.objects.remove(o)
    return MALHA[nome]
def novo(me,m,mtx,prop=0):
    o=bpy.data.objects.new('p',me); sc.collection.objects.link(o)
    if not me.materials: me.materials.append(None)
    o.material_slots[0].link='OBJECT'; o.material_slots[0].material=M[m]; o.parent=R; o.matrix_local=mtx; VIV.append(o); return o
def eul(r): return Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(r[1],4,'Y')@Matrix.Rotation(r[0],4,'X')
def E(p,e,m,r=(0,0,0)): return novo(malha('esf',lambda:bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=6)),m,Matrix.Translation(p)@eul(r)@Matrix.Diagonal((*e,1)))
def B(p,d,m,r=(0,0,0)): return novo(malha('cubo',lambda:(bpy.ops.mesh.primitive_cube_add(size=1))),m,Matrix.Translation(p)@eul(r)@Matrix.Diagonal((*d,1)))
def P(p,e,m,r=(0,0,0),k=0): return novo(malha('ped%d'%(k%4),lambda:(bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1),[setattr(v,'co',v.co*(1+.16*S(i*7.3+k*2.1))) for i,v in enumerate(bpy.context.object.data.vertices)])),m,Matrix.Translation(p)@eul(r)@Matrix.Diagonal((*e,1)))
def C(a,b,r0,r1,m,n=10):
    a,b=Vector(a),Vector(b); d=b-a; q=round(r1/max(r0,1e-4),1) if r1<=r0 else -round(r0/max(r1,1e-4),1); rm=max(r0,r1)
    me=malha('con%s_%d'%(q,n),lambda:bpy.ops.mesh.primitive_cone_add(vertices=min(n,6),radius1=1 if q>=0 else -q,radius2=q if q>=0 else 1,depth=1))
    return novo(me,m,Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((rm,rm,max(d.length,.01),1)))
def F(vs,fs,m):
    me=bpy.data.meshes.new('f'); me.from_pydata([tuple(v) for v in vs],[],fs); return novo(me,m,Matrix())
def V3(*a): return Vector(a)
def olhos(c,dx,dy,dz,t=.024,m='olho',n=2): [E((c[0]+s*dx,c[1]+dy,c[2]+dz),(t,t*.9,t*1.15),m) for s in((-1,1) if n==2 else (0,))]
# tempo: f 0..1 no andar; no ataque i=0..3 (recua, arma, acerta, volta)
AV=[-.07,-.12,.2,.1]
def asa(o,s,ba,tipo,m,abre,t=1.0):   # ba=ombro; abre = ângulo para cima
    f=lambda u,w:V3(ba[0]+s*(u*Co(abre)),ba[1]+w,ba[2]+u*S(abre))
    if tipo=='couro':
        A,B_,D_=f(0,0),f(.42*t,-.1*t),f(.95*t,.05*t); pts=[A,B_,D_,f(.72*t,.42*t),f(.5*t,.34*t),f(.36*t,.5*t),f(.2*t,.38*t),f(.05*t,.42*t)]; F(pts,[(0,1,7),(1,6,7),(1,5,6),(1,4,5),(1,2,4),(2,3,4)],m[1]); C(A,B_,.035*t,.028*t,m[0]); C(B_,D_,.028*t,.01,m[0]); [C(B_,p,.014,.006,m[0],6) for p in(pts[3],pts[5],pts[7])]
    else:
        for k in range(6): u=.22+k*.15; q=f(u*t,.02); p=f((u+.16)*t,(.5-.045*k)*t); C(q,p,.075*t,.02*t,m[1] if k%2 else m[0],7)
        C(f(0,0),f(.55*t,-.08*t),.07*t,.05*t,m[0]); C(f(.55*t,-.08*t),f(1.05*t,.06*t),.05*t,.02*t,m[0])
def quad(f,mo,H=.36,L=.4,W=.13,pesc=(0,-.16,.16),cab=.1,foc=.16,fw=.05,orelha='ponta',rabo='peludo',juba=0,asas=None,bico=0,casco=0,aberto=0,chifre=None,garupa=1.0,dente=1,sela=0,voa=0,crina=1,placas=0,tp=.05,ta=1.0,manchas=0):
    b=av=ab=0
    if mo=='corre': b=.03*S(f*TAU*2)+.01; ab=.03*S(f*TAU)
    if mo=='bate': av=AV[f]; ab=[.02,.08,-.02,0][f]
    if mo=='morre': b=-H+W*.8; voa=0
    if voa: b+=voa+.05*S(f*TAU)
    y0=-av*.6; E((0,L*.42+y0,H+b),(W*.95*garupa,L*.5,W*1.0*garupa),'pelo'); E((0,-L*.28+y0,H+.02+b),(W*1.1,L*.48,W*1.18),'pelo'); E((0,.02+y0,H-W*.45+b),(W*.75,L*.66,W*.62),'claro')
    n0=V3(0,-L*.5+y0,H+W*.35+b); n1=n0+V3(pesc[0],pesc[1]-av*.6,pesc[2]+ab*(1 if mo!='morre' else 0)-(pesc[2]*.8 if mo=='morre' else 0)); C(n0+V3(0,.05,-W*.3),n1,W*.8,cab*.8,'pelo'); 
    if juba: [E(n1+V3(S(a)*cab*1.05,.05+.02*Co(a*3),Co(a)*cab*1.05-.02),(cab*.62,cab*.7,cab*.62),'crina') for a in[q*TAU/8 for q in range(8)]]; E(n0+V3(0,-.02,-.02),(W*1.0,W*.9,W*1.1),'crina')
    E(n1,(cab,cab*1.12,cab*.95),'cara' if 'cara' in CR else 'pelo'); s1=n1+V3(0,-cab*.75,-cab*.22); s2=s1+V3(0,-foc,-foc*.22)
    if bico: C(s1+V3(0,.03,.02),s2+V3(0,.02,-.0),cab*.6,.02,'bico',8); C(s2+V3(0,.03,.01),s2+V3(0,-.0,-.07),.035,.006,'bico',7)
    else:
        C(s1,s2,cab*.62,fw,'claro'); E(s2,(fw,fw*.8,fw*.85),'claro'); E(s2+V3(0,-fw*.7,fw*.35),(fw*.55,fw*.4,fw*.4),'focinho')
        if dente: [C(s2+V3(s*fw*.6,.02,-.02),s2+V3(s*fw*.6,.02,-.02-.05*dente),.013*dente,.003,'dente',6) for s in(-1,1)]
        if mo=='bate' and f>=1: C(s1+V3(0,.02,-cab*.45),s2+V3(0,.03,-cab*.75),cab*.4,fw*.8,'focinho')
    olhos(n1,cab*.62,-cab*.75,cab*.28,max(.02,cab*.22))
    if orelha=='ponta': [C(n1+V3(s*cab*.6,.03,cab*.6),n1+V3(s*cab*.8,.05,cab*1.65),cab*.42,.004,'crina',7) for s in(-1,1)]
    if orelha=='redonda': [E(n1+V3(s*cab*.72,.03,cab*.75),(cab*.32,cab*.2,cab*.36),'crina') for s in(-1,1)]
    if orelha=='longa': [C(n1+V3(s*cab*.35,.03,cab*.7),n1+V3(s*cab*.6,.1,cab*2.6),cab*.26,cab*.14,'pelo',8) for s in(-1,1)]
    if chifre=='galhada':
        for s in(-1,1): a=n1+V3(s*.05,.03,cab*.8); c=a+V3(s*.14,.06,.18); d=c+V3(s*.03,-.04,.18); C(a,c,.022,.018,'chifre',6); C(c,d,.018,.005,'chifre',6); C(c,c+V3(s*.13,.02,.08),.014,.004,'chifre',6); C((a+c)/2,(a+c)/2+V3(s*.02,-.1,.1),.014,.004,'chifre',6)
    if chifre=='par': [C(n1+V3(s*cab*.5,.05,cab*.6),n1+V3(s*cab*1.0,.26,cab*1.5),cab*.28,.006,'chifre',7) for s in(-1,1)]
    if chifre=='presa': [C(s2+V3(s*fw,.03,-.02),s2+V3(s*fw*1.7,-.04,.07),.022,.004,'dente',6) for s in(-1,1)]
    if crina and not juba:
        nc=6
        for k in range(nc): u=k/(nc-1); q=n1.lerp(V3(0,L*.1+y0,H+W*1.05+b),u)+V3(0,.04,cab*.7*(1-u)); C(q,q+V3(0,.08,.055 if crina==1 else .02),.05 if crina==1 else .04,.008,'crina',7)
    if placas: [C((0,-L*.6+k*L*.22+y0,H+W*.95+b),(0,-L*.6+k*L*.22+.05+y0,H+W*.95+.1*placas+b),.045,.004,'crina',5) for k in range(8)]
    if manchas: [E((S(k*2.4)*W*.98,-L*.5+k*L*.15+y0,H+W*.55*abs(Co(k*1.7))+.02+b),(.035,.045,.03),'crina') for k in range(9)]
    q=V3(0,L*.85+y0,H+W*.3+b); w=.05*S(f*TAU) if mo=='corre' else 0; cai=-.1 if mo=='morre' else 0
    if rabo=='peludo': m=q+V3(w*.4,.16,-.03+cai); C(q-V3(0,.05,0),m,.05,.075,'pelo'); C(m,m+V3(w,.18,-.03+cai*.3),.075,.012,'claro')
    if rabo=='fino': m=q+V3(w,.18,.04+cai); C(q-V3(0,.04,0),m,.028,.022,'pelo',7); C(m,m+V3(-w,.14,.12+cai*.5),.022,.018,'crina',7)
    if rabo=='leao': m=q+V3(w,.18,.02+cai); C(q-V3(0,.04,0),m,.026,.02,'pelo',7); E(m+V3(0,.05,.05),(.045,.06,.045),'crina')
    if rabo=='curto': E(q+V3(0,.02,0),(.045,.05,.05),'claro')
    if rabo=='cavalo': C(q,q+V3(w,.12,-.08),.05,.06,'crina'); C(q+V3(w,.12,-.08),q+V3(w*2,.16,-.36 if mo!='morre' else -.12),.065,.02,'crina')
    if rabo=='lagarto':
        a=q-V3(0,.08,.03)
        for k in range(6): c=a+V3(.05*S(f*TAU+k*.9),.13*ta,max(-.045,(.04-a.z+.03)*.5)); C(a,c,W*.62*(1-k*.15),W*.62*(1-(k+1)*.15),'pelo'); placas and C((a+c)/2+V3(0,0,W*.4*(1-k*.15)),(a+c)/2+V3(0,.04,W*.4*(1-k*.15)+.07),.03,.004,'crina',5); a=c
        if rabo=='lagarto' and 'ponta' in CR: C(a,a+V3(0,.12,.05),.05,.004,'ponta',6)
    if rabo=='ferrao':
        a=q-V3(0,.05,0); [(C(a,(c:=a+V3(0,(.12,.1,.0,-.12,-.16)[k],(.05,.13,.16,.12,.0)[k])),.045-.004*k,.04-.004*k,'crina'),a:=c) for k in()]  # montado abaixo
        for k in range(5): c=a+V3(w*.3,(.12,.1,.0,-.12,-.14)[k],(.05,.13,.16,.12,.0)[k]*(1 if mo!='morre' else .2)); C(a,c,.045-.004*k,.04-.004*k,'crina',8); a=c
        E(a,(.05,.06,.05),'crina'); C(a,a+V3(0,-.1,-.08),.03,.003,'dente',6)
    if sela: E((0,-.03+y0,H+W*.92+b),(W*.95,.16,.05),'sela'); B((0,-.03+y0,H+W*.3+b),(W*2.3,.17,W*.9),'manta'); C((0,-.17+y0,H+W*1.0+b),(0,-.19+y0,H+W*1.0+.09+b),.035,.02,'sela',7)
    if asas:
        fl=S(f*TAU)*.6+.35 if voa else (.95 if mo!='bate' else [1.0,1.2,.4,.8][f]); fl=.05 if mo=='morre' else fl
        for s in(-1,1):
          if MONT and not voa:   # asa fechada junto do corpo
            z=H+W*.55+b; E((s*W*1.12,-L*.25+y0,z),(.05,.15,.12),'asa'); [C((s*W*1.18,-L*.3+j*.03+y0,z+.07-j*.05),(s*W*1.05,L*(.95-j*.13)+y0,z+.09-j*.075),.055,.014,'membr' if j%2 else 'asa',7) for j in range(4)]
          else: asa(0,s,V3(s*W*.7,-L*.2+y0,H+W*.8+b),asas[0],('asa','membr'),fl,asas[1])
    tz=.03
    for i in range(4):
        s=-1 if i%2==0 else 1; tr=i>=2; y=L*.62 if tr else -L*.42; q=V3(s*(W*.62+aberto*.4),y+y0,H-.04+b); ph=(f+[0,.12,.5,.62][i])%1 if mo=='corre' else 0; amp=.2 if H>.25 else .13; st=Co(ph*TAU)*amp; al=max(0,S(ph*TAU))*.11*(H/.36)
        if mo!='corre' or voa: st=al=0
        if voa: tz=.05
        if mo=='bate' and not tr: st=[.03,.05,-.14,-.08][f]; al=[0,.12,.06,0][f]
        pe=V3(q.x+s*aberto,y+st-av*.3,tz+al) if not voa else q+V3(s*.03,.1,-H*.62)
        if mo=='morre': pe=V3(s*(W+.18),y+(.1 if tr else -.1),.035)
        jo=(q+pe)/2+V3(s*aberto*.35,(.06 if tr else -.035),.02+aberto*.6); C(q,jo,W*(.62 if tr else .54),W*.38,'pelo'); C(jo,pe,W*.36,tp*.7,'pata'); E(pe+V3(0,-.02,0),(tp,tp*1.25,.032),'casco' if casco else ('pata' if 'garra' not in CR else 'garra'))
def inseto(f,mo,t='aranha'):
    ca=mo=='corre'; b=(.015*S(f*TAU*2) if ca else 0); av=AV[f] if mo=='bate' else 0; H=dict(aranha=.26,escorpiao=.16,besouro=.2,caranguejo=.2)[t]
    if mo=='morre': H*=.45
    y0=-av*.7; np_=dict(aranha=4,escorpiao=4,besouro=3,caranguejo=4)[t]
    if t=='aranha': E((0,.24+y0,H+.08+b),(.2,.25,.19),'pelo'); [E((0+x,.2+y0+y,H+.24+b),(.05,.05,.03),'marca') for x,y in((0,0),(-.08,.09),(.08,.09),(0,.17))]; E((0,-.08+y0,H+.02+b),(.13,.15,.11),'pata'); [E((s*x,-.2+y0,H+z+b),(r,r*.8,r),'olho') for s in(-1,1) for x,z,r in((.035,.06,.024),(.075,.045,.017))]; [C((s*.05,-.21+y0,H-.02+b),(s*.035,-.27+y0,H-.12+b),.026,.004,'dente',6) for s in(-1,1)]
    if t=='escorpiao':
        E((0,.0+y0,H+.03+b),(.15,.24,.09),'pelo'); [B((0,.02+k*.07+y0,H+.1-k*.012+b),(.27-k*.03,.055,.05),'claro',(.2,0,0)) for k in range(3)]; E((0,-.2+y0,H+.03+b),(.12,.1,.08),'pelo'); olhos((0,-.27+y0,H+.08+b),.04,0,0,.02)
        a=V3(0,.24+y0,H+.04+b); g=[(.12,.1),(.07,.16),(-.04,.16),(-.14,.1),(-.14,-.02)] if mo!='bate' or f in(0,3) else [(.1,.12),(.0,.18),(-.14,.12),(-.2,.02),(-.2,-.08)] if f==2 else [(.14,.08),(.12,.14),(.04,.18),(-.08,.14),(-.12,.04)]
        if mo=='morre': g=[(.12,0)]*5
        for k,(p,q) in enumerate(g): c=a+V3(.02*S(f*TAU+k),p,q); C(a,c,.055-.005*k,.048-.005*k,'claro' if k%2 else 'pelo',9); a=c
        E(a,(.06,.06,.055),'pelo'); C(a,a+V3(0,-.12,-.07),.032,.003,'ferrao',6)
    if t=='besouro':
        for s in(-1,1): E((s*.075,.09+y0,H+.09+b),(.14,.27,.16),'pelo',(0,s*.12,0))
        E((0,-.17+y0,H+.05+b),(.15,.1,.11),'claro'); E((0,-.27+y0,H+.02+b),(.09,.08,.075),'pata'); olhos((0,-.31+y0,H+.05+b),.05,0,0,.024); C((0,-.3+y0,H+.05+b),(0,-.47+y0,H+.2+b+av*.4),.035,.008,'dente',7); [C((s*.04,-.33+y0,H-.01+b),(s*.02,-.44+y0,H-.0+b),.02,.004,'dente',6) for s in(-1,1)]; [E((s*.09,.05+k*.12+y0,H+.225-k*.02+b),(.03,.035,.015),'marca') for s in(-1,1) for k in(0,1)]
    if t=='caranguejo':
        E((0,.02+y0,H+.05+b),(.28,.2,.13),'pelo'); E((0,-.03+y0,H-.01+b),(.25,.18,.09),'claro'); [C((s*.08,-.13+y0,H+.12+b),(s*.095,-.17+y0,H+.25+b),.016,.016,'pata',6) for s in(-1,1)]; olhos((0,-.17+y0,H+.27+b),.095,0,0,.034); [P((x,.06+y0+y,H+.17+b),(.035,.035,.025),'marca') for x,y in((-.12,0),(.02,.05),(.13,-.02))]
    for i in range(np_*2):
        s=-1 if i%2==0 else 1; k=i//2; an=(-.75+k*.5) if np_==4 else (-.6+k*.6); ph=f*TAU+(k%2)*math.pi+(0 if s<0 else math.pi); st=S(ph)*.07 if ca else 0; al=max(0,Co(ph))*.06 if ca else 0; r0,r1=(.12,.44) if t!='caranguejo' else (.22,.44); L=1.0 if t!='besouro' else .84
        a=V3(s*r0*Co(an),(-.06 if t=='aranha' else .04)+r0*S(an)*1.4+y0,H+.02+b); p=V3(s*r1*L*Co(an),(-.06 if t=='aranha' else .04)+r1*L*S(an)*1.25+st,.015+al)
        if t=='aranha' and mo=='bate' and k==0 and f in(1,2): p=V3(s*.17,-.42+y0,.34 if f==1 else .06)
        if mo=='morre': p=V3(s*.2*Co(an),.1+.25*S(an),.3)
        j=(a+p)/2+V3(s*.05,0,(.2 if t=='aranha' else .1)*(1 if mo!='morre' else .4)); C(a,j,.032,.026,'pata',7); C(j,p,.026,.009,'pata' if t!='aranha' else 'pelo',7)
    if t in('escorpiao','caranguejo'):
        for s in(-1,1):
            ab=[0,.12,-.1,0][f] if mo=='bate' else .02*S(f*TAU+s); a=V3(s*.14,-.18+y0,H+.03+b); c=a+V3(s*.16,-.1,.06+ab*.5); d=c+V3(-s*.05,-.17-max(0,-ab),.02+ab); g=1.35 if t=='caranguejo' else 1.0
            if mo=='morre': c=a+V3(s*.2,-.05,-.05); d=c+V3(0,-.14,0)
            C(a,c,.035,.035,'pata',8); C(c,d,.035,.04,'pata',8); E(d,(.075*g,.1*g,.065*g),'pelo'); [C(d+V3(q*.035*g,-.07*g,0),d+V3(q*.02*g,-.2*g,.02),.04*g,.006,'claro',7) for q in(-1,1)]
def lodo(f,mo):
    q=S(f*TAU)*.12 if mo=='corre' else [.1,.25,-.2,0][f] if mo=='bate' else -.72; av=AV[f] if mo=='bate' else 0; H=.27*(1+q); W=.29*(1-q*.45); y=-av
    E((0,y,H*.72),(W,W*.95,H),'pelo'); E((0,y+.02,.04),(W*1.25,W*1.2,.07),'pelo'); [E((S(a)*W*1.15,y+Co(a)*W*1.1,.03),(.08,.08,.045),'claro') for a in(.4,1.9,3.3,4.6,5.6)]
    olhos((0,y-W*.8,H*.95),.09,0,0,.042); E((0,y-W*.93,H*.6),(.09,.03,.03 if mo!='bate' else .07),'boca'); [E((W*x,y-W*.35+k,H*z),(r,r,r),'claro') for x,k,z,r in((-.55,0,1.35,.05),(.45,.05,1.45,.065),(.1,.1,1.68,.04))]
    if mo!='morre': [C((s*W*.85,y-.05,H*.8),(s*W*1.25,y-.22-(.12 if mo=='bate' and f==2 else 0),H*(.65+(.9 if mo=='bate' and f==1 else 0))),.075,.05,'pelo') or E((s*W*1.25,y-.22-(.12 if mo=='bate' and f==2 else 0),H*(.65+(.9 if mo=='bate' and f==1 else 0))),(.065,.065,.06),'claro') for s in(-1,1)]
def fungo(f,mo):
    b=.03*abs(S(f*TAU)) if mo=='corre' else 0; av=AV[f] if mo=='bate' else 0; y=-av; ro=.1*S(f*TAU) if mo=='corre' else 0; z=0 if mo!='morre' else -.16
    for s in(-1,1): p=S(f*TAU)*s*.09 if mo=='corre' else 0; C((s*.08,y,.2+z+b),(s*.09,y-p,.04),.06,.055,'pata',8); E((s*.09,y-.03-p,.035),(.065,.085,.04),'pata')
    E((0,y,.3+z+b),(.16,.15,.2),'claro'); olhos((0,y-.13,.36+z+b),.06,0,0,.03); E((0,y-.145,.275+z+b),(.05,.02,.02 if mo!='bate' else .04),'boca')
    c=V3(ro*.4,y,.5+z+b); E(c,(.33,.33,.17),'pelo',(0,ro,0)); E(c-V3(0,0,.05),(.29,.29,.07),'claro',(0,ro,0)); [E(c+V3(.23*S(a)*q,.23*Co(a)*q,.15*(1.12-q*q*.55)),(.05*h,.05*h,.03),'marca') for a,q,h in((0,.0,1.3),(1.1,.85,1),(2.6,.8,1.2),(3.9,.85,1),(5.2,.8,1.1))]
    for s in(-1,1): u=[.05,.2,-.12,0][f] if mo=='bate' else .03*S(f*TAU+s); p=V3(s*.24,y-.1-(.12 if mo=='bate' and f==2 else 0),.26+u+z+b); C((s*.14,y,.33+z+b),p,.035,.04,'claro',8); E(p,(.05,.05,.05),'claro')
def planta(f,mo):
    av=AV[f] if mo=='bate' else 0; w=.05*S(f*TAU) if mo=='corre' else 0; m=mo=='morre'
    for k in range(7): a=k*TAU/7+.3; u=.03*S(f*TAU+k*2) if mo=='corre' else 0; j=V3(S(a)*.2,Co(a)*.18,.1+u); C((0,0,.12),j,.055,.045,'pata',8); C(j,(S(a+.25)*(.38+u),Co(a+.25)*(.34+u),.02),.045,.006,'pata',7)
    for k in range(5): a=k*TAU/5; C((S(a)*.05,Co(a)*.05,.16),(S(a)*.27,Co(a)*.25,.24),.075,.005,'folha',5)
    a=V3(0,0,.12); g=[(0,.07,.15),(w,.02,.15),(w,-.07-av*.4,.1)] if not m else [(.08,-.08,.02),(.1,-.12,-.02),(.05,-.1,-.02)]
    for q in g: c=a+V3(*q); C(a,c,.055,.05,'folha',9); a=c
    h=a+V3(0,-.08-av*.7,.05); ab=(.35 if mo!='bate' else [.5,.9,.1,.4][f]) if not m else .15
    E(h+V3(0,0,.07+ab*.06),(.19,.23,.11),'pelo',(-ab*.55,0,0)); E(h-V3(0,0,.05),(.18,.22,.08),'pelo',(ab*.35,0,0)); E(h+V3(0,-.02,.0),(.15,.18,.05+ab*.05),'boca')
    for k in range(7): u=-1.2+k*.4; x,y=S(u)*.165,-Co(u)*.2; C(h+V3(x,y,.05+ab*.13*Co(u)),h+V3(x*.95,y*.95,-.03+ab*.1),.024,.003,'dente',5); C(h+V3(x,y,-.06),h+V3(x*.95,y*.95,.02),.022,.003,'dente',5)
    [E(h+V3(x,y,.17+ab*.05),(.035,.035,.02),'marca') for x,y in((-.08,.02),(.07,-.05),(.0,.1))]
def elem(f,mo):
    b=.05*S(f*TAU); av=AV[f] if mo=='bate' else 0; y=-av; m=mo=='morre'; z=.0 if not m else -.32
    P((0,y,.46+b+z),(.17,.15,.21),'pelo',(0,0,f*TAU*.17),1); E((0,y-.09,.47+b+z),(.085,.09,.1),'luz'); P((0,y-.03,.75+b+z*1.4),(.11,.1,.105),'claro',(0,0,.4),2); olhos((0,y-.115,.76+b+z*1.4),.045,0,0,.026)
    for s in(-1,1):
        u=[.05,.3,-.12,0][f] if mo=='bate' else .04*S(f*TAU+s); c=V3(s*.27,y-.02,.55+b+z); d=V3(s*.31,y-.12-(.16 if mo=='bate' and f==2 else 0),.36+u+b+z)
        if m: d=V3(s*.36,y-.1,.07); c=V3(s*.25,y+.1,.09)
        P(c,(.1,.095,.1),'pelo',(.3*s,0,0),0); P(d,(.095,.1,.11),'claro',(0,.4*s,0),3); E((c+d)/2,(.04,.04,.04),'luz')
    for k in range(6): a=k*TAU/6+(f*TAU/6 if mo=='corre' else 0); r=.2-.02*(k%2) if not m else .36; P((S(a)*r,y+Co(a)*r,(.16+.05*(k%3)+b*.5) if not m else .05),(.05,.05,.06),'pelo' if k%2 else 'claro',(a,a,0),k)
    if not m: C((0,y,.32+b),(0,y,.05),.12,.01,'luz',9)
def espectro(f,mo):
    b=.05*S(f*TAU); av=AV[f] if mo=='bate' else 0; y=-av*.8; m=mo=='morre'; z=-.4 if m else 0; q=.05*S(f*TAU)
    if not m:
        C((0,y+.05,.14+b),(0,y,.62+b),.2,.14,'pelo',12)
        for k in range(7): a=k*TAU/7; C((S(a)*.15,y+.05+Co(a)*.14,.2+b),(S(a)*.2+q,y+.12+Co(a)*.2,.0+.05*(k%3)+b*.5),.075,.004,'pelo',6)
    else: E((0,.05,.06),(.32,.26,.07),'pelo')
    E((0,y,.62+b+z),(.17,.13,.12),'pelo'); E((0,y-.0,.8+b+z*1.55),(.13,.14,.15),'pelo'); C((0,y+.05,.88+b+z*1.55),(0,y+.2,.84+b+z*1.5),.08,.008,'pelo',8); E((0,y-.06,.79+b+z*1.55),(.092,.095,.105),'boca'); olhos((0,y-.15,.81+b+z*1.55),.042,0,0,.027)
    for s in(-1,1):
        u=[.05,.26,-.08,0][f] if mo=='bate' else .03*S(f*TAU+s); p=V3(s*.2,y-.24-(.1 if mo=='bate' and f==2 else 0),.52+u+b) if not m else V3(s*.34,y-.16,.04); C((s*.15,y,.66+b+z),p,.055,.085,'pelo',9); [C(p,p+V3(j*.035,-.1,-.05 if not m else 0),.02,.005,'claro',5) for j in(-1,0,1)]
    E((0,y-.1,.6+b+z),(.045,.03,.045),'luz')
def gigante(f,mo,pelo=0,arma=0):
    ca=mo=='corre'; b=.025*abs(S(f*TAU)) if ca else 0; av=AV[f] if mo=='bate' else 0; y=-av*.7; m=mo=='morre'; ro=.08*S(f*TAU) if ca else 0; X=(lambda p,e,c,r=(0,0,0),k=0:E(p,(e[0]*1.05,e[1]*1.05,e[2]*1.05),c,r)) if pelo else P
    if m:
        [X(p,e,c,(k,k*2,0),k) for k,(p,e,c) in enumerate((((0,.05,.12),(.24,.22,.13),'pelo'),((.3,-.05,.09),(.13,.12,.1),'claro'),((-.3,.0,.09),(.14,.12,.1),'pelo'),((.05,-.28,.1),(.13,.12,.11),'claro'),((.2,.28,.07),(.1,.1,.08),'pelo'),((-.2,.28,.07),(.1,.1,.08),'claro')))]; olhos((.05,-.39,.13),.045,0,0,.026); return
    for s in(-1,1): p=S(f*TAU)*s*.13 if ca else 0; C((s*.12,y*.7,.4+b),(s*.15,y*.3-p,.1),.085,.085,'pelo',8); X((s*.13,y*.5-p*.5,.25+b),(.09,.1,.13),'pelo',(0,0,0),1); X((s*.15,y*.3-p,.075+max(0,p*s)*0+(.05 if ca and p*1>0.05 else 0)),(.105,.13,.085),'claro',(0,0,0),2)
    X((0,y*.8,.42+b),(.18,.15,.13),'claro',(0,0,ro),3); X((0,y,.64+b),(.28,.21,.2),'pelo',(.12,0,ro),0); X((0,y-.1,.9+b),(.125,.125,.12),'claro',(0,0,.2+ro),1); olhos((0,y-.215,.92+b),.05,0,0,.03); E((0,y-.19,.64+b),(.075,.04,.075),'luz') if not pelo else (E((0,y-.21,.86+b),(.07,.05,.05),'cara'),[C((s*.045,y-.23,.84+b),(s*.05,y-.25,.9+b),.016,.003,'dente',5) for s in(-1,1)])
    pelo and [C((s*.09,y-.06,1.0+b),(s*.2,y-.04,1.14+b),.04,.005,'dente',7) for s in(-1,1)]
    for s in(-1,1):
        u=([.1,.62,-.06,-.05][f] if mo=='bate' else 0); q=(-S(f*TAU)*s*.12 if ca else 0); o=V3(s*.34,y+.0,.74+b); c=o+V3(s*.08,-.08+q*.5-(.1 if u else 0),-.2+u*.55); d=c+V3(-s*.02,-.1+q-(.14 if mo=='bate' and f==2 else 0),-.2+u*.6); C(o,c,.085,.075,'pelo',8); C(c,d,.075,.08,'pelo',8); X(o,(.135,.135,.13),'claro',(s,0,0),2); X(c,(.09,.095,.13),'pelo',(0,0,0),1); X(d,(.12,.125,.12),'claro',(0,s,0),0)
    if not pelo: [C((x,y+.12,.78+b),(x*1.5,y+.22,.98+b+h),.06,.006,'marca',5) for x,h in((-.12,0),(.02,.06),(.14,.0))]
def cobra(f,mo,cap=0,cabs=1,naga=0,peixe=0):
    av=AV[f] if mo=='bate' else 0; m=mo=='morre'; n=14; pts=[]
    for k in range(n+1): u=k/n; w=S(u*7-(f*TAU if mo=='corre' else 0))*(.17*(1-u*.7)); pts.append(V3(w,.52-u*.62-(av if u>.6 else 0)*(u-.6)*2,.075+.02*u))
    for k in range(n): r=lambda j:.025+.085*min(1,j/n*1.8); C(pts[k],pts[k+1],r(k),r(k+1),'pelo',10); E(pts[k+1],(r(k+1),)*3,'pelo'); k%2==0 and k>2 and C(pts[k]+V3(0,0,r(k)*.8),pts[k]+V3(0,.05,r(k)+.055),.035,.004,'crina',5)
    b=pts[-1]; heads=[0] if cabs==1 else [-.24,0,.24]
    if naga:
        z=0 if not m else -.3; a=b+V3(0,.02,0); t=a+V3(0,-.02,.34+z); C(a,t,.105,.09,'pelo',11); E(t+V3(0,0,.1),(.15,.105,.15),'claro'); E(t+V3(0,-.03,.02),(.09,.08,.12),'claro'); h=t+V3(0,-.03,.34); C(t+V3(0,0,.2),h,.05,.05,'claro'); E(h,(.095,.1,.11),'claro'); [C(h+V3(s*.07,.03,.02),h+V3(s*.2,.09,.1),.07,.004,'crina',5) for s in(-1,1)]; C(h+V3(0,.0,.08),h+V3(0,.12,.17),.05,.004,'crina',5); olhos(h,.045,-.09,.02,.025); E(t+V3(0,-.02,.1),(.155,.1,.07),'metal')
        u=[.05,.3,-.05,0][f] if mo=='bate' else 0; p=t+V3(.22,-.2-(.14 if mo=='bate' and f==2 else 0),.04+u*.5); C(t+V3(.13,0,.17),p,.042,.035,'claro',8); C(t+V3(-.13,0,.17),t+V3(-.22,-.12,.0),.042,.035,'claro',8); dr=V3(0,-.55,.75) if mo!='bate' or f in(0,3) else V3(0,-.2,1) if f==1 else V3(0,-1,.0); dr.normalize(); C(p-dr*.38,p+dr*.42,.016,.016,'crina',6); [C(p+dr*.4+V3(j*.05,0,0),p+dr*.58+V3(j*.06,0,0),.018,.003,'metal',5) for j in(-1,0,1)]; return
    for i,x in enumerate(heads):
        z=(.32+(.1 if i==1 and cabs>1 else 0)) if not m else .02; c=b+V3(x*.6,.06,z*.55); h=b+V3(x,-.1-av*1.1,z+(.06*S(f*TAU+i) if mo=='corre' else 0)+(.08 if mo=='bate' and f==1 else 0)); C(b,c,.095,.085,'pelo'); E(c,(.085,)*3,'pelo'); C(c,h,.085,.07,'pelo')
        if cap: E(h.lerp(c,.35)+V3(0,.03,0),(.2,.05,.17),'claro',(.3,0,0))
        E(h,(.095,.12,.08),'pelo'); C(h+V3(0,-.08,-.01),h+V3(0,-.22,-.03),.07,.04,'pelo'); mo=='bate' and f>0 and C(h+V3(0,-.05,-.05),h+V3(0,-.18,-.12),.05,.03,'boca'); [C(h+V3(s*.03,-.19,-.03),h+V3(s*.03,-.2,-.1),.014,.003,'dente',5) for s in(-1,1)]; olhos(h,.06,-.08,.04,.024)
        if peixe: C(h+V3(0,.06,.05),h+V3(0,.2,.2),.06,.004,'crina',4); [C(h+V3(s*.07,.04,0),h+V3(s*.22,.12,.05),.055,.004,'crina',4) for s in(-1,1)]
        if not cap and not peixe: [C(h+V3(s*.05,.02,.05),h+V3(s*.09,.13,.14),.028,.003,'crina',6) for s in(-1,1)]
def olho(f,mo):
    b=.05*S(f*TAU); av=AV[f] if mo=='bate' else 0; m=mo=='morre'; z=.52+b if not m else .22; c=V3(0,-av,z); E(c,(.25,.25,.24),'pelo'); E(c+V3(0,-.09,.01),(.19,.19,.17),'claro'); E(c+V3(0,-.2,.01),(.1,.1,.1),'luz'); E(c+V3(0,-.275,.01),(.035,.04,.07),'boca')
    for k in range(9): a=k*TAU/9; q=c+V3(S(a)*.17,Co(a)*.15+.04,-.15); C(q,(q.x*1.5+.04*S(f*TAU+k),q.y*1.5,(.08+.05*(k%3)) if not m else .03),.045,.006,'pelo',6)
    for k in range(6): a=-1.3+k*.52; q=c+V3(S(a)*.2,.03,Co(a)*.2); p=q+V3(S(a)*.15,-.02+.03*S(f*TAU+k),Co(a)*.15); C(q,p,.02,.018,'pelo',6); E(p,(.035,)*3,'luz')
def ovo(f,mo):
    w=.06*S(f*TAU) if mo!='morre' else 0; h=1 if mo!='morre' else .35; E((w,0,.3*h),(.22,.21,.31*h),'pelo',(0,w,0)); [P((S(a)*.17+w,Co(a)*.17,(.25+.12*(k%3))*h),(.06,.05,.07),'marca',(a,0,a),k) for k,a in enumerate((0,1.1,2.2,3.3,4.2,5.2))]; [P((S(a)*.27,Co(a)*.25,.05),(.09,.08,.07),'claro',(a,0,0),k) for k,a in enumerate((.3,1.4,2.7,3.8,5.1))]
exec(open('fera_novo.py').read())
E_=dict(olho=(30,22,28),dente=(248,238,214),focinho=(48,46,62)); BRILHO=('olho','luz')
def Q(k,**c): cores(**{**E_,**c}); return lambda f,m:quad(f,m,**k)
def D_(fn,**c): cores(**{**E_,**c}); return fn
CAT=dict(
 loba3=lambda:loba3_(),guaxinim=lambda:guaxinim_(),
 lobo=lambda:Q(dict(W=.12,cab=.105,foc=.15,fw=.048,pelos=1,dente=1.2),pelo=(122,130,152),claro=(204,208,218),crina=(76,80,104),pata=(98,104,128),olho=(255,206,74)),
 javali=lambda:Q(dict(H=.3,W=.17,pesc=(0,-.13,.0),cab=.13,foc=.14,fw=.07,rabo='curto',chifre='presa',dente=0,crina=1,corcova=1,pelos=.6,garupa=.88),pelo=(122,82,58),claro=(166,116,78),crina=(66,44,42),pata=(78,54,48),focinho=(214,138,116)),
 pantera=lambda:Q(dict(H=.34,L=.44,W=.115,pesc=(0,-.14,.1),cab=.105,foc=.06,fw=.055,orelha='redonda',rabo='fino',crina=0,dente=1.4),pelo=(62,58,88),claro=(98,92,128),crina=(40,36,60),pata=(52,48,76),olho=(255,214,74)),
 hiena=lambda:Q(dict(H=.38,L=.38,W=.13,garupa=.8,pesc=(0,-.17,.14),cab=.1,foc=.14,fw=.055,orelha='redonda',manchas=1,pelos=.7,corcova=.6,dente=1.3),pelo=(190,146,92),claro=(226,196,146),crina=(92,62,50),pata=(110,76,58),olho=(255,206,74)),
 cervo=lambda:Q(dict(H=.5,L=.4,W=.13,pesc=(0,-.13,.3),cab=.085,foc=.13,fw=.04,orelha='ponta',rabo='curto',chifre='galhada',casco=1,dente=0,crina=0,tp=.04),pelo=(160,104,64),claro=(222,190,148),crina=(120,76,52),pata=(120,78,54),casco=(58,44,48),chifre=(226,208,172)),
 raposa=lambda:Q(dict(H=.24,L=.27,W=.085,pesc=(0,-.1,.11),cab=.08,foc=.11,fw=.03,dente=0,crina=0,tp=.03),pelo=(222,116,50),claro=(248,232,212),crina=(120,60,44),pata=(74,48,50)),
 coelho=lambda:Q(dict(H=.14,L=.17,W=.085,pesc=(0,-.05,.08),cab=.065,foc=.03,fw=.03,orelha='longa',rabo='curto',dente=0,crina=0,garupa=1.25,tp=.028),pelo=(206,186,160),claro=(248,242,232),crina=(160,136,116),pata=(190,168,144),focinho=(226,140,140)),
 lagarto=lambda:Q(dict(H=.17,L=.36,W=.13,pesc=(0,-.14,.05),cab=.1,foc=.14,fw=.07,orelha=None,rabo='lagarto',crina=0,aberto=.14,placas=.6,vela=1,listras=1),pelo=(196,138,70),claro=(238,206,136),crina=(206,84,50),pata=(166,112,60),focinho=(120,70,50),olho=(255,226,90)),
 draco=lambda:Q(dict(H=.34,L=.36,W=.13,pesc=(0,-.2,.24),cab=.1,foc=.15,fw=.055,orelha=None,chifre='par',rabo='lagarto',crina=0,placas=1,asas=('couro',.8),dente=1.2),pelo=(86,92,170),claro=(170,176,224),crina=(58,54,120),pata=(66,70,136),asa=(66,70,136),membr=(132,104,196),chifre=(232,222,200),olho=(255,214,74)),
 dragao=lambda:Q(dict(H=.44,L=.46,W=.19,pesc=(0,-.26,.36),cab=.125,foc=.2,fw=.075,orelha=None,chifre='par',rabo='lagarto',crina=0,placas=1.5,asas=('couro',1.0),dente=1.6,tp=.075,ta=1.15),pelo=(122,40,52),claro=(226,160,96),crina=(70,26,40),pata=(92,32,44),asa=(92,32,44),membr=(190,74,56),chifre=(236,224,196),olho=(255,226,90)),
 aranha=lambda:D_(lambda f,m:inseto(f,m,'aranha'),pelo=(74,60,92),marca=(206,84,70),pata=(52,44,70),olho=(255,92,80)),escorpiao=lambda:D_(lambda f,m:inseto(f,m,'escorpiao'),pelo=(196,132,62),claro=(230,176,92),pata=(156,98,52),ferrao=(120,44,50)),
 besouro=lambda:D_(lambda f,m:inseto(f,m,'besouro'),pelo=(60,142,92),claro=(104,186,112),pata=(44,60,66),marca=(236,206,96),dente=(230,214,170),olho=(255,120,80)),caranguejo=lambda:D_(lambda f,m:inseto(f,m,'caranguejo'),pelo=(214,86,58),claro=(246,186,134),pata=(176,62,52),marca=(255,226,180)),
 lodo=lambda:D_(lodo,pelo=(94,164,82),claro=(160,214,110),boca=(38,60,48)),fungo=lambda:D_(fungo,pelo=(200,70,62),claro=(240,220,190),pata=(196,164,132),marca=(255,240,214),boca=(80,48,56)),planta=lambda:D_(planta,pelo=(196,60,96),folha=(74,146,66),pata=(92,84,54),boca=(74,24,48),marca=(250,196,120)),
 elemental=lambda:D_(elem,pelo=(84,110,190),claro=(142,176,232),luz=(170,240,255),olho=(255,255,255)),espectro=lambda:D_(espectro,pelo=(92,124,150),claro=(206,232,236),boca=(24,26,46),luz=(140,255,230),olho=(140,255,230)),
 golem=lambda:D_(lambda f,m:gigante(f,m),pelo=(126,124,140),claro=(166,164,176),luz=(120,226,255),marca=(96,140,80),olho=(120,226,255)),yeti=lambda:D_(lambda f,m:gigante(f,m,1),pelo=(214,226,240),claro=(240,246,252),cara=(120,140,186),olho=(255,90,80)),
 serpente=lambda:D_(lambda f,m:cobra(f,m,1),pelo=(56,140,132),claro=(196,222,140),crina=(36,92,104),boca=(150,44,66),olho=(255,214,74)),enguia=lambda:D_(lambda f,m:cobra(f,m,0,1,0,1),pelo=(72,110,196),claro=(160,206,240),crina=(120,220,240),boca=(120,40,80),olho=(255,244,160)),hidra=lambda:D_(lambda f,m:cobra(f,m,0,3),pelo=(86,132,74),claro=(186,206,120),crina=(56,84,60),boca=(150,44,66),olho=(255,120,70)),naga=lambda:D_(lambda f,m:cobra(f,m,0,1,1),pelo=(44,132,150),claro=(132,206,196),crina=(214,96,110),metal=(232,190,90),olho=(255,226,90)),
 olhao=lambda:D_(olho,pelo=(96,62,130),claro=(246,236,228),luz=(236,84,96),boca=(28,18,34)),ovo=lambda:D_(ovo,pelo=(120,50,70),marca=(196,96,84),claro=(90,72,84)),
 leao=lambda:Q(dict(H=.46,L=.44,W=.17,pesc=(0,-.17,.2),cab=.15,foc=.09,fw=.075,orelha='redonda',rabo='leao',juba=1,crina=0,dente=1.6,tp=.07),pelo=(255,206,90),claro=(255,240,180),crina=(244,160,44),pata=(255,220,120),focinho=(226,130,36),olho=(255,255,255),dente=(255,255,255)),
 # montarias (com sela) e voadores
 cavalo=lambda:Q(dict(H=.56,L=.44,W=.17,pesc=(0,-.2,.32),cab=.1,foc=.2,fw=.055,rabo='cavalo',casco=1,dente=0,crina=2,sela=1,tp=.055),pelo=(160,100,60),claro=(190,132,86),crina=(74,48,44),pata=(120,74,50),casco=(52,42,48),sela=(120,62,44),manta=(52,92,176)),
 tigre=lambda:Q(dict(H=.5,L=.48,W=.17,pesc=(0,-.2,.16),cab=.15,foc=.08,fw=.075,orelha='redonda',rabo='fino',crina=0,dente=2.4,manchas=1,sela=1,tp=.075),pelo=(120,130,170),claro=(222,228,240),crina=(56,60,96),pata=(150,160,196),olho=(120,240,255),sela=(92,72,140),manta=(116,92,190)),
 lobog=lambda:Q(dict(H=.52,L=.46,W=.18,pesc=(0,-.2,.18),cab=.14,foc=.2,fw=.07,dente=1.4,sela=1,tp=.07),pelo=(112,104,112),claro=(180,170,166),crina=(66,58,68),pata=(86,78,88),olho=(255,206,74),sela=(110,62,44),manta=(170,50,50)),
 ave=lambda:Q(dict(H=.56,L=.32,W=.18,pesc=(0,-.16,.42),cab=.11,foc=.13,fw=.05,orelha=None,rabo='peludo',bico=1,crina=1,dente=0,sela=1,asas=('pena',.42),tp=.05),pelo=(236,200,150),claro=(250,234,206),crina=(214,84,56),pata=(222,160,66),bico=(236,160,60),asa=(222,120,70),membr=(246,190,110),sela=(150,52,52),manta=(236,190,90)),
 grifo=lambda:Q(dict(H=.54,L=.46,W=.18,pesc=(0,-.17,.26),cab=.13,foc=.13,orelha='ponta',rabo='leao',bico=1,crina=1,dente=0,sela=1,asas=('pena',1.15),tp=.065),pelo=(196,142,80),claro=(232,196,140),cara=(248,240,226),crina=(236,222,200),pata=(222,166,72),bico=(240,176,60),asa=(150,98,62),membr=(222,180,122),sela=(110,62,44),manta=(52,92,176)),
 hipogrifo=lambda:Q(dict(H=.58,L=.44,W=.165,pesc=(0,-.18,.34),cab=.11,foc=.13,orelha='ponta',rabo='cavalo',bico=1,crina=1,casco=1,dente=0,sela=1,asas=('pena',1.15),tp=.055),pelo=(112,134,186),claro=(196,212,236),cara=(240,244,252),crina=(82,92,156),pata=(100,116,168),casco=(56,52,76),bico=(250,206,110),asa=(92,104,170),membr=(186,202,238),sela=(92,72,140),manta=(116,92,190)),
 manticora=lambda:Q(dict(H=.54,L=.48,W=.19,pesc=(0,-.18,.2),cab=.14,foc=.1,fw=.07,orelha='redonda',rabo='ferrao',juba=1,dente=1.8,sela=1,asas=('couro',1.15),tp=.075),pelo=(190,92,56),claro=(228,152,96),crina=(92,36,40),pata=(150,70,50),asa=(110,44,48),membr=(196,84,66),olho=(255,226,90),sela=(74,56,60),manta=(140,40,44)))
MONT=N.split('_')[0] in('cavalo','tigre','lobog','ave','grifo','hipogrifo','manticora')
VOO=N.endswith('_v'); base=N[:-2] if VOO else N; fn=CAT[base]()
if N=='dragao' and G: PX=296; Z0=.72; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='CAMERA']; camera(sc,PX/PP,(0,0,Z0),PX,ss=3,elev=40)
if VOO: PX=240; Z0=.6; K0=1.2; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='CAMERA']; camera(sc,PX/PP,(0,0,Z0),PX,ss=3,elev=40)
MONT=base in('cavalo','tigre','lobog','ave','grifo','hipogrifo','manticora'); 
if MONT and not VOO: PX=150; Z0=.5; K0=1.2; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='CAMERA']; camera(sc,PX/PP,(0,0,Z0),PX,ss=4,elev=40)
R.scale=(K0,)*3; SS=sc.render.resolution_x//PX; CORES=list(CR.values()); BR=tuple(i for i,k in enumerate(CR) if k in BRILHO)
FR=[((i+.25)/6,'corre') for i in range(6)]+([(i,'bate') for i in range(4)]+[(0,'morre')] if not MONT else [(.25*0,'para')]); FR=FR[:6] if VOO else FR; DS=(1,2,4) if T else (0,1,2,3,4,5,6,7); FR=[FR[1],FR[4],FR[-3],FR[-1]] if T and len(FR)>7 else FR; cels={}
IDLE='idle' in sys.argv; FR=[(i/4,'para') for i in range(4)] if IDLE else FR; DS=(1,2,6) if T and IDLE else DS
for q in FR:
    [bpy.data.objects.remove(o) for o in VIV]; VIV.clear(); 
    if VOO: ob=globals()['quad']; globals()['_v']=1; import builtins; fnv=fn; quad=lambda f,m,**k:ob(f,m,**{**k,'voa':.12}); fnv(*q); quad=ob
    else: fn(*q)
    if N in('naga',) and q[1]=='morre':   # tomba de lado
        bpy.context.view_layer.update(); mx=Matrix.Translation((.35,0,.12))@Matrix.Rotation(math.radians(-84),4,'Y')@Matrix.Translation((0,0,-.05)); m0=[(o,o.matrix_local.copy()) for o in VIV]; [setattr(o,'matrix_local',mx@m) for o,m in m0]
    if IDLE: respira(VIV,FR.index(q))
    for d in DS: R.rotation_euler=(0,0,math.radians(45*d)); bpy.context.view_layer.update(); cels[d,q]=leve(sc,PX,CORES,BR,ss=SS,idm=idm,tmp=f'/tmp/f_{N}{G}.png')
W=Image.new('RGBA',(PX*len(FR),PX*len(DS))); [W.paste(Image.fromarray(cels[d,q]),(i*PX,j*PX)) for i,q in enumerate(FR) for j,d in enumerate(DS)]
nome=N+('_g' if G else '')+('_i' if IDLE else '')
if IDLE and not T: W.save(nome+'.png')
elif T: V=Image.new('RGBA',W.size,(96,130,72,255)); V.alpha_composite(W); V.save(f'/tmp/f_{nome}.png')
else:
    W.save(nome+'.png'); J=json.load(open('cores.json')) if os.path.exists('cores.json') else {}; J[N]={k:list(v) for k,v in CR.items()}; J.setdefault('_cel',{})[nome]=[PX,len(FR),round(PX/2+Z0*PP*math.cos(math.radians(40)))]; json.dump(J,open('cores.json','w'))
print('OK',nome,flush=True)
