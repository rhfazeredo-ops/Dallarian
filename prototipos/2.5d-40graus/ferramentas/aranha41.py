import sys
from cena3d import *
from pix import *
from mathutils import noise
CH=sys.argv[1]=='chefe'; K=1.75 if CH else 1.; PP=40; PX=192 if CH else 108; sc=zera(); camera(sc,PX/PP,(0,0,.35*K),PX,ss=4,elev=40); idm=mat_id()
CR=dict(corpo=(112,40,58),claro=(196,62,62),perna=(84,34,54),ponta=(226,92,70),marca=(255,196,64),olho=(255,232,130),presa=(250,226,170)) if CH else dict(corpo=(92,74,140),claro=(134,104,186),perna=(72,58,116),ponta=(170,138,220),marca=(176,240,84),olho=(255,92,92),presa=(240,226,200))
M={k:mat(k,c) for k,c in CR.items()}; CORES=list(CR.values())
R=bpy.data.objects.new('r',None); sc.collection.objects.link(R); R.scale=(K,)*3
def es(loc,e,m,seg=24,ru=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=loc); o=bpy.context.object
    if ru:
        for v in o.data.vertices: v.co*=1+ru*noise.noise(v.co*5)
    o.scale=e; o.data.materials.append(M[m]); bpy.ops.object.shade_smooth(); o.parent=R; return o
def seg(m,r0,r1):
    bpy.ops.mesh.primitive_cone_add(vertices=9,radius1=r0,radius2=r1,depth=1); o=bpy.context.object; o.data.materials.append(M[m]); bpy.ops.object.shade_smooth(); o.parent=R; o.rotation_mode='QUATERNION'; return o
def liga(o,a,b): a,b=Vector(a),Vector(b); d=b-a; o.location=(a+b)/2; o.scale=(1,1,d.length); o.rotation_quaternion=d.to_track_quat('Z','Y')
ab=es((0,.48,.5),(.4,.5,.38),'corpo',ru=.12); th=es((0,-.12,.4),(.25,.27,.19),'claro'); hd=es((0,-.4,.38),(.17,.17,.15),'corpo')
mk=[es((0,.36,.83),(.1,.14,.07),'marca',12),es((0,.62,.83),(.15,.12,.08),'marca',12),es((0,.86,.7),(.08,.08,.08),'marca',12)]; ol=[es((x,y,z),(r,r,r),'olho',8) for x,y,z,r in ((-.06,-.55,.43,.038),(.06,-.55,.43,.038),(-.12,-.5,.46,.03),(.12,-.5,.46,.03))]
pr=[seg('presa',.05,.008) for _ in range(2)]; LG=[(seg('perna',.05,.045),seg('perna',.045,.04),seg('ponta',.04,.012)) for _ in range(8)]
BASE={o:(o.location.copy(),o.scale.copy()) for o in [ab,th,hd]+mk+ol}
def pose(f=0,modo='anda'):
    b=0; av=0; lev=0; enc=0
    if modo=='anda': b=.025*math.sin(f*4*math.pi)
    if modo=='bate': av=[-.1,-.22,.34,.12][f]; lev=[.05,.16,-.02,0][f]
    if modo=='morre': b=-.16; enc=1
    for o,(l,s) in BASE.items(): o.location=l+Vector((0,-av if o not in (ab,*mk) else -av*.6,b+(lev if l.y<0 else -lev*.3)))
    for k,x in enumerate((-.06,.06)): a=Vector((x,-.52-av,.32+b+lev)); liga(pr[k],a,a+Vector((x*.4,-.1 if modo=='bate' else -.03,-.17)))
    for i in range(8):
        sd=-1 if i<4 else 1; j=i%4; an=math.radians([-52,-16,20,56][j]); R0=[.98,.95,.95,1.05][j]; p=(f+(.5 if (j+(i>=4))%2 else 0))%1; q=Vector((sd*.15,-.24+.1*j-av*.8,.4+b)); 
        st=(p/.5*2-1)*.15 if p<.5 else (1-(p-.5)/.5*2)*.15; al=0 if p<.5 else math.sin((p-.5)/.5*math.pi)*.24
        if modo!='anda': st=al=0
        pe=Vector((sd*math.cos(an)*R0,math.sin(an)*R0+st,al)); jo=Vector((sd*math.cos(an)*R0*.52,math.sin(an)*R0*.5+st*.5,.74+al*.6))
        if modo=='bate' and j==0: pe=[Vector((sd*.42,-.8,.45)),Vector((sd*.4,-.72,1.05)),Vector((sd*.24,-1.22,.12)),Vector((sd*.4,-1.0,.05))][f]; jo=[Vector((sd*.42,-.45,.85)),Vector((sd*.42,-.35,1.0)),Vector((sd*.34,-.72,.66)),Vector((sd*.4,-.6,.74))][f]
        if enc: jo=Vector((sd*.42,math.sin(an)*.42,.62)); pe=Vector((sd*.14,math.sin(an)*.3-.05,.66+.06*j))
        m=q.lerp(jo,.55)+Vector((0,0,.06)); liga(LG[i][0],q,m); liga(LG[i][1],m,jo); liga(LG[i][2],jo,pe)
cels=[]
for d in range(8):
    R.rotation_euler=(0,0,math.radians(45*d))
    for F in [(i/6,'anda') for i in range(6)]+[(i,'bate') for i in range(4)]+[(0,'morre')]: pose(*F); bpy.context.view_layer.update(); cels.append(leve(sc,PX,CORES,(4,5),idm=idm,tmp=f'/tmp/a{CH}.png'))
W=Image.new('RGBA',(PX*11,PX*8)); [W.paste(Image.fromarray(c),(i%11*PX,i//11*PX)) for i,c in enumerate(cels)]; W.save('chefe.png' if CH else 'aranha.png'); print('OK',W.size)
