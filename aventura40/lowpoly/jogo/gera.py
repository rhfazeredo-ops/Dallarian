# HERO=dal|lya PARTE=0/2 python3 gera.py -> /home/claude/jogo_lp/q/<hero>/<clipe>_<i>_<d>.png + pontas json.  ESC = px do jogo por metro; K = 2.5 (resolucao do celular)
import json,time; from poses import *
ESC=41.; KR=2.5; CEL=200; AX,AY=100,132
CLP=dict(parado=8,correr=12,g1=14,g2=14,h2=8,h3=9,h4=8,h5=6,h6=10,vg1=3,vg2=3,vh2=3,vh4=3,vh6=3,sela=1)
def tempo(n,i): N=CLP[n]; return (i+1)/4 if n[0]=='v' else i/N if n in('parado','correr','h5') else 0 if N==1 else i/(N-1)
if __name__=='__main__':
    a,b=map(int,os.environ.get('PARTE','0/1').split('/')); so=os.environ.get('SO','').split(',') if os.environ.get('SO') else list(CLP); O_=f'/home/claude/jogo_lp/q/{HERO}/'; os.makedirs(O_,exist_ok=True)
    sc=cena(); R,O=BL(); sc.render.film_transparent=True; sc.cycles.samples=int(os.environ.get('AM','20')); c40,s40=math.cos(math.radians(40)),math.sin(math.radians(40))
    # alvo no centro da celula; ancora em (AX,AY): o ponto (0,0,0) tem de cair la
    zt=((AY-CEL/2)/ESC)/c40; px=int(CEL*KR); cam(sc,CEL/ESC,(0,0,zt),px,40)
    ARM=('MART',(0,0,.80),(0,0,.40)) if HERO=='dal' else ('ESPADA',(0,0,1.0),(0,0,.25)); 
    if HERO=='lya': zz=[p[2] for p in P['espada'].P]; ARM=('ESPADA',(0,0,max(zz)),(0,0,max(zz)*.30))
    n=0; t0=time.time(); PT={}
    import bpy; from bpy_extras.object_utils import world_to_camera_view as wc
    ML=[]
    for o in bpy.data.objects:
        if o.type=='MESH': v=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); ML.append((o,v.reshape(-1,3)))
    r=sc.render; r.use_border=True; r.use_crop_to_border=False
    def borda():
        bpy.context.view_layer.update(); M=np.array(sc.camera.matrix_world.inverted()); Q=[]
        for o,v in ML: v=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); w=np.array(o.matrix_world); p=v@w[:3,:3].T+w[:3,3]; Q.append((p@M[:3,:3].T+M[:3,3])[:,:2])
        Q=np.vstack(Q)/(CEL/ESC)+.5; a,b=Q.min(0)-.012,Q.max(0)+.012; assert a.min()>-.01 and b.max()<1.01,(nm,i,d,a,b); r.border_min_x,r.border_min_y=np.clip(a,0,1); r.border_max_x,r.border_max_y=np.clip(b,0,1)
    for nm in so:
        for i in range(CLP[nm]):
            n+=1; T=clip(nm,tempo(nm,i))
            if n%b!=a: continue
            aplica(P,O,T); A,t=T[ARM[0]]
            for d in range(8):
                g=math.radians(45*d); Rz=np.array([[math.cos(g),-math.sin(g),0],[math.sin(g),math.cos(g),0],[0,0,1]]); f=f'{O_}{nm}_{i}_{d}.png'
                PT[f'{nm}_{i}_{d}']=[round(float(v),1) for q in ARM[1:] for w in[Rz@(A@np.array(q)+t)] for v in(w[0]*ESC,-(w[2]*c40+w[1]*s40)*ESC,-w[1]*ESC)]
                if os.path.exists(f) and not os.environ.get('SO'): continue
                R.rotation_euler=(0,0,g); borda(); C3.foto(sc,f)
        print(nm,round(time.time()-t0),flush=True)
    json.dump(PT,open(f'{O_}pt_{a}_{"-".join(so) if os.environ.get("SO") else "t"}.json','w'))
