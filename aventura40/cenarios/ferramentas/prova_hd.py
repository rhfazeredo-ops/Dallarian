import sys,os,time; os.environ['HEROI']='paln'; exec(open('heroi.py').read()); camera(sc,PX/PP,(0,0,.95),PX,ss=4,elev=40); idm=mat_id()
L=[(0,('p',0)),(1,('p',0)),(6,('p',0)),(4,('p',0)),(2,('p',0)),(7,('c',2))][:int(os.environ.get('N',6))]; U=[]; t=time.time()
for d,(q,i) in L: DIR=d; faz(q,i); R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); up(); U.append(leve(sc,PX,CORES,BRI,idm=idm,tmp='/tmp/hd.png')); print(d,q,i,round(time.time()-t,1),flush=True)

W=Image.new('RGBA',(3*600,2*600),(96,130,72,255))
for k,c in enumerate(DOBRO): W.alpha_composite(Image.fromarray(c[40:140,75:175]).resize((600,600),0),(k%3*600,k//3*600))
W.convert('RGB').save('/tmp/cb.png'); W=Image.new('RGBA',(3*600,2*600),(96,130,72,255))
for k,c in enumerate(DOBRO): W.alpha_composite(Image.fromarray(c[40:240,30:230]).resize((600,600),0),(k%3*600,k//3*600))
W.convert('RGB').save('/tmp/hd2.png')
