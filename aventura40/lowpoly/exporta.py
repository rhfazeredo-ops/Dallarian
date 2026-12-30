import json,base64,io; from cena_lp import *
P,h=monta(); BO=D.BO+['MART']; pos=[];nor=[];uv=[];sk=[];sw=[]; q14=lambda x:np.round(x,4)
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
R,O=blender(P)
for n,m in P.items():
    me=O[n].data; me.calc_loop_triangles(); cn=[tuple(c.vector) for c in me.corner_normals]; U=me.uv_layers[0].data
    for t in me.loop_triangles:
        for v,l in zip(t.vertices,t.loops):
            pos+=list(m.P[v]); nor+=cn[l]; uv+=list(U[l].uv); b=sorted(m.B[v],key=lambda z:-z[1])[:2]; b=b+[(b[0][0],0.)]*(2-len(b)); sk+=[BO.index(b[0][0]),BO.index(b[1][0])]; sw+=[b[0][1],b[1][1]]
b64=lambda a,t:base64.b64encode(np.asarray(a,t).tobytes()).decode()
CL={}
for nome,ac,N,fps,ini,fim in(('Parado','Idle_Loop',30,15,0,60),('Correr','Jog_Fwd_Loop',24,30,0,24),('GolpeLado','GolpeLado',FIM['GolpeLado']+1,30,0,0),('GolpeCima','GolpeCima',FIM['GolpeCima']+1,30,0,0)):
    F=[]
    for i in range(N):
        T=h.quadro(ac,ini+(fim-ini)*i/N if 'Golpe' not in nome else i)
        for b in BO: A,t=T.get(b,(np.eye(3),np.zeros(3))); F+=list(np.concatenate([A,t[:,None]],1).ravel())
    CL[nome]=dict(n=N,fps=fps,m=b64(F,'<f4'))
im=Image.open('atlas.png').convert('RGB'); f=io.BytesIO(); im.save(f,'WEBP',quality=90); T0=[]
for b in BO: T0+=[1,0,0,(-.62 if b=='MART' else 0),0,1,0,0,0,0,1,(.60 if b=='MART' else 0)]
CL['Modelo']=dict(n=1,fps=1,m=b64(T0,'<f4'))
h.quadro('GolpeCima',22); _A,_t=h.T['MART']; _c=_A@V(0,0,.68)+_t
json.dump(dict(alvo=[round(float(_c[0]),3),round(float(-_c[1]),3)],nb=len(BO),nv=len(pos)//3,pos=b64(np.array(pos)*16000,'<i2'),nor=b64(np.array(nor)*127,'i1'),uv=b64(np.clip(np.array(uv),0,1)*65535,'<u2'),sk=b64(sk,'u1'),sw=b64(np.array(sw)*255,'u1'),cl=CL,tex='data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()),open('modelo.json','w')); print(os.path.getsize('modelo.json')/1e6,'MB',len(pos)//9,'tri')
# mapa uv
from PIL import ImageDraw,ImageFont
def guia(fundo,cor,arq,nomes=True):
    g=fundo.copy().convert('RGB'); d=ImageDraw.Draw(g)
    for m in P.values():
        for us in m.UV: p=[(u*2048,(1-v)*2048) for u,v in us]; d.line(p+[p[0]],fill=cor,width=1)
    ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
    if nomes:
        for i,n in enumerate(('ROSTO (frente no meio)','TUNICA (frente no meio)','SAIA','BRACO','PERNA','BOTA','CABELO','OMBREIRA','BRACELETE','MAO','CINTO','CACHECOL','MARTELO frente','MARTELO lados','CABO','OURO | BOLSA / JOELHO | SOLA')): x,y=(i%4)*512,(i//4)*512; d.rectangle((x,y,x+511,y+511),outline=(255,60,60),width=3); d.rectangle((x+6,y+470,x+16+len(n)*21,y+506),fill=(20,20,24)); d.text((x+11,y+473),n,font=ft,fill=(255,255,255))
    g.save(arq)
guia(Image.new('RGB',(2048,2048),(225,225,225)),(60,60,70),'/home/claude/saida/dallarian_uv_em_branco.png'); guia(im,(255,255,255),'/tmp/uvp.png',False)
