# sobrepoe modelo e desenho nas 4 vistas: esquerda desenho, meio modelo, direita contorno do desenho em cima do modelo
import sys; sys.argv=['dall.py']; import dall; dall.PORTE_ON=False; from dall import *
sc=zera(); luz(sc); monta(); R=bpy.data.objects.new('R',None); sc.collection.objects.link(R); [setattr(bl(p),'parent',R) for p in PE]
px=720; camera(sc,1.8*720/704,(0,0,.9),1,ss=1,elev=0); sc.render.resolution_x=sc.render.resolution_y=px; cam=sc.camera; O=Image.new('RGB',(720*4,1440),(205,205,205))
for i,(v,a) in enumerate((('frente',0),('esq',-90),('costas',180),('dir',90))):
    R.rotation_euler=(0,0,math.radians(a)); q=foto(sc,'/tmp/p.png'); d=Image.open(f'ref/{NM}_{v}.png'); h=d.height
    w=d.width; cx={'frente':w/2,'costas':w/2,'esq':-DY*h/1.8,'dir':w+DY*h/1.8}[v]; ox=int(360-cx); oy=int(712-h)
    A=Image.new('RGB',(720,720),(205,205,205)); A.paste(d,(ox,oy),d); O.paste(A,(i*720,0)); M=Image.new('RGB',(720,720),(205,205,205)); M.paste(q,(0,0),q)
    m=Image.new('L',(720,720),0); m.paste(d.split()[3],(ox,oy)); m=np.array(m)>127; g=np.array(A).astype(float).mean(-1); bd=(m^nd.binary_erosion(m,iterations=2))|((np.hypot(nd.sobel(nd.gaussian_filter(g,1),0),nd.sobel(nd.gaussian_filter(g,1),1))>120)&m)
    X=np.array(M); X[bd]=(255,0,200); O.paste(Image.fromarray(X),(i*720,720)); s_=np.array(q)[...,3]>127; print(v,'sobreposicao',round((s_&m).sum()/(s_|m).sum(),3))
O.save('/tmp/v.png'); O.crop((0,0,1440,1440)).save('/tmp/va.png'); O.crop((1440,0,2880,1440)).save('/tmp/vb.png')
