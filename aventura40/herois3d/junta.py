"""junta.py : escreve no cabecalho de cada .p3 a junta (descanso) e o pai de cada osso; o her3.js interpola com o osso preso ao pai."""
import os,json,struct,importlib,sys
from corpo import juntas
from acao import moles
M='/home/claude/her6/modelos/'
PAI=dict(spine_01='pelvis',spine_02='spine_01',spine_03='spine_02',neck_01='spine_03',head='neck_01',arma='hand_r',arma_l='hand_l')
for l in 'lr': PAI|={'clavicle_'+l:'spine_03','upperarm_'+l:'clavicle_'+l,'lowerarm_'+l:'upperarm_'+l,'hand_'+l:'lowerarm_'+l,'thigh_'+l:'pelvis','calf_'+l:'thigh_'+l,'foot_'+l:'calf_'+l,'ball_'+l:'foot_'+l,'asa_'+l:'clavicle_'+l}
for f in ([os.path.basename(sys.argv[1]) + ('' if sys.argv[1].endswith('.p3') else '.p3')] if len(sys.argv)>1 else sorted(os.listdir(M))):
    if not f.endswith('.p3') or f.startswith('f_'): continue   # feras ja saem do fera.py com junta e pai
    h=f[:-3]; b=open(M+f,'rb').read(); n=struct.unpack('<I',b[4:8])[0]; j=json.loads(b[8:8+n]); J=juntas(importlib.import_module(h).RACA); D=moles(J); pai={**PAI,**{k:v['pai'] for k,v in D.items()}}
    if h=='elarion': pai['tra_r']='arma_l'   # o meio da corda anda com o arco
    ord_=[]
    def poe(o):
        if o in ord_: return
        if o!='pelvis': poe(pai[o])
        ord_.append(o)
    for o in j['o']: poe(o)
    j['j']={o:[round(float(x),4) for x in (D[o]['p'] if o in D else J[o] if o in J else (0,0,0))] for o in j['o']}
    j['pa']=[[j['o'].index(o),-1 if o=='pelvis' else j['o'].index(pai[o])] for o in ord_]
    s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4); open(M+f,'wb').write(b[:4]+struct.pack('<I',len(s))+s+b[8+n:])
