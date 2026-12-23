"""Bichos de quatro patas: python3 bicho.py lobo|javali|lobo2|javali2 -> <id>.png (célula 96, 11 colunas: correr 6, atacar 4, caído 1; 8 direções; pé em 48,58)"""
import sys
from cena3d import *
from pix import *
from mathutils import noise
N=sys.argv[1]; JA='javali' in N; EL=N.endswith('2'); PP=54; PX=96; Z0=.25; K=(1.0 if JA else 1.02)*(1.1 if EL else 1); sc=zera(); bpy.data.objects['sol'].data.energy=3.3; camera(sc,PX/PP,(0,0,Z0),PX,ss=4,elev=40); idm=mat_id()
CR=(dict(pelo=(122,82,58),claro=(166,116,78),crina=(66,44,42),pata=(78,54,48),focinho=(214,138,116),olho=(30,22,28),dente=(248,238,214)) if JA else dict(pelo=(122,130,152),claro=(204,208,218),crina=(76,80,104),pata=(98,104,128),focinho=(48,46,62),olho=(255,206,74),dente=(248,244,236)))
if EL: CR.update(dict(pelo=(92,56,50),claro=(140,82,62),crina=(40,30,38),olho=(255,84,60)) if JA else dict(pelo=(70,72,98),claro=(150,156,182),crina=(40,40,62),olho=(255,84,60)))
M={k:mat(k,c) for k,c in CR.items()}; CORES=list(CR.values()); R=bpy.data.objects.new('r',None); sc.collection.objects.link(R); R.scale=(K,)*3
def es(l,e,m,ru=0,r=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,location=l,rotation=r); o=bpy.context.object
    if ru:
        for v in o.data.vertices: v.co*=1+ru*noise.noise(v.co*4)
    o.scale=e; o.data.materials.append(M[m]); bpy.ops.object.shade_smooth(); o.parent=R; return o
def cn(m,r0,r1): bpy.ops.mesh.primitive_cone_add(vertices=8,radius1=r0,radius2=r1,depth=1); o=bpy.context.object; o.data.materials.append(M[m]); bpy.ops.object.shade_smooth(); o.parent=R; o.rotation_mode='QUATERNION'; return o
def liga(o,a,b): a,b=Vector(a),Vector(b); d=b-a; o.location=(a+b)/2; o.scale=(1,1,max(d.length,.01)); o.rotation_quaternion=d.to_track_quat('Z','Y')
H=.30 if JA else .36   # altura do tronco; frente = -Y
if JA:
    CO=[es((0,.14,H+.02),(.17,.27,.17),'pelo',.08),es((0,-.1,H+.05),(.185,.2,.2),'pelo',.08),es((0,.02,H-.08),(.13,.3,.09),'claro')]; CA=[es((0,-.32,H+.03),(.13,.16,.135),'pelo'),es((0,-.46,H-.03),(.075,.11,.07),'claro'),es((0,-.56,H-.03),(.06,.025,.052),'focinho')]
    CA+=[es((s*.075,-.42,H+.075),(.02,.02,.024),'olho') for s in(-1,1)]; CRI=[cn('crina',.05,.012) for _ in range(7)]; OR=[cn('pelo',.045,.005) for _ in(0,1)]; DE=[cn('dente',.024,.004) for _ in(0,1)]; RA=[cn('crina',.015,.012)]
else:
    CO=[es((0,.2,H),(.115,.2,.12),'pelo',.08),es((0,-.06,H+.02),(.135,.21,.155),'pelo',.1),es((0,-.17,H-.03),(.1,.11,.13),'claro',.1),es((0,.08,H-.07),(.085,.24,.06),'claro')]; CA=[es((0,-.32,H+.15),(.1,.115,.095),'pelo'),es((0,-.42,H+.115),(.055,.1,.045),'claro'),es((0,-.51,H+.125),(.026,.022,.022),'focinho'),es((0,-.3,H+.08),(.1,.09,.07),'claro',.1)]
    CA+=[es((s*.055,-.39,H+.18),(.02,.02,.022),'olho') for s in(-1,1)]; CRI=[cn('crina',.055,.01) for _ in range(5)]; OR=[cn('crina',.045,.004) for _ in(0,1)]; DE=[cn('dente',.014,.003) for _ in(0,1)]; RA=[cn('pelo',.05,.075),cn('claro',.075,.012)]
