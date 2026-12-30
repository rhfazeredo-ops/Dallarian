# modelo.json do visualizador (mesmo formato do Dallarian) + rastro da ponta da lamina na descida
import json,base64,io; from cena_lya import *
P,h=monta(); BO=D.BO+['ESPADA','ESCUDO']; pos=[];nor=[];uv=[];sk=[];sw=[]
bpy.ops.wm.read_factory_settings(use_empty=True); R,O=blender(P)
for n,m in P.items():
    me=O[n].data; me.calc_loop_triangles(); cn=[tuple(c.vector) for c in me.corner_normals]; U=me.uv_layers[0].data
    for t in me.loop_triangles:
        for v,l in zip(t.vertices,t.loops):
            b={}; [b.__setitem__(k,b.get(k,0)+w) for k,w in m.B[v]]; b=sorted(b.items(),key=lambda z:-z[1])[:2]; q=sum(w for _,w in b); b=[(k,w/q) for k,w in b]; b=b+[(b[0][0],0.)]*(2-len(b))
            pos+=list(m.P[v]); nor+=cn[l]; uv+=list(U[l].uv); sk+=[BO.index(b[0][0]),BO.index(b[1][0])]; sw+=[b[0][1],b[1][1]]
assert max(abs(np.array(pos)))*16000<32767
b64=lambda a,t:base64.b64encode(np.asarray(a,t).tobytes()).decode(); CL={}; linha=lambda T:sum([list(np.concatenate([T[b][0],np.array(T[b][1])[:,None]],1).ravel()) for b in BO],[])
RA={}
for nome,N,fps,fim in(('Parado',30,15,60),('Correr',24,30,24),('GolpeLado',FIM['GolpeLado']+1,30,0),('GolpeCima',FIM['GolpeCima']+1,30,0)):
    F=[]
    for i in range(N): F+=linha({**{'Root':(np.eye(3),np.zeros(3))},**h.quadro(nome,i if 'Golpe' in nome else fim*i/N)})
    CL[nome]=dict(n=N,fps=fps,m=b64(F,'<f4'))
    if 'Golpe' in nome:   # rastro: base e ponta da lamina, 4 amostras por quadro
        a,b=IMP[nome]; b-=1; L=[]
        for f in np.arange(a,b+.01,.25): A,t=h.quadro(nome,f)['ESPADA']; L.append([np.round(A@V(0,0,z)+t,3).tolist() for z in(.42,.85)])
        RA[nome]=dict(ini=a,fim=b,p=L)
CL['Modelo']=dict(n=1,fps=1,m=b64(linha(T0()),'<f4'))
im=Image.open(AQUI+'atlas.png').convert('RGB'); f=io.BytesIO(); im.save(f,'WEBP',quality=92)
s=json.dumps(dict(rastro=RA,nb=len(BO),nv=len(pos)//3,pos=b64(np.round(np.array(pos)*16000),'<i2'),nor=b64(np.array(nor)*127,'i1'),uv=b64(np.clip(np.array(uv),0,1)*65535,'<u2'),sk=b64(sk,'u1'),sw=b64(np.round(np.array(sw)*255),'u1'),cl=CL,tex='data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()))
open(AQUI+'pagina/modelo.json','w').write(s); print(len(s)/1e6,'MB',len(pos)//9,'tri')
