# corpo base: malha CC0 do MakeHuman (dados do mpfb2) deformada ate casar com o desenho do dono (frente, lado, costas)
import numpy as np, json, gzip, os
from PIL import Image
D='/home/claude/fora/mpfb2/src/mpfb/data/'
Z=lambda a: np.stack([a[:,0],-a[:,2],a[:,1]],1)   # y pra cima -> z pra cima; frente = -y
def malha():
    V=[];F=[];VT=[];FT=[];G=[];g=''
    for l in open(D+'3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='g': g=p[1]
        elif p[0]=='f': F.append([int(x.split('/')[0])-1 for x in p[1:]]); G.append(g)
    return np.array(V),F,G
def alvo(V,nome,k):
    for l in gzip.open(D+'targets/'+nome+'.target.gz','rt'):
        p=l.split()
        if len(p)==4 and p[0][0]!='#': V[int(p[0])]+=k*np.array([float(x) for x in p[1:]])
RIG=json.load(open(D+'rigs/standard/rig.game_engine.json')); GR=json.load(open(D+'mesh_metadata/basemesh_vertex_groups.json'))
def pesos(n):
    w=json.load(open(D+'rigs/standard/weights.game_engine.json'))['weights']; B=list(RIG); W=np.zeros((n,len(B)))
    for i,b in enumerate(B):
        for v,k in w.get(b,[]): W[int(v),i]=k
    s=W.sum(1,keepdims=True); W[s[:,0]==0,B.index('head')]=1; return B,W/np.maximum(W.sum(1,keepdims=True),1e-9)
def ponto(V,d):
    if d['strategy']=='CUBE': a,b=GR[d['cube_name']][0]; return V[a:b+1].mean(0)
    if d['strategy']=='VERTEX': return V[d['vertex_index']]
    if d['strategy']=='MEAN': return V[d['vertex_indices']].mean(0)
    raise Exception(d['strategy'])
def rot(a,b):   # gira a em b
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def eixo(d,al,ra): d=d/np.linalg.norm(d); P=np.outer(d,d); return P*al+(np.eye(3)-P)*ra   # estica no comprimento e na grossura
def base(alvos,H=1.8):
    V,F,G=malha(); [alvo(V,n,k) for n,k in alvos]; V=Z(V); Bv=V[:13380]; V=(V-[0,0,Bv[:,2].min()])*(H/np.ptp(Bv[:,2]))
    B,W=pesos(len(V)); Ho={b:(ponto(V,RIG[b]['head']),ponto(V,RIG[b]['tail'])) for b in B}; return V,F,G,B,W,Ho
if __name__=='__main__':
    V,F,G,B,W,Ho=base([('macrodetails/caucasian-male-young',1),('macrodetails/universal-male-young-maxmuscle-averageweight',1)])
    print(V[:13380].min(0),V[:13380].max(0)); from collections import Counter; print(Counter(G).most_common(5))
    for b in('pelvis','spine_01','spine_02','spine_03','neck_01','head','clavicle_l','upperarm_l','lowerarm_l','hand_l','middle_01_l','middle_03_l','thigh_l','calf_l','foot_l','ball_l'): print(b,Ho[b][0].round(3),Ho[b][1].round(3))
