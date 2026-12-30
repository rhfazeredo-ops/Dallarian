from cena_lya import *
from PIL import ImageDraw,ImageFont
sc=cena(); P,h=monta(); R,O=blender(P); sc.render.film_transparent=True; bg=(104,120,104); W=3000; I=Image.new('RGB',(W,2700),bg); A=O['espada'],O['escudo']
def f(l,al,px,e,g,x,y): cam(sc,l,al,px,e); R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,'/tmp/lp.png'); I.paste(q,(x,y),q)
aplica(P,O,T0())
for i,g in enumerate((0,32,90,180)): f(2.02,(0,0,.95),700,3,g,i*750+25,0)
for o in A: o.hide_render=True
f(.83,(0,0,1.50),1000,0,0,0,700); f(.83,(0,0,1.50),1000,0,32,1000,700)
r=Image.open('/home/claude/ref_cruzada/original.png').convert('RGB').crop((742,129,1484,870)); a=np.asarray(r).astype(int); v=(a[...,1]>150)&(a[...,0]<110)&(a[...,2]<110); a[v]=bg; r=Image.fromarray(a.astype(np.uint8)); I.paste(r.resize((1000,1000),Image.LANCZOS),(2000,703))
for o in A: o.hide_render=False
S=[('Parado',0),('Correr',4),('Correr',10),('GolpeLado',13),('GolpeLado',17),('GolpeLado',21),('GolpeCima',18),('GolpeCima',24)]
for i,(ac,q) in enumerate(S):
    aplica(P,O,h.quadro(ac,q))
    for k,g in enumerate((-15,60)): f(2.55 if ac=='GolpeCima' else 2.3,(0,-.1,1.05),500,14,g,i*365,1700+k*500)
I.save('/home/claude/saida/lyandra_prova.png')
