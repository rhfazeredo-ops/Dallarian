"""Mapa novo (n3): roda a receita do mapa sem fotografar, guarda o chão (classe, cor, altura) e a lista de peças com medida e material. Uso: EXTRAI=1 + o mesmo comando da receita."""
import cen,json,os,sys,pickle,numpy as np,bpy
from collections import Counter
from cen import *
from PIL import Image
def malha(o):
    me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(o.matrix_world); return v@M[:3,:3].T+M[:3,3]
def sai(nm,extra):
    if os.environ['EXTRAI']=='4': return folha_hd(nm)
    IW,IH,CY=cen.IW,cen.IH,cen.CY; L=[]; oc={o.name:y for o,y in cen.OC}; G=[]
    for i,o in enumerate(sc.objects):
        if o.type!='MESH' or o.name=='chao' or not len(o.data.vertices): continue
        v=malha(o); X=v[:,0]*PP+IW/2; Y=IH/2-((v[:,1]-CY)*SE+v[:,2]*CO)*PP; mi=np.empty(len(o.data.polygons),np.int32); o.data.polygons.foreach_get('material_index',mi); c=Counter(mi.tolist()); ms=[(m.name,c.get(k,0)) for k,m in enumerate(o.data.materials)]
        L.append(dict(o=o.name,n=o.name.split('.')[0],y=oc.get(o.name),r=[float(X.min()),float(Y.min()),float(X.max()),float(Y.max())],b=[float(t) for t in (*v.min(0),*v.max(0))],m=ms,nv=len(v)))
    pickle.dump(dict(nm=nm,IW=IW,IH=IH,CY=CY,chao=cen.CHAO,pecas=L,csm={k:v for k,v in cen.CSM.items()},luz=list(cen.BR)),open(f'n3/bruto/{nm}.pkl','wb'))
    if os.environ['EXTRAI']=='2': import prova_n3; prova_n3.vai(nm,L)
    if os.environ['EXTRAI']=='3': sys.path.append('n3'); import pecas_n3; pecas_n3.sai(nm,L)
    print('OK',nm,len(L),flush=True)
def folha_hd(nm):   # folhas avulsas (templos, estátuas...): fotografa liso e devolve json+frente no tamanho antigo; o grande fica em n3/soltas/<nm>/
    import folhao; sys.path.append('n3'); from pecas_n3 import sombra; IW,IH,CY=cen.IW,cen.IH,cen.CY; Q=[]; inf=[]; D=f'n3/soltas/{nm}/'; os.makedirs(D,exist_ok=True); ORI=IH/2+CY*SE*PP; ce=[]
    for o,y in cen.OC:
        v=malha(o); X=v[:,0]*PP+IW/2; Y=ORI-(v[:,1]*SE+v[:,2]*CO)*PP; x0,x1,y0,y1=[int(k) for k in(max(0,np.floor(X.min())-1),min(IW,np.ceil(X.max())+2),max(0,np.floor(Y.min())-1),min(IH,np.ceil(Y.max())+2))]
        Q.append((o.name,o,(float(v[:,0].min()),float((v[:,1]*SE+v[:,2]*CO).min()),float(v[:,0].max()),float((v[:,1]*SE+v[:,2]*CO).max())))); inf.append([x0,y0,x1-x0,y1-y0,round(IH/2-(y-CY)*PP*SE),o.name.split('.')[0]]); ce.append((v,o))
    R={}; k_=1 if nm=='templos' else 30; [R.update(folhao.faz(Q[a:a+k_],f'/tmp/fh_{nm}.png',2000,1500)) for a in range(0,len(Q),k_)]; W=Image.new('RGBA',(2000,30000)); x=yy=lh=0
    for i,(q,p) in enumerate(zip(Q,inf)):
        a,ox,oy=R[q[0]]; w,h=p[2],p[3]; G=Image.new('RGBA',(round(w*2.5),round(h*2.5))); im=Image.fromarray(a); G.paste(im,(round((ox/2.5+IW/2-p[0])*2.5),round((oy/2.5+ORI-p[1])*2.5))); G.save(D+p[5]+'.png'); v,o=ce[i]; M,sx,sy=sombra(v,[list(f.vertices) for f in o.data.polygons]); Image.fromarray(M).save(D+p[5]+'_s.png'); json.dump([float(sx+IW/2-p[0]),float(sy+ORI-p[1])],open(D+p[5]+'_s.json','w'))
        if x+w>2000: x=0; yy+=lh; lh=0
        W.paste(G.resize((w,h),1),(x,yy)); inf[i]=[x,yy]+p; x+=w; lh=max(lh,h)
    W.crop((0,0,2000,yy+lh)).save(f'{nm}_frente.png'); json.dump(dict(w=IW,h=IH,pecas=inf,luz=[]),open(f'{nm}.json','w')); print('OK',nm,len(inf),flush=True)
