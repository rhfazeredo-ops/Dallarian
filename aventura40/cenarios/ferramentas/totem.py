"""Totem Ancestral da Kazhra -> totem.png (96x128, pé em 48,112)"""
from cena3d import *
from pix import *
import random
sc=zera(); bpy.data.objects['sol'].data.energy=3.3; C=dict(mad=(150,92,54),made=(98,58,40),osso=(250,234,200),verm=(196,58,42),gema=(64,224,216),pedra=(110,112,130),pelo=(236,212,170),corda=(206,150,92),preto=(44,30,42)); M={k:mat(k,c) for k,c in C.items()}; R=bpy.data.objects.new('r',None); sc.collection.objects.link(R)
def p(o,m): o.data.materials.clear(); o.data.materials.append(M[m]); o.parent=R; return o
def co(a,b,r0,r1,m,n=12): a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r0,radius2=r1,depth=d.length,location=(a+b)/2); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); bpy.ops.object.shade_smooth(); return p(o,m)
def cx(l,d,m,r=(0,0,0)): bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=r); o=bpy.context.object; o.scale=d; q=o.modifiers.new('b','BEVEL'); q.width=.02; q.segments=2; return p(o,m)
def es(l,e,m): bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,location=l); o=bpy.context.object; o.scale=e; bpy.ops.object.shade_smooth(); return p(o,m)
def lo(l,s,m,e=.05): bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=s,radius2=0,depth=e,location=l,rotation=(-math.pi/2,0,0)); return p(bpy.context.object,m)
co((0,0,0),(0,0,1.75),.2,.17,'mad',10); co((0,0,.0),(0,0,.16),.27,.2,'pedra',9)
for z in(.45,.98): co((0,0,z),(0,0,z+.07),.215,.215,'corda')
# rosto do lobo em cima
cx((0,.02,1.5),(.42,.36,.42),'mad'); cx((0,.24,1.42),(.22,.24,.2),'made'); cx((0,.36,1.47),(.1,.05,.07),'preto')
for q in(-1,1): co((q*.15,-.02,1.68),(q*.2,-.04,1.96),.09,.01,'made',4); es((q*.11,.2,1.56),(.05,.04,.04),'gema'); co((q*.06,.34,1.35),(q*.06,.35,1.24),.025,.003,'osso',6); co((q*.2,0,1.3),(q*.62,-.02,1.42),.07,.05,'made',6); [co((q*(.34+.1*k),-.02,1.36),(q*(.36+.12*k),.0,1.06-.02*k),.05,.006,'pelo' if k%2 else 'verm',5) for k in range(4)]; co((q*.6,-.02,1.42),(q*.7,-.04,1.62),.045,.004,'osso',6)
cx((0,.17,.74),(.26,.05,.34),'made'); lo((0,.21,.76),.13,'gema'); lo((0,.24,.76),.07,'made',.04); lo((0,.23,.28),.07,'gema')
for a in range(7): b=a*math.tau/7+.3; es((math.cos(b)*.3,math.sin(b)*.3,.04),(.09,.08,.07),'pedra')
PX=128; PP=36; camera(sc,PX/PP,(0,0,.92),PX,ss=4,elev=40); R.rotation_euler=(0,0,math.pi+.35); R.scale=(1.05,)*3; bpy.context.view_layer.update(); idm=mat_id(); a=leve(sc,PX,list(C.values()),(4,),idm=idm,tmp='/tmp/to.png'); ys,xs=np.where(a[...,3]>0); print('OK',xs.min(),xs.max(),ys.min(),ys.max()); Image.fromarray(a).save('totem.png')
