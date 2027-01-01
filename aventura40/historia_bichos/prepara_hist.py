"""Cópia de trabalho das receitas + os três bichos da história (loba3, guaxinim, dentecego)."""
import re
S='/home/claude/mobs5/src/'; D='/home/claude/hist_art/src/'
# ---- fera.py: quad com pata faltando, olhar manso e pontos do corpo guardados
q=open(S+'fera_novo.py').read(); i=q.index('def quad('); j=q.index('def asa(',i); Q=q[i:j]
def t(a,b,n=1):
    global Q; assert Q.count(a)>=1,a; Q=Q.replace(a,b)
t('listras=0,vela=0):','listras=0,vela=0,manso=0,falta=None,amp_=.23):')
k=Q.index('    olhos(n1,cab*.6'); k2=Q.index("    if orelha=='ponta'",k)
Q=Q[:k]+"    olhar(n1,cab,pc,manso)\n"+Q[k2:]
t('    # patas com joelho e jarrete\n','''    TI=Matrix()
    if falta is not None:   # manca: sem apoio na frente o corpo cai para o lado que falta e mergulha; quando a pata boa chega, levanta
        w=TAU*(f-.02); fa=.5+.5*S(w) if mo=='corre' else [.55,.25,.9,.6][f] if mo=='bate' else 0 if mt else .42
        TI=Matrix.Translation((0,L*.46,H*.55))@Matrix.Rotation(.20*fa,4,'X')@Matrix.Rotation(.25*fa-.03,4,'Y')@Matrix.Translation((0,-L*.46,-H*.55-.012*fa))
        bpy.context.view_layer.update()
        for o_ in VIV: o_.matrix_local=TI@o_.matrix_local
    Q_.update(n1=n1,G=G_,P=P_,rabo=q,cab=cab)
''')
t("ph=(f+[0,.12,.5,.62][i])%1 if mo=='corre'","ph=(f+([0,.12,.5,.62] if falta is None else [0,0,.40,.64])[i])%1 if mo=='corre'")
t("amp=.23 if H>.25 else .14","amp=amp_ if H>.25 or amp_!=.23 else .14")
t("        pe=V3(o.x+s*aberto,","        y_=o.y; o=TI@o\n        pe=V3(o.x+s*aberto,")
t("pe=V3(o.x+s*(aberto+.012),o.y+","pe=V3(o.x+s*(aberto+.012),y_+")
t("pe=V3(s*(W+.2),o.y+","pe=V3(s*(W+.2),y_+")
t("        if tr: k,h=lp(o,pe,.4)","""        if i==falta: coto(o,W,tp,f,mo); continue
        if falta is not None and not tr and not mt: pe.x=-.018   # a pata que sobrou pisa no meio, debaixo do peito
        if tr: k,h=lp(o,pe,.4)""")
open(D+'fera_novo.py','w').write(q[:i]+'Q_={}\n'+Q+q[j:]+"\nexec(open('hist_q.py').read())\n")
f=open(S+'fera.py').read(); f=f.replace("CAT=dict(\n","CAT=dict(\n loba3=lambda:loba3_(),guaxinim=lambda:guaxinim_(),\n",1); open(D+'fera.py','w').write(f)
# ---- chefes.py / mobs_gelo2.txt: o urso
m=open(S+'mobs_gelo2.txt').read(); U=open('/home/claude/hist_art/urso_hist.txt').read(); a,b=m.split('#---MODELOS'); ca,mo=U.split('#---MODELO')
open(D+'mobs_gelo2.txt','w').write(a+ca+'#---MODELOS'+b+mo)
c=open(S+'chefes.py').read(); c=c.replace("'ursop',","'ursop','dentecego',"); open(D+'chefes.py','w').write(c)
# ---- junta5: lê o CEL do jogo, mas grava só aqui
J=open('/home/claude/mobs5/junta5.py').read()
J=J.replace("B='/home/claude/mobs5/'","B='/home/claude/hist_art/'").replace("s=open(M+'cores.js')","s=open('/home/claude/mundo40/cores.js')").replace("M='/home/claude/mundo40/'","M=B+'saida/'").replace("'ursop',","'ursop','dentecego',")
J=J.replace("FIX=dict(","CEL.update(loba3=[132,11,81],guaxinim=[132,11,81],dentecego=[208,11,131])\nFIX=dict(",1)
J=re.sub(r"G=\{\}\n.*?if __name__","G=dict(loba3='f',guaxinim='f',dentecego='c')\nif __name__",J,flags=re.S); open('/home/claude/hist_art/junta_h.py','w').write(J)
