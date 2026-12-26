"""Folha principal do herói: HEROI=pal0 python3 folha.py [t] -> <nome>.png (138 px, pé 69,91; 14 col, 2 linhas por direção: parado 4, corrida 8, ataque 8, magia 8)"""
import sys,os; exec(open('heroi.py').read()); teste='t' in sys.argv; NOME={'pal':'paladino'}.get(HRN,HRN)
camera(sc,PX/PP,(0,0,.95),PX,ss=4,elev=40); idm=mat_id(); cels=[]; DR_=[int(x) for x in os.environ['DIRS'].split(',')] if 'DIRS' in os.environ else range(8)
if teste: lista=[(d,q) for d,q in ((0,('p',0)),(1,('p',0)),(6,('p',0)),(4,('p',0)),(7,('c',1)),(2,('c',3)),(0,('c',5)),(3,('c',5)),(1,('a',2)),(1,('a',4)),(0,('a',5)),(1,('a',6)),(6,('a',5)),(1,('s',2)),(0,('s',4)),(2,('s',5)))]
else: lista=[(d,q) for d in DR_ for q in Q_]
for d,(t,i) in lista:
    if not teste and t not in os.environ.get('QF',t): cels.append(None); continue   # QF=c refaz só a corrida
    DIR=d; faz(t,i); R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); up(); cels.append(leve(sc,PX,CORES,BRI,idm=idm,tmp=f'/tmp/f_{HRN}.png'))
if teste:
    W=Image.new('RGBA',(1840,1840),(96,130,72,255)); [W.alpha_composite(Image.fromarray(c[14:129,11:126]).resize((460,460),0),(k%4*460,k//4*460)) for k,c in enumerate(cels)]; W.save(f'/tmp/f_{HRN}_t.png')
else: n=len(Q_); W=Image.open(NOME+'.png').convert('RGBA') if 'DIRS' in os.environ else Image.new('RGBA',(PX*14,PX*16)); [W.paste(Image.fromarray(c),(i%n%14*PX,(DR_[i//n]*2+i%n//14)*PX)) for i,c in enumerate(cels) if c is not None]; W.save(NOME+'.png')
print('OK',HRN,len(cels))
