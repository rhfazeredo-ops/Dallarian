"""Peças de luz do paladino: martelo sagrado (martelo_luz.png), asas (asas_luz.png 200 px, 4 col x 8 dir, pé 100,150) -> tudo em ouro"""
import sys; sys.argv=['x']; exec(open('pala41.py').read().split("if __name__=='__main__':")[0])
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.parent is not G: o.hide_render=True
OU=dict(b=(255,250,214),c=(255,226,120),d=(250,186,60),e=(226,138,36)); ML={k:mat('lz'+k,c) for k,c in OU.items()}; CL=list(OU.values())
TM={'aco':'c','ouro':'d','ouroc':'b','couro':'e'}
inv={M[k].name:v for k,v in TM.items()}
for o in G.children: o.data.materials[0]=ML[inv.get(o.data.materials[0].name,'d')]
rig.hide_render=True; R0.scale=(1,)*3; G.rotation_mode='QUATERNION'; G.location=(0,0,0); G.rotation_quaternion=Vector((.25,.1,-1)).to_track_quat('Z','Y'); G.scale=(1,)*3
PZ=128; camera(sc,PZ/95,(.12,0,-.42),PZ,ss=4,elev=40); idm=mat_id(); R0.rotation_euler=(0,0,math.radians(200)); up(); a=leve(sc,PZ,CL,(0,),idm=idm,tmp='/tmp/lz.png'); Image.fromarray(a).save('martelo_luz.png')
for o in G.children: o.hide_render=True
PX=200; camera(sc,PX/PP,(0,0,50/(PP*math.cos(math.radians(40)))),PX,ss=4,elev=40); idm=mat_id(); W=Image.new('RGBA',(PX*4,PX*8)); R0.scale=(K,)*3
AS=[]
def pena(a,b,r0,r1,m): o=co(a,b,r0,r1,8); o.scale=(1,.45,1) if 0 else o.scale; o.data.materials.append(ML[m]); o.parent=R0; o.matrix_parent_inverse=Matrix(); AS.append(o)
for f in range(4):
    [bpy.data.objects.remove(o) for o in AS]; AS.clear(); ab=[1.0,1.18,.86,.7][f]
    for s in(-1,1):
        def p(u,cai=0): a=ab*(1-.5*u); return Vector((s*(.03+u*math.cos(a)),-.22-.16*u,1.32+u*math.sin(a)-cai))
        pena(p(0),p(.62),.075,.06,'b'); pena(p(.62),p(1.15),.06,.02,'b')
        for k in range(9): u=.08+k*.13; L=.4+.62*math.sin((k+1)/9*math.pi*.6); q=p(u); e=Vector((s*(.02+.095*k),-.08,-L)); pena(q,q+e,.1,.02,'c' if k%2 else 'd')
        for k in range(6): u=.06+k*.16; q=p(u)+Vector((0,.05,0)); pena(q,q+Vector((s*.06*k,-.02,-.36)),.09,.03,'b' if k%2 else 'c')
    for d in range(8): R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); up(); W.paste(Image.fromarray(leve(sc,PX,CL,(0,),idm=idm,tmp='/tmp/lz.png')),(f*PX,d*PX))
W.save('asas_luz.png'); print('OK')
