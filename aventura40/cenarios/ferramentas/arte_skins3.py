"""(variação de arte_skins7.py) Recorte das 3 skins Carmesim/Estelar (Kazhra, Thrakar, Vaelor, bruxo) -> img/ui/<n>_corpo.png e _busto.png. Corpo = tudo que começa na metade esquerda."""
_s=open('arte_gelo_feral.py').read(); exec(_s[:_s.index('LS'+'=(')])
LS=(('20f9a6d7','druida_estrela',(770,90,1410,730)),('147ba924','paladina_carmesim',(785,100,1435,750)),('b428186b','paladina_fenix',(770,20,1450,700)))
_f=_s[_s.index('def limpa(p)'):_s.index('LS'+'=(')]; exec(_f.replace('def limpa(p)','def limpa_esm(p)').replace('nuc=(g>215)&(d>150)|(d>135)','nuc=(g>232)&(r<48)&(b<48)').replace('perto<=3.5','perto<=2.5'))   # esmeraldas: só o verde puro é fundo
OLHO=dict(paladina_carmesim=((1062,284,1198,314),(346,70,402,94)),paladina_fenix=((500,362,548,462),(1062,282,1198,308),(296,110,348,130)))
VAO=dict(paladina_fenix=((215,292,258,325),),bruxo_estrela=((440,0,600,220),(0,580,60,660)),arcano_estrela=((331,58,342,90),(80,300,110,480)),orc_furia=((450,40,475,60),),orc_estrela=((205,200,230,240),))
def vaos(n,c):   # resto de fundo verde preso em vão pequeno
    a=np.array(c)
    for x0,y0,x1,y1 in VAO.get(n,()):
        q=a[y0:y1,x0:x1]; v=q.astype(int); d=v[...,1]-np.maximum(v[...,0],v[...,2]); q[d>45]=0; m=(d>4)&(d<=45); q[m,1]=np.maximum(v[...,0],v[...,2])[m]
    return Image.fromarray(a)
W=Image.new('RGB',(2900,1220),(150,60,150)); x=y=0
for f,n,bu in LS:
    a=(limpa_esm if n=='paladina_fenix' else limpa)(f'/mnt/user-data/uploads/{f}-image.png'); o=np.array(a); z=np.array(Image.open(f'/mnt/user-data/uploads/{f}-image.png').convert('RGB'))
    for x0,y0,x1,y1 in OLHO.get(n,()): o[y0:y1,x0:x1,:3]=z[y0:y1,x0:x1]; o[y0:y1,x0:x1,3]=255   # olhos verdes de volta
    if n=='arcano_carmesim':   # reflexo verde no cabelo, perto do livro
        q=o[330:480,95:262]; v=q.astype(int); d=v[...,1]-np.maximum(v[...,0],v[...,2]); f_=(v[...,1]>v[...,0]*.84)&(q[...,3]>0); q[f_&(d>110)]=0; f_&=d<=110; r_=np.maximum(v[...,0],v[...,1]*.8)[f_]; q[f_,:3]=np.stack([r_,r_*.7,r_*.3],-1).astype(np.uint8)
        l_,k_=N.label(q[...,3]>0); [q.__setitem__(l_==z_+1,0) for z_,c_ in enumerate(np.bincount(l_.ravel())[1:]) if c_<150]
    ot=o.copy(); L,k=N.label(o[...,3]>0,np.ones((3,3)))
    for i,s in enumerate(N.find_objects(L),1):
        if s[1].start>580: o[L==i]=0
    c=Image.fromarray(o); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c=vaos(n,c); c.save(U+n+'_corpo.png'); L2,_=N.label(np.array(a)[...,3]>0,np.ones((3,3))); g=np.array(a) if n not in OLHO else ot.copy(); [g.__setitem__(L2==i,0) for i,s in enumerate(N.find_objects(L2),1) if s[1].start<580]; b=Image.fromarray(g).crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png'); print(n,c.size)
    m=c.resize((c.width*600//960,600)); 
    if x+m.width+260>2900: x=0;y+=610
    W.paste(m,(x,y),m); W.paste(b,(x+m.width,y),b); x+=m.width+262
W.crop((0,0,1900,620)).save('/tmp/aa.png')