LG=[(cn('pelo',.075 if i<2 else .085,.05),cn('pata',.045,.032),es((0,0,0),(.045,.06,.03),'crina' if JA else 'claro')) for i in range(4)]; B0={o:(o.location.copy(),o.scale.copy(),o.rotation_euler.copy()) for o in CO+CA}
def pose(f,modo):
    b=av=ab=0; ds=0
    if modo=='corre': b=.03*math.sin(f*math.tau*2)+.01; ab=.03*math.sin(f*math.tau)
    if modo=='bate': av=[-.07,-.12,.2,.1][int(f)]; ab=[-.06,-.1,.05,.0][int(f)] if JA else [.02,.08,-.02,0][int(f)]
    if modo=='morre': b=-H+.13
    for o in CO: l,s,r=B0[o]; o.location=l+Vector((0,-av*.6,b)); o.scale=s
    for o in CA: l,s,r=B0[o]; o.location=l+Vector((0,-av,b+ab))
    dy=Vector((0,-av,b+ab))
    if JA:
        for k,o in enumerate(CRI): y=-.3+k*.08; a=Vector((0,y-av*.8,H+.17+.05*math.sin(min(1,(k+1)/4)*2)+b)); liga(o,a-Vector((0,0,.04)),a+Vector((0,.05,.085)))
        for s,o in zip((-1,1),OR): a=Vector((s*.09,-.27,H+.13))+dy; liga(o,a,a+Vector((s*.045,.03,.1)))
        for s,o in zip((-1,1),DE): a=Vector((s*.055,-.5,H-.05))+dy; liga(o,a,a+Vector((s*.05,-.035,.09)))
        liga(RA[0],(0,.38-av*.5,H+.07+b),(.05,.46-av*.5,H-.06+b))
    else:
        for k,o in enumerate(CRI): y=-.24+k*.085; a=Vector((0,y-av*.8,H+.14-.012*k+b)); liga(o,a-Vector((0,0,.03)),a+Vector((0,.08,.05)))
        for s,o in zip((-1,1),OR): a=Vector((s*.06,-.28,H+.22))+dy; liga(o,a,a+Vector((s*.015,.02,.105)))
        for s,o in zip((-1,1),DE): a=Vector((s*.03,-.47,H+.09))+dy; liga(o,a,a+Vector((0,0,-.045)))
        q=Vector((0,.37-av*.5,H+.03+b)); m=q+Vector((.02*math.sin(f*6.3),.16,-.03 if modo!='bate' else .06)); liga(RA[0],q,m); liga(RA[1],m,m+Vector((.03*math.sin(f*6.3+1),.17,-.02 if modo!='morre' else -.06)))
    for i,(u,v,p) in enumerate(LG):
        s=-1 if i%2==0 else 1; tr=i>=2; y=.24 if tr else -.15; q=Vector((s*(.1 if JA else .075),y-av*.6,H-.04+b)); ph=(f+[0,.12,.5,.62][i])%1; amp=.17 if JA else .22; st=math.cos(ph*math.tau)*amp; al=max(0,math.sin(ph*math.tau))*.11
        if modo!='corre': st=al=0
        if modo=='bate' and not tr: st=[.03,.05,-.14,-.08][int(f)]; al=[0,.1,.05,0][int(f)]
        pe=Vector((q.x,y+st-(av*.3),.03+al))
        if modo=='morre': pe=Vector((s*.28,y+(.1 if tr else -.1),.035))
        jo=(q+pe)/2+Vector((0,(.05 if tr else -.035),.02)); liga(u,q,jo); liga(v,jo,pe); p.location=pe+Vector((0,-.02,0))
F=[(i/6,'corre') for i in range(6)]+[(i,'bate') for i in range(4)]+[(0,'morre')]; T='t' in sys.argv; cels=[]
for d in((1,2) if T else range(8)):
    for q in F: pose(*q); R.rotation_euler=(0,0 if q[1]!='morre' else 0,math.radians(45*d)); bpy.context.view_layer.update(); cels.append(leve(sc,PX,CORES,(5,),idm=idm,tmp=f'/tmp/b_{N}.png'))
W=Image.new('RGBA',(PX*11,PX*(len(cels)//11))); [W.paste(Image.fromarray(c),(i%11*PX,i//11*PX)) for i,c in enumerate(cels)]
if T: V=Image.new('RGBA',W.size,(96,130,72,255)); V.alpha_composite(W); V.resize((W.width*2,W.height*2),0).save(f'/tmp/b_{N}_t.png')
else: W.save(N+'.png')
print('OK',N)
