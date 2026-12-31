"""Natureza de cada região para o mapa do jogo: chave 'tipo:paleta:variante' -> n3/nat/*.png + sombra. python3 nat5.py (lê n3/nat/lista.json)."""
import sys,os,json,math,numpy as np
import pecas; from pecas import *; from copas import *
import copas
hx=lambda c:'#%02x%02x%02x'%tuple(int(max(0,min(255,v))) for v in c)
def pal6(t):   # três tons do jogo antigo -> rampa de seis (escuro frio embaixo, claro quente em cima)
    a,b,c=[np.array(x,float) for x in t]; sat=lambda v,k:np.clip(v.mean()+(v-v.mean())*k,0,255)
    return [mix(a*.55,(26,40,86),.38),mix(a*.85,(34,58,110),.20),sat(mix(a,b,.45),1.12),sat(b*1.10,1.14),sat(mix(b,c,.80)*1.12,1.10),mix(np.minimum(255,c*1.16),(255,244,186),.22)]
FIXA=dict(f1=CARV2,f2=CARV,o1=OURO,o2=OUT)
def morta5(s,alt,cas):   # árvore seca: tronco torto que se abre em galhos cada vez mais finos
    R=np.random.RandomState(s); m=M2(); sg=1 if R.rand()<.5 else -1; p=[V(0,0,-.1),V(-sg*.18,0,alt*.16),V(sg*.16,.05,alt*.34),V(sg*.05,0,alt*.52)]; tr=alt*.066; galho(m,p,[tr*1.15,tr*.86,tr*.68,tr*.52],cas,R,12,raiz=1.0)
    def ramo(o,d,L,r,n):
        d=un(d); q=o+d*L*.5+V(0,0,-.05*L)+(R.rand(3)-.5)*L*.22; f=o+d*L+V(0,0,.10*L); galho(m,[o,q,f],[r,r*.72,r*(.42 if n else .10)],cas,R,7 if r>.08 else 5,man=.5)
        if n:
            for k in range(2+(R.rand()<.4)): a=(k-.5*(1+(R.rand()<.0)))*1.15+(R.rand()-.5)*.6; e=un(np.cross(d,V(.2,1,.1))); g=np.cross(d,e); w=R.rand()*6.28; e2=e*math.cos(w)+g*math.sin(w); ramo(f if k==0 else o+(f-o)*(.55+.4*R.rand()),d*.75+e2*.75*(1 if k%2 else -1)+V(0,0,.22),L*(.52+.16*R.rand()),r*.50,n-1)
    nb=4+(s%2)
    for k in range(nb): a=k*6.283/nb+R.rand()*.6; u=.62+.38*k/nb; o=p[2]*(1-(u-.3)/.7)+p[3]*((u-.3)/.7) if u<1 else p[3]; ramo(o,V(math.cos(a),math.sin(a)*.8,.55+.4*R.rand()),alt*(.25+.09*R.rand()),tr*.44,2)
    ramo(p[3],V(sg*.12,0,1),alt*.26,tr*.46,2); return m
def pinho_neve(s,alt,cores,andares,neve=True):
    m=pinho(s,alt,cores,andares); R=np.random.RandomState(s+50)
    if neve:   # pinta de neve as agulhas de cima de cada andar
        N1,N2=np.array((236,244,255.)),np.array((184,206,240.))
        for i,(f,k) in enumerate(zip(m.f,m.nn)):
            if k is None: continue
            q=np.mean(k,0) if isinstance(k,list) else k
            if q[2]>.70+.24*R.rand() and m.c[i][1]>m.c[i][0]*1.02: t=max(0,float(q@LUZ)); m.c[i]=tuple(mix(N2,N1,min(1,t*1.15))*(.94+.08*R.rand()))
    return m
def rocha5(s,t,musgo=None):
    cor=np.minimum(255,np.array(t[1],float)*1.18+6) if musgo is not None else mix(np.array(t[1],float)*.98,(150,140,140),.10); r=[(1.0,.80,.82),(1.45,1.05,1.20),(1.95,1.35,1.70)][s%3]; return rocha(s*7+3,r,[30,36,42][s%3],cor,musgo,extra=2+s%3)
