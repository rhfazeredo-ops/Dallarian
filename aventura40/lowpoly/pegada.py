from cena_lp import *
sc=cena(); P,h=monta(); R,O=blender(P); sc.render.film_transparent=True; cam(sc,2.5,(0,0,1.),420,20); K=Image.new('RGB',(2940,840),(104,120,104)); n=len(MOV['Sword_Attack'])
L=[('Idle_Loop',0,-15),('Idle_Loop',20,35),('Idle_Loop',20,180),('Jog_Fwd_Loop',0,-30),('Jog_Fwd_Loop',5,-60),('Jog_Fwd_Loop',10,20),('Jog_Fwd_Loop',16,20)]+[('Sword_Attack',int(f),-25) for f in (0,4,7,10,12,18,24)]
for i,(a,f,g) in enumerate(L):
    h.quadro(a,f); aplica(P,O,h.T); R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,'/tmp/p.png'); K.paste(q,(i%7*420,i//7*420),q); m,t=h.T['MART']; e=h.peg('l')[0]; w=m.T@(e-t); print(a,f,'mao esq no cabo',np.round(w,2))
K.save('/tmp/p7.png')
