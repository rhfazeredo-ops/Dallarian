# atlas das pecas + recorte em celulas: miolo opaco (desenhado sem mistura, com profundidade) e borda (com mistura). K = px por unidade
import json,numpy as np; from PIL import Image
J=json.load(open('q/pecas.json')); T={}; CE=40
def monta(chave,W,arq,ql):
    L=[(n,Image.open(f'q/{n}{"_s" if chave=="s" else ""}.png').convert('RGBA')) for n in J if chave in J[n] and n!='am_teal']; L=sorted([(n,i,i.getbbox()) for n,i in L],key=lambda t:-(t[2][3]-t[2][1])); pos=[]
    import rectpack; pk=rectpack.newPacker(rotation=False,pack_algo=rectpack.MaxRectsBssf); pk.add_bin(W,4096)
    for q,(n,i,b) in enumerate(L): pk.add_rect(b[2]-b[0]+4,b[3]-b[1]+4,q)
    pk.pack(); R=pk.rect_list(); assert len(R)==len(L),'nao coube em 4096'; Y=max(r[2]+r[4] for r in R)
    for _,x,y,w,h,q in R: pos.append((*L[q],x+2,y+2))
    im=Image.new('RGBA',(W,Y))
    for n,i,b,x,y in pos:
        c=i.crop(b); a=np.array(c); a[a[...,3]>=246,3]=255; a[a[...,3]<6]=0; im.paste(Image.fromarray(a),(x,y)); o=J[n][chave]; w,h=c.size; d=[x,y,w,h,round(o[2]-b[0],1),round(o[3]-b[1],1)]; T.setdefault(n,{})[chave]=d
        if chave=='o':
            al=a[...,3]; op=[]; mi=[]
            if w*h<26000: mi=[[0,0,w,h]]
            else:
                for v in range(0,h,CE):
                    run=None
                    for u in range(0,w+CE,CE):
                        s=al[v:v+CE,u:u+CE] if u<w else None; big=al[max(0,v-1):v+CE+1,max(0,u-1):u+CE+1] if u<w else None; t=0 if s is None or not s.any() else 2 if big.min()==255 and v>0 and u>0 and v+CE<h and u+CE<w else 1
                        if run and run[0]!=t: (op if run[0]==2 else mi).append([run[1],v,min(u,w)-run[1],min(CE,h-v)]) if run[0] else None; run=None
                        if t and not run: run=(t,u)
            T[n]['c']=op; T[n]['b']=mi
    im.save('pagina/'+arq,quality=ql,method=6); print(arq,im.size)
monta('o',4096,'natureza.webp',93); monta('s',2048,'sombras.webp',80); json.dump(T,open('pagina/natureza.json','w'),separators=(',',':'))
N=['carv1','anciao','pin1','roc4','par1']; print({n:(len(T[n]['c']),len(T[n]['b']),round(sum(q[2]*q[3] for q in T[n]['c'])/sum(q[2]*q[3] for q in T[n]['c']+T[n]['b']),2)) for n in N})