def faz(k,T,neve):
    tipo,p,v=k.split(':'); v=int(v); t=T.get(p); C=FIXA.get(p) or (pal6(t) if t else None)
    if tipo=='arv': cas=CAS if p in('f1','f2','o1','o2') else pal6([np.array(x)*.55+np.array((92,62,56))*.45 for x in t]); cas=cas if len(cas)==5 else [mix(x,(110,82,78),.45) for x in cas[:5]]; return [lambda:arvore(11,7.4,F1,C,cas),lambda:arvore(5,7.0,F2,C,cas),lambda:arvore(23,8.0,F3,C,cas,tr=.50),lambda:arvore(8,6.2,F3,C,cas,fruta='#d8322e' if p=='f2' else None),lambda:arvore(31,6.8,F1,C,cas)][v]()
    if tipo=='betula': return betu(2 if v==0 else 6,7.6 if v==0 else 6.9)
    if tipo=='pin': return pinho_neve([2,5,9][v],[8.6,9.8,6.6][v],C,[7,8,6][v],neve)
    if tipo=='tronco': return morta5(3+v,[5.4,6.0,4.8][v],[np.array(t[0])*.62,np.array(t[0])*.95,np.array(t[1])*1.08,np.array(t[2])*1.10,mix(t[2],(240,226,206),.45)])
    if tipo=='moita': return arb(1+v,C,1.0,fl=[None,'#ffffff','#f08ac0','#b48cff'][v])
    if tipo=='rocha': return rocha5(v,t,np.array((236,243,255.)) if neve else MUS if p=='ped' else None)
    if tipo in('capim','flor'):   # capim na cor do chão do mapa
        co=np.array(T['@'+p][0]); es,cl=hx(np.clip(co*.80,0,255)),hx(np.clip(co*1.34+14,0,255))
        if tipo=='capim': return pecas.capim(v+1,[.42,.34,.50,.38][v],[13,10,16,11][v],c=(es,cl))
        fr=co[2]>co[0]*1.12; oc=co[0]>co[1]*.98; return pecas.capim(v+5,.34,8,c=(es,cl),fl=(['#ffffff','#8fd8ff','#b48cff','#f3a6e8'] if fr else ['#ffffff','#ffd84a','#ff9d5c','#e8606a'] if oc else ['#ffffff','#ffd84a','#7f9cff','#ee6d8f'])[v])
    if tipo=='cogu': return pecas.cogumelos(1) if v==0 else pecas.cogumelos(4,'#c99349')
    if tipo=='pedrinha':
        cr=np.array(T['@'+p][1])*.5+np.array((128,128,140))*.5; r=[(.26,.22,.17),(.40,.32,.26),(.20,.17,.13)][v]; return rocha(v+6,r,16,cr*1.06,None)
    raise KeyError(k)

def sombra(P,F,px):   # sombra do sol no chão (faces projetadas) + encosto no pé. px por metro. Devolve máscara 0..255 e origem
    import cv2; L=np.array((-.428,-.643,.635)); Q=P-P[:,2:3]*L/L[2]; Q[:,2]=0; X=Q[:,0]*px; Y=-Q[:,1]*.6428*px; x0,y0=math.floor(X.min())-6,math.floor(Y.min())-6; w,h=int(X.max()-x0)+8,int(Y.max()-y0)+8; M=np.zeros((h,w),np.uint8); I=np.stack([(X-x0)*16,(Y-y0)*16],1).round().astype(np.int32)
    for f in F: cv2.fillConvexPoly(M,I[list(f)],255,lineType=8,shift=4)
    B=np.zeros_like(M); pe=[f for f in F if max(P[i][2] for i in f)<.30]
    for f in pe: cv2.fillConvexPoly(B,I[list(f)],255,lineType=8,shift=4)
    B=cv2.GaussianBlur(cv2.dilate(B,np.ones((3,3),np.uint8)),(0,0),2.2); M=cv2.GaussianBlur(M,(0,0),.9); return np.maximum(M,(B*.8).astype(np.uint8)),x0,y0
if __name__=='__main__':
    D='/home/claude/mundo40/n3/nat/'; J=json.load(open(D+'lista.json')); T=J['tons']; import foto; from foto import cena,poe,material,cam,C3; import bpy
    foto.KR=2.5; ESC=54/1.7; k=ESC*2.5; sc=cena(); mt=material(); sc.cycles.samples=int(os.environ.get('AM','24')); c,s=math.cos(math.radians(40)),math.sin(math.radians(40)); parte=int(os.environ.get('PARTE','0')); O=json.load(open(D+f'medida{parte}.json')) if os.path.exists(D+f'medida{parte}.json') else {}
    for K in J['chaves'][parte::2]:
        kk,_,nv=K.partition('*'); a=D+K.replace(':','_').replace('*','_n')+'.png'
        if K in O and os.path.exists(a): continue
        m=faz(kk,T,bool(nv)); o,P=poe(m,mt); r=sc.render; r.use_border=False; X=P[:,0]; Y=P[:,2]*c+P[:,1]*s; x0,x1,y0,y1=X.min()-.06,X.max()+.06,max(Y.min(),-9)-.06,Y.max()+.06; w,h=int(math.ceil((x1-x0)*k)),int(math.ceil((y1-y0)*k)); q=max(w,h); cx,cy=(x0+x1)/2,(y0+y1)/2; cam(sc,q/k,(cx,0,0),q,40); cm=sc.camera; up=np.array([0,s,c]); cm.location=tuple(np.array([cx,0,0])+up*cy+np.array([0,-c,s])*60); r.resolution_x=w; r.resolution_y=h; cm.data.ortho_scale=q/k; C3.foto(sc,a)
        M,sx,sy=sombra(P,m.f,ESC); from PIL import Image; Image.fromarray(M).save(a[:-4]+'_s.png'); O[K]=[w,h,round(float((0-x0)*k),1),round(float(y1*k),1),sx,sy]; print(K,O[K],flush=True); bpy.data.objects.remove(o); json.dump(O,open(D+f'medida{parte}.json','w'))
