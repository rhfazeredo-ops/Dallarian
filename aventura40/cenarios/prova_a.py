import os,sys; os.environ['TAM']='1512x1026'; os.environ['LEVE']='1'; sys.argv=['prova_a.py']+sys.argv[1:]
from kit import *
random.seed(4); C_=[(62,116,60),(82,142,64),(108,166,70),(134,186,80)]; E_=[(142,106,70),(172,132,86),(198,160,106)]; W_=[(40,104,150),(58,134,176),(92,170,200)]
def f(x,y,r):
    n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; d=abs(y+1.4+math.sin(x*.3)*.8)*.62+fbm(x,y,1.0,9)*.3; w=1.6-abs(x-11.5-math.sin(y*.4))
    if w>0: return W_[1 if fbm(x,y,1.1,8)<.2 else 2],-.42
    if w>-.5: return (214,190,140),-.42*(1+w/.5)
    if d<.85: return E_[0 if d>.72 or n<-.2 else 1 if n<.22 else 2],-.03
    return C_[max(0,min(3,int((n+.55)*3.3+(r-.5)*.2)))],.08*fbm(x,y,.4,2)
chao(f)
arvore(-11.5,3.2,1.0,0); arvore(-8,5,1.1,1); arvore(-9,-5.4,.9,2); pinheiro(-5.6,4.6,1.0); pinheiro(-4.2,6.2,.9,1); palma(8,6,1); morta(9.2,2.6,.8)
casa(-.5,3.6,4.4,3.0,porta=-.6); casa(5,3.4,3.8,2.8,tel=VERM)
for x,y,e,c in((-12.6,-3.6,.8,0),(-6.2,-4.4,.7,1),(-7,1.2,.8,None)): moita(x,y,e,None,FLO[c] if c is not None else None)
rocha(-11,.6,.7); rocha(-5,-5.6,.5); rocha(8.6,-4,.9); poste(-3.4,-.2); cerca([(-13,-6.6),(-8,-6.6)]); poco(-2.6,-5); banca(1.2,-4.6,LON[1]); fogueira(4.4,-5.6); barraca(6.4,-6,LON[2]); poste2(3.4,-3.4)
s=Peca(); barril(s,-.9,-6.6); caixote(s,-.2,-6.8); s.fecha('tralha',-7); coluna(10,-6.6,2.2); tumulo(-3.4,-7.6); cristal(9.2,-7.4,.8,CRIS[1])
tufos(160,lambda x,y:abs(y+1.4)>1.8 and x<9,[(66,130,60),(96,160,66),(150,200,86)])
fecha('prova_a',lambda x,y:True,[(255,150,50),(236,92,98),(250,214,96),(108,200,226)],(0,-1.4))
