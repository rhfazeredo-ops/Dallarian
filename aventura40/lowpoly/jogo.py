from cena_lp import *; from PIL import ImageDraw,ImageFont,ImageFilter
sc=cena(); P,h=monta(); R,O=blender(P); sc.render.film_transparent=True; cam(sc,2.9,(0,0,.95),700,40); g=Image.open('/tmp/alb/chao.png').convert('RGB')
for (a,f,r),(x,y) in zip((('Idle_Loop',0,-20),('Jog_Fwd_Loop',16,30),('Sword_Attack',9,-20)),((640,440),(1050,440),(480,700))):
    if y>600: continue
    h.quadro(a,f); aplica(P,O,h.T); R.rotation_euler=(0,0,math.radians(r)); q=C3.foto(sc,'/tmp/p.png').resize((312,312),Image.LANCZOS); s=Image.new('L',g.size,0); ImageDraw.Draw(s).ellipse((x-50,y-14,x+50,y+16),fill=115); g.paste((14,26,18),(0,0),s.filter(ImageFilter.GaussianBlur(4))); g.paste(q,(x-156,y-236),q)
c=g.crop((430,150,1190,520)).resize((1520,740),Image.LANCZOS); d=ImageDraw.Draw(c); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
for t,x in(('Novo',380),('Atual',765),('Novo',1180)): d.rectangle((x,14,x+20+len(t)*18,52),fill=(28,20,34)); d.text((x+10,18),t,font=f,fill=(255,240,214))
c.save('/home/claude/saida/dallarian_lowpoly_no_jogo.png')
