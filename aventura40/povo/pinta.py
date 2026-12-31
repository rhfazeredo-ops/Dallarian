import json,math,numpy as np; from PIL import Image
s=open('/home/claude/mundo40/cores.js').read(); CO,_=json.JSONDecoder().raw_decode(s[s.index('{'):])
CO.setdefault('ambulante',dict(pele=(228,172,130),cab=(96,68,48),roupa=(52,128,116),sob=(240,226,196),calca=(104,78,58),bota=(84,58,44),capa=(190,52,48)))
CL=['pele','cab','roupa','sob','calca','bota','couro','avental','capa','aco','ouro','palha','olho','branco','madeira','boca','roupa2','cab2','escuro','osso']
FIX=dict(couro=(124,78,50),aco=(176,184,208),ouro=(224,172,66),palha=(232,200,112),olho=(40,34,48),branco=(240,238,232),madeira=(126,84,52),boca=(170,90,80),escuro=(50,44,56),osso=(238,228,202),avental=(240,232,214),capa=(178,44,48),bota=(90,62,48),calca=(90,80,90),sob=(230,220,200))
REF=.765*255
NIV=(0,.5,1.); IDC=np.array([(NIV[a],NIV[b],NIV[c]) for a in range(3) for b in range(3) for c in range(3)][1:])[:20]*255
def classe(m): a=np.array(Image.open(m).convert('RGBA')).astype(float); d=((a[...,None,:3]-IDC)**2).sum(-1); return d.argmin(-1),a[...,3]>100
def cores(t,c={}): r=dict(FIX); r.update({k:v for k,v in CO.get(t,{}).items() if k!='olho'}); r['capa']=c.get('capa') or (CO[t]['capa'] if t in('nobre','guardaelfo','ambulante') else tuple(int(v*.82) for v in (c.get('roupa') or CO[t]['roupa']))); r.update(c); return np.array([r.get(k,(200,200,200)) for k in CL],float)
def enche(k,ok):   # classe para o pixel de borda sem amostra: a do vizinho
    from scipy.ndimage import distance_transform_edt as E
    i=E(~ok,return_distances=False,return_indices=True); return k[tuple(i)]
def pinta(f,t,c={}):
    a=np.array(Image.open(f+'.png').convert('RGBA')).astype(float); k,ok=classe(f+'_m.png'); k=enche(k,ok); P=cores(t,c); o=a.copy(); o[...,:3]=np.clip(P[k]*a[...,:3]/REF,0,255); return Image.fromarray(o.astype(np.uint8))
