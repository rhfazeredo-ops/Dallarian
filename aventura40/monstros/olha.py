# contato: python3 olha.py pasta1 pasta2.. -> /tmp/mob.png  (colunas = arquivos existentes)
import sys,json,os,numpy as np; from PIL import Image; from scipy.ndimage import distance_transform_edt as Ed
NIV=(0,.5,1.); IDC=np.array([(NIV[a],NIV[b],NIV[c]) for a in range(3) for b in range(3) for c in range(3)][1:])*255
import re
_s=open('/home/claude/mundo40/cores.js').read(); CO,_=json.JSONDecoder().raw_decode(_s[_s.index('{'):])
FIX=dict(couro=(124,78,50),aco=(176,184,208),ouro=(224,172,66),palha=(232,200,112),olho=(40,34,48),branco=(240,238,232),madeira=(126,84,52),boca=(170,90,80),escuro=(42,36,48),osso=(238,228,202),dente=(248,238,214))
def cj(p):
    J=json.load(open(p+'/cl.json')); J['cor']=FIX|{k:v for k,v in CO.get(os.path.basename(p).replace('_g',''),{}).items()} if J.get('gente') else J['cor']; return J
def pinta(f,J,c={}):
    a=np.array(Image.open(f+'.png').convert('RGBA')).astype(float); m=np.array(Image.open(f+'_m.png').convert('RGBA')).astype(float); I=IDC[:len(J['cl'])]; k=((m[...,None,:3]-I)**2).sum(-1).argmin(-1); ok=m[...,3]>100; i=Ed(~ok,return_distances=False,return_indices=True); k=k[tuple(i)]; P=np.array([(J['cor']|c).get(n,(200,0,200)) for n in J['cl']],float); a[...,:3]=np.clip(P[k]*a[...,:3]/195,0,255); return Image.fromarray(a.astype(np.uint8))
if __name__=='__main__':
    L=[]; w=300
    for p in sys.argv[1:]:
        J=cj(p); fs=sorted({int(f.split('_')[0]) for f in os.listdir(p) if f.endswith('_m.png')}); lin=Image.new('RGB',(w*len(fs),w),(120,150,105))
        ims=[pinta(f'{p}/{f}',J) for f in fs]; bb=[i.getbbox() for i in ims]; x0=min(b[0] for b in bb);x1=max(b[2] for b in bb);y0=min(b[1] for b in bb);y1=max(b[3] for b in bb); s=max(x1-x0,y1-y0)
        for j,i in enumerate(ims): i=i.crop((x0,y0,x0+s,y0+s)).resize((w,w),Image.LANCZOS); lin.paste(i,(j*w,0),i)
        L.append(lin)
    W=Image.new('RGB',(max(l.width for l in L),w*len(L))); [W.paste(l,(0,i*w)) for i,l in enumerate(L)]; W.save('/tmp/mob.png')
