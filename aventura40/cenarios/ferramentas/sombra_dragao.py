"""Sombra do dragão em alta resolução (6 quadros de 900 px, 3x2): desenhada em curvas, borda macia. -> mundo40/dragao_sombra.png"""
import cairocffi as C, math, numpy as np
from PIL import Image, ImageFilter
N=900; W=Image.new('RGBA',(N*3,N*2))
def tubo(c,P,R):   # fita que afina ao longo de uma curva
    n=60; Q=[]
    for i in range(n+1):
        t=i/n*(len(P)-1); k=min(int(t),len(P)-2); f=t-k; p=[P[max(0,k-1)],P[k],P[k+1],P[min(len(P)-1,k+2)]]
        z=[.5*(2*p[1][a]+(p[2][a]-p[0][a])*f+(2*p[0][a]-5*p[1][a]+4*p[2][a]-p[3][a])*f*f+(-p[0][a]+3*p[1][a]-3*p[2][a]+p[3][a])*f**3) for a in(0,1)]
        Q.append((z[0],z[1],R[k]+(R[k+1]-R[k])*(f*f*(3-2*f))))
    for (x,y,r) in Q: c.arc(x,y,max(r,.0008),0,7); c.fill()
    for a,b in zip(Q,Q[1:]):
        c.set_line_width(a[2]+b[2]); c.move_to(a[0],a[1]); c.line_to(b[0],b[1]); c.stroke()
def dragao(u,fase):
    s=C.ImageSurface(C.FORMAT_ARGB32,N,N); c=C.Context(s); c.translate(N/2,N*.45); c.scale(N,N); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    k=1-.5*u; m=lambda a:c.set_source_rgba(0,0,0,a)
    for q in(-1,1):
        p=lambda x,y:(q*x,y); S=p(.035,-.075); E=p(.035+.13*k,-.035+.02*u); w=p(.035+.215*k,-.145+.05*u)
        T=[p(.035+.45*k,-.02+.13*u),p(.035+.385*k,.125+.09*u),p(.035+.265*k,.19+.07*u),p(.035+.14*k,.195+.03*u)]; B=p(.03,.135)
        m(.8); c.move_to(*S); c.curve_to(q*(.035+.05*k),-.05,E[0]-q*.03,E[1]-.005,*E); c.curve_to(E[0]+q*.03,E[1]-.05,w[0]-q*.02,w[1]+.015,*w)
        c.curve_to(w[0]+q*.09*k,w[1]-.012,T[0][0]-q*.05*k,T[0][1]-.07,*T[0])
        pts=T+[B]
        for a,b in zip(pts,pts[1:]):   # barra recortada entre os dedos
            mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; g=.42; cx,cy=mx+(w[0]*.6+E[0]*.4-mx)*g,my+(w[1]*.6+E[1]*.4-my)*g; c.curve_to(a[0]+(cx-a[0])*.75,a[1]+(cy-a[1])*.75,b[0]+(cx-b[0])*.75,b[1]+(cy-b[1])*.75,*b)
        c.close_path(); c.fill(); m(1)
        tubo(c,[S,E,w],[.03,.017,.013]); 
        for t in T: h=((w[0]+t[0])/2+q*.012*k,(w[1]+t[1])/2-.008); tubo(c,[w,h,t],[.0085,.0055,.0012])
        tubo(c,[w,(w[0]+q*.004,w[1]-.028),(w[0]+q*.02,w[1]-.05)],[.009,.006,.001])   # garra do punho
        tubo(c,[p(.028,.12),p(.075,.15),p(.07,.2)],[.028,.018,.01]); [tubo(c,[p(.07,.195),p(.07+d,.225),p(.07+d*1.7,.238)],[.007,.005,.001]) for d in(-.018,0,.018)]   # perna
    sw=math.sin(fase)*.016
    tubo(c,[(0,-.3),(sw*.6,-.24),(-sw*.4,-.17),(0,-.09),(0,.02),(0,.13),(sw,.22),(-.03-sw,.3),(.02+sw,.38),(-.012,.455)],[.021,.02,.024,.046,.056,.042,.024,.016,.011,.005])
    c.move_to(-.012,.5); c.curve_to(-.03,.47,-.045,.465,-.05,.445); c.curve_to(-.03,.455,-.02,.45,-.012,.435); c.curve_to(-.004,.45,.006,.455,.026,.445); c.curve_to(.021,.465,.006,.47,-.012,.5); c.fill()
    tubo(c,[(0,-.29),(0,-.335),(0,-.385)],[.03,.027,.011])   # cabeça
    for q in(-1,1):
        tubo(c,[(q*.016,-.305),(q*.04,-.285),(q*.047,-.25),(q*.036,-.215)],[.011,.009,.006,.001]); tubo(c,[(q*.022,-.32),(q*.045,-.315),(q*.06,-.295)],[.008,.005,.001]); tubo(c,[(q*.01,-.375),(q*.014,-.392)],[.006,.002])
    for i in range(9): y=-.23+i*.045; r=.012 if i<3 else .016; c.move_to(-r,y+.012); c.line_to(0,y-.02); c.line_to(r,y+.012); c.fill()
    a=np.frombuffer(s.get_data(),np.uint8).reshape(N,N,4)[...,3]; return Image.fromarray(a.copy()).filter(ImageFilter.GaussianBlur(1.6))
for i in range(6):
    a=dragao((1-math.cos(i/5*math.pi))/2,i/5*math.pi); f=Image.new('RGBA',(N,N)); f.putalpha(a); W.paste(f,(i%3*N,i//3*N))
W.save('/home/claude/mundo40/dragao_sombra.png'); b=Image.new('RGBA',W.size,(96,140,76,255)); b.alpha_composite(W); b.convert('RGB').resize((1620,1080)).save('/tmp/v.png')
