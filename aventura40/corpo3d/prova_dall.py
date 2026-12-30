import sys; sys.argv=['dall.py']; from dall import *
sc=zera(); luz(sc); monta(); martelo(); R=bpy.data.objects.new('R',None); sc.collection.objects.link(R); [setattr(bl(p),'parent',R) for p in PE]; h=Heroi()
def cam(l,z,px,e=40):
    if sc.camera: bpy.data.objects.remove(sc.camera)
    camera(sc,l,(0,0,z),1,ss=1,elev=e); sc.render.resolution_x=sc.render.resolution_y=px
def tira(a,f,g): h.quadro(a,f); h.aplica(PE); R.rotation_euler=(0,0,math.radians(g)); return foto(sc,'/tmp/p.png')
import pickle; n=lambda a:len(h.m.R[a])
cam(3.0,1.0,630); Q={}
Q['idle']=tira('Idle_Loop',0,-20); Q['c0']=tira('Jog_Fwd_Loop',4,-45); Q['c1']=tira('Jog_Fwd_Loop',16,35); Q['at']=tira('Sword_Attack',9,-30); Q['ab']=tira('Sword_Attack',15,-30)
for k,q in Q.items(): q.save(f'/tmp/q_{k}.png')
G=[]
for i in range(48):
    g=-45; q1=tira('Jog_Fwd_Loop',(i*2)%24,g); q2=tira('Sword_Attack',min(37,(i%24)*2),g); L=Image.new('RGB',(1260,630),(74,128,58)); L.paste(q1,(0,0),q1); L.paste(q2,(630,0),q2); G.append(L.crop((0,60,1260,630)))
G[0].save('/home/claude/saida/dallarian_novo_mexendo.gif',save_all=True,append_images=G[1:],duration=60,loop=0)

cam(.8,1.6,700,8); [None]
h.aplica([]); 
for p in PE:
    if p.n!='martelo': p.o.data.vertices.foreach_set('co',p.P.ravel()); p.o.data.update()
    else: p.o.hide_render=True
I=Image.new('RGB',(2100,700),(110,125,110))
for i,(a,e) in enumerate(((0,8),(-38,8),(-30,40))):
    cam(.8,1.58,700,e); R.rotation_euler=(0,0,math.radians(a)); q=foto(sc,'/tmp/p.png'); I.paste(q,(i*700,0),q)
I.save('/home/claude/saida/dallarian_novo_de_perto.png')
