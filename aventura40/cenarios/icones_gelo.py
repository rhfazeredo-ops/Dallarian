"""Os 30 ícones de Morgélia feitos pelo dono (fundo magenta) -> img/gelo_ic.png, no tamanho original (sem reduzir, para não borrar). python3 icones_gelo.py folha.png [gelo2_ic]  (2ª folha: Skarn, floresta, campos, Oficina do Costureiro e lago)"""
import sys,numpy as np; from PIL import Image,ImageDraw; from scipy import ndimage as nd
J='/home/claude/dallarian/aventura/jogo/img/'; S=240; SAI=sys.argv[2] if len(sys.argv)>2 else 'gelo_ic'; N2=SAI!='gelo_ic'
v=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int); r,g,b=v[...,0],v[...,1],v[...,2]; mag=np.minimum(r,b)-g; H,W=g.shape
fig=~((mag>110)&(np.minimum(r,b)>120)); 
if SAI=='gelo3_ic':   # aurora e flor têm roxo/rosa de verdade: só é fundo a mancha grande que tem magenta puro
    lb,nb=nd.label(~fig); pu=nd.sum((mag>185)&(g<45),lb,range(1,nb+1)); fig=~np.isin(lb,[i+1 for i in range(nb) if pu[i]>=3])
l,n=nd.label(fig,np.ones((3,3))); O=nd.find_objects(l); T=nd.sum(fig,l,range(1,n+1))
o=np.dstack([v,fig*255]); borda=fig&((nd.binary_dilation(~fig,iterations=2)&(mag>25))|(mag>38)&(not N2 or nd.binary_dilation(~fig,iterations=4))); o[borda,0]=np.minimum(r,g+12)[borda]; o[borda,2]=np.minimum(b,g+22)[borda]   # tira o rosa do contorno
def moldura():
    y,x=np.mgrid[:S*2,:S*2]; d=np.clip(np.hypot(x-S,y-S)/(S*1.25),0,1)[...,None]; f=(np.array((34,66,112))*(1-d)+np.array((6,12,34))*d).round().astype('uint8'); f=Image.fromarray(f); m=Image.new('L',f.size,0); ImageDraw.Draw(m).rounded_rectangle([4,4,S*2-5,S*2-5],64,fill=255); f=f.convert('RGBA'); f.putalpha(m); q=ImageDraw.Draw(f)
    for i,(c,e) in enumerate((((70,40,16),16),((226,166,52),12),((255,226,120),5))): k=4+i*(2 if i<2 else 2.5); q.rounded_rectangle([k,k,S*2-1-k,S*2-1-k],64-k,outline=c+(255,),width=e)
    return f.resize((S,S),Image.LANCZOS)
M=moldura(); F=Image.new('RGBA',(S*30,S)); dono={}
for i,(s,t) in enumerate(zip(O,T)):
    if t<6: continue
    cy,cx=(s[0].start+s[0].stop)/2,(s[1].start+s[1].stop)/2; dono.setdefault((min(4,int(cy/(H/5))),min(5,int(cx/(W/6)))),[]).append(i+1)
assert len(dono)==30
for k in range(30):
    L=dono[(k//6,k%6)]; m=np.isin(l,L); ys,xs=np.where(m); a=o.copy(); a[~m,3]=0; c=Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1].astype('uint8'),'RGBA'); print(k,c.size,end=' '); f_=min(1,222/max(c.size)) if SAI=='gelo4_ic' else 1; c=c if f_==1 else c.resize((round(c.width*f_),round(c.height*f_)),Image.LANCZOS); assert max(c.size)<=S-10,c.size
    if SAI=='gelo3_ic' and k in(12,25): c=c.resize((round(c.width*.93),round(c.height*.93)),Image.LANCZOS)
    if k==23 and not N2:   # aliança: limpa a mancha roxa no vão do anel
        z=np.array(c); w=z.astype(int); yy,xx=np.mgrid[:z.shape[0],:z.shape[1]]; X=xx+(S-c.width)//2; Y=yy+(S-c.height)//2; vao=(X>66)&(X<166)&(Y>90)&(Y<122)&(Y<147-.18*X-(X>112)*1); z[vao&(w[...,1]<115)&(w[...,2]>w[...,0]-4)&~((w[...,0]>70)&(w[...,1]>50)&(w[...,2]<w[...,0]))]=0; c=Image.fromarray(z)
    q=M.copy(); dx=5 if SAI=='gelo2_ic' and k==28 else 0; q.alpha_composite(c,((S-c.width)//2+dx,(S-c.height)//2-dx)); F.paste(q,(k*S,0))
F.save(J+SAI+'.png'); P=Image.new('RGB',(S*8,S*4),(40,40,60)); [P.paste(F.crop((k*S,0,k*S+S,S)),(k%8*S,k//8*S),F.crop((k*S,0,k*S+S,S))) for k in range(30)]; P.save('/tmp/v.png')
