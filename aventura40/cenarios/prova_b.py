import os,sys; os.environ['TAM']='1512x1026'; os.environ['LEVE']='1'; sys.argv=['prova_b.py']+sys.argv[1:]
from kit import *
random.seed(4); C_=[(62,116,60),(82,142,64),(108,166,70),(134,186,80)]
def f(x,y,r): n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; return C_[max(0,min(3,int((n+.55)*3.3)))],0
chao(f)
E1=M3('e1',(210,206,222),(228,226,238),(244,242,250)); RX=[mat('rx%d'%i,c) for i,c in enumerate(((92,78,176),(108,94,196),(80,66,156)))]; BAR=M3('ba',(214,178,122),(230,198,142),(240,214,162),1.4)
casa_elfa(-11.5,3.6,1,E1,RX); casa_barro(-6.6,4,3.8,2.8,2.4,BAR); moinho(-2,4.2); tenda(2.6,4.4,1,LON[1],SECA); anjo(6,4); porta_dg(10.4,4.4)
poco(-12.6,-1.6); banca(-10,-1.4,LON[1]); poste(-8.2,-1.6); poste2(-7.4,-1.6); fogueira(-6,-1.6); braseiro(-4.4,-1.6); barraca(-2.4,-1.4,LON[2]); arco(1.6,-1.6); coluna(4.4,-1.6,2.4); coluna(6.0,-1.6,1.2); murete(7.2,-1.6,4); totem(11.2,-1.6); lua(12.6,0.6)
cerca([(-13.4,-5),(-10,-5)]); estacas(-9.2,-5,6); tumulo(-6,-5); tumulo(-5,-5,1); altar(-2.4,-5.2); costelas(1,-6.4,.8); caveira(5,-5.6,.8); naufragio(10,-5)
s=Peca(); barril(s,-13,-7.8); caixote(s,-12,-7.8); s.fecha('tr',-8); piramide(-6,-10.5) if 0 else None
fecha('prova_b',lambda x,y:True,[(255,150,50),(236,92,98),(250,214,96),(108,200,226)],(0,-3.4))
