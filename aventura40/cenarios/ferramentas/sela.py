import sys; T='t' in sys.argv; sys.argv=['x']; exec(open('heroi.py').read()); NOME={'pal':'paladino'}.get(HRN,HRN)
camera(sc,PX/PP,(0,0,.95),PX,ss=4,elev=40); idm=mat_id(); cels=[]
base('Idle_Loop',0); m=ler('pelvis'); olha(10)
for l,s in(('_l',-1),('_r',1)): braco(l,Vector((s*.36,.12,.42)),(s*.9,1.6,1.0),('thigh','calf'))
c=delta('spine_03')@Vector((0,0,1.2)); braco('_l',c+Vector((-.1,.38,-.2)),c+Vector((-.9,-.3,-.5))); braco('_r',c+Vector((.1,.38,-.2)),c+Vector((.9,-.35,-.5))); acessorios(.25,0); rastro(-1); martelo(c+Vector((.1,-.3,.0)),Vector((-.6,-.05,.75)).normalized(),.2)
for d in range(8): R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); up(); cels.append(leve(sc,PX,CORES,BRI,idm=idm,tmp=f'/tmp/sela_{HRN}.png'))
W=Image.new('RGBA',(PX,PX*8)); [W.paste(Image.fromarray(c),(0,k*PX)) for k,c in enumerate(cels)]; W.save(NOME+'_sela.png'); V=Image.new('RGBA',(PX*8,PX),(96,130,72,255)); [V.alpha_composite(Image.fromarray(c),(k*PX,0)) for k,c in enumerate(cels)]; V.resize((V.width*2,V.height*2),0).crop((0,0,PX*12,PX*2)).save('/tmp/sela_v_'+HRN+'.png'); print('OK')
