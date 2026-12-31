import os,sys; os.environ['EXTRAI']='1'; Q=sys.argv[1].split(','); sys.argv=['gera.py','lunaria']; os.environ['TAM']='1512x1026'
from kit import *
import kit,modelos5 as A,bpy,folhao,time
from extrai import malha
from PIL import Image
F=dict(lua=lambda i:A.casa_lua(0,0,1.1,'casa'),sol=lambda i:A.casa_sol(0,0,1.1,'casa'),gor=lambda i:A.casa_gor(0,0,1.1,'casa'),des=lambda i:A.casa_deserto(0,0,4.2,3.0,'casa'),mar=lambda i:A.casa_mar(0,0,4.2,3.0,'casa'),t_hum=lambda i:A.torre_hum(0,0),t_nev=lambda i:A.torre_hum(0,0,1),t_gor=lambda i:A.torre_gor(0,0),t_lua=lambda i:A.torre_elfa(0,0,1),t_sol=lambda i:A.torre_elfa(0,0,0),t_des=lambda i:A.torre_des(0,0),anjo=lambda i:A.anjo5(0,0),rocha=lambda i:rocha(0,0,.8+.2*i))
L=[]
for q in Q:
    n,_,i=q.partition('.'); i=int(i or 0); antes=set(o.name for o in cen.sc.objects); cen.PORTAS[:]=[(0,0,'casa')]*i; random.seed(i+3); F[n](i)
    for o in cen.sc.objects:
        if o.name not in antes and o.type=='MESH': v=malha(o); X=v[:,0]; Y=v[:,1]*cen.SE+v[:,2]*cen.CO; L.append((q+'|'+o.name,o,(X.min(),Y.min(),X.max(),Y.max())))
t=time.time(); R=folhao.faz(L); print(len(L),'pecas',round(time.time()-t))
x=y=lh=0; W=Image.new('RGBA',(3000,6000),(104,150,72,255))
for k,(a,_,_) in sorted(R.items(),key=lambda q:-q[1][0].shape[0]):
    h,w=a.shape[:2]
    if x+w>3000: x=0; y+=lh; lh=0
    i=Image.fromarray(a); W.paste(i,(x,y),i); x+=w; lh=max(lh,h)
W=W.crop((0,0,3000,y+lh)).convert('RGB'); W.save('/tmp/p5.png'); W.resize((1500,W.height//2),1).save('/tmp/p5m.png')
