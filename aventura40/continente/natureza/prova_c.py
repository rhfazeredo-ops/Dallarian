import foto; from foto import *; import sys
T=dict(t1=lambda:arvore(1,7.6,F1,CARV),t2=lambda:arvore(5,7.2,F2,OUT),t3=lambda:arvore(3,7.0,F3,CARV2,fruta='#d8322e'),t4=lambda:pinho(2),t5=lambda:betu(2),t6=lambda:arb(1,CARV),t7=lambda:arb(2,LIMA,fl='#ffffff'),t8=lambda:arvore(7,7.4,FT,TEAL,tam=.26,agulha=True))
foto.PECAS.clear(); foto.PECAS.update(T); tudo(sys.argv[1:] or list(T),'qc')
