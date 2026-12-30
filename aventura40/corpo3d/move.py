# movimentos prontos (UAL, CC0) no nosso corpo: numpy puro, sem armadura
import sys; sys.path.insert(0,'/home/claude/gente'); from cena3d import *; from corpo import rot,RIG
import numpy as np, pickle, os
A_='/home/claude/dallarian/biblioteca/animacoes-humanoides/'
FILHO=dict(hand='middle_01',spine_03='neck_01')
def grava():   # le uma vez as animacoes e guarda cabeca/rotacao de cada osso
    R={}
    for f in('UAL1','UAL2'):
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=A_+f+'.glb'); a=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; sc=bpy.context.scene; a.animation_data_create()
        rest={b.name:(np.array(b.matrix_local.to_3x3()),np.array(b.head_local)) for b in a.data.bones}; R['rest']=R.get('rest') or rest
        for t in a.animation_data.nla_tracks: t.mute=True
        for ac in bpy.data.actions:
            a.animation_data.action=ac
            try: a.animation_data.action_slot=ac.slots[0]
            except Exception: pass
            i0,i1=[int(v) for v in ac.frame_range]; L=[]
            for k in range(i0,i1+1): sc.frame_set(k); L.append({b.name:(np.array(b.matrix.to_3x3()),np.array(b.head)) for b in a.pose.bones})
            R[ac.name]=L
    pickle.dump(R,open('mov.pkl','wb')); return R
class Mov:
    def __init__(s,npz):
        d=np.load(npz); s.B=[str(b) for b in d['B']]; s.J={b:(j[:3],j[3:]) for b,j in zip(s.B,d['J'])}; s.R=pickle.load(open('mov.pkl','rb')) if os.path.exists('mov.pkl') else grava(); r=s.R['rest']; s.par={b:RIG[b]['parent'] for b in s.B}
        s.refaz()
    def refaz(s):
        r=s.R['rest']
        nm=lambda b:'Head' if b=='head' else 'root' if b=='Root' else b; s.nm=nm; s.al={}
        for b in s.B:
            if b=='Root': continue
            base,_,l=b.rpartition('_') if b[-2:] in('_l','_r') else (b,'',''); f=FILHO.get(base); suf='_'+l if l else ''
            if f: d1=s.J[f+suf][0]-s.J[b][0]; d2=r[nm(f+suf)][1]-r[nm(b)][1]
            elif base in('foot','ball','pelvis','spine_01','spine_02','neck_01','head','clavicle'): s.al[b]=np.eye(3); continue
            else: d1=s.J[b][1]-s.J[b][0]; d2=r[nm(b)][0]@np.array([0,1,0])
            s.al[b]=rot(d1,d2)
    def pose(s,P,W,acao,f):   # P vertices, W pesos; devolve vertices e transformacoes por osso
        L=s.R[acao]; f=f%len(L) if f>=len(L) else f; q=L[int(f)]; r=s.R['rest']; k=s.J['pelvis'][0][2]/r['pelvis'][1][2]; T={}
        def faz(b):
            if b in T: return T[b]
            n=s.nm(b); M=q[n][0]@r[n][0].T@s.al.get(b,np.eye(3)); h=s.J[b][0]; p=s.par[b]
            if b=='Root': T[b]=(np.eye(3),np.zeros(3)); return T[b]
            if b=='pelvis' or not p or p=='Root': c=h+(q['pelvis'][1]-r['pelvis'][1])*k*np.array([1,1,1])
            else: A,t=faz(p); c=A@h+t
            T[b]=(M,c-M@h); return T[b]
        [faz(b) for b in s.B]; N=np.zeros_like(P)
        for i,b in enumerate(s.B): 
            w=W[:,i:i+1]; 
            if w.max()>0: A,t=T[b]; N+=w*(P@A.T+t)
        return N,T
def dados(o,B):
    me=o.data; k=len(me.vertices); P=np.empty(k*3); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); gi={g.index:g.name for g in o.vertex_groups}; W=np.zeros((k,len(B)))
    im={k_:B.index(n_) for k_,n_ in gi.items()}
    for v in me.vertices:
        for g in v.groups: W[v.index,im[g.group]]=g.weight
    return P,W/np.maximum(W.sum(1,keepdims=True),1e-6)
if __name__=='__main__':
    from pinta import corpo_bl,material
    if not os.path.exists('mov.pkl'): grava()
    n=sys.argv[1]; sc=zera(); o,DY=corpo_bl(n,1); material(o,n,DY); m=Mov(n+'.npz'); P,W=dados(o,m.B); px=360; camera(sc,2.7,(0,0,.85),1,ss=1,elev=45); sc.render.resolution_x=sc.render.resolution_y=px; sc.cycles.samples=16; sc.objects['sol'].data.angle=.3; sc.objects['sol'].data.energy=2.6
    A=[('Idle_Loop',(0,)),('Jog_Fwd_Loop',(0,.17,.33,.5,.67,.83)),('Sword_Attack',(.1,.25,.35,.45,.6)),('Spell_Simple_Shoot',(.3,.6))]; print({a:len(m.R[a]) for a,_ in A}); Q=[]
    for a,fs in A:
        for f in fs: N,_=m.pose(P,W,a,f*len(m.R[a])); o.data.vertices.foreach_set('co',N.ravel()); o.data.update(); o.rotation_euler=(0,0,math.radians(-35 if len(Q)%2==0 or 1 else 0)); Q.append(foto(sc,'/tmp/p.png'))
    I=Image.new('RGB',(px*5,px*3),(98,125,88)); [I.paste(q,((i%5)*px,i//5*px),q) for i,q in enumerate(Q)]; I.save('/tmp/v.png')
