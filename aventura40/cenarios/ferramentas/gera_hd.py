"""HEROI=paln python3 gera_hd.py folha|hab|sela [t]: roda o gerador de sempre e grava também a folha no dobro do tamanho (<nome>2*.png)"""
import sys,os; Q0=sys.argv[1]; TT='t' in sys.argv; sys.argv=['x']+(['t'] if TT else []); exec(open(Q0+'.py').read()); D2=DOBRO; q2=PX*2
if Q0=='folha': n=len(Q_); W=Image.new('RGBA',(q2*14,q2*16)); [W.paste(Image.fromarray(c),(i%n%14*q2,(i//n*2+i%n//14)*q2)) for i,c in enumerate(D2)]; nm='.png'
elif Q0=='hab': W=Image.new('RGBA',(q2*12,q2*2*len(DS))); [W.paste(Image.fromarray(c),(i//len(DS)%12*q2,(i%len(DS)*2+i//len(DS)//12)*q2)) for i,c in enumerate(D2)]; nm='_hab.png'
else: W=Image.new('RGBA',(q2,q2*8)); [W.paste(Image.fromarray(c),(0,k*q2)) for k,c in enumerate(D2)]; nm='_sela.png'
W.save('/tmp/hd_t.png' if TT else NOME+'2'+nm); print('PRONTO',Q0,W.size)
