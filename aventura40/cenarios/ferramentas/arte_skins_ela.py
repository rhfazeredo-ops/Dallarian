"""Recorte das skins de fragmento da Elarion -> img/ui/<n>_corpo.png e _busto.png, e img/frag_s.png (figura da skin)"""
_s=open('arte_gelo_feral.py').read(); exec(_s[:_s.index('LS'+'=(')])
LS=(('63c6043b','arqueiro_carmesim',(0,0,632,1024),(800,40,1460,700)),('70ff9c4b','arqueiro_estrela',(0,0,590,1024),(800,40,1460,700)),('a2545b48','arqueiro_fenix',(0,0,590,1024),(800,40,1460,700)),('8b0790e0','arqueiro_branco',(0,0,602,1024),(800,40,1460,700)))
W=Image.new('RGB',(4300,960),(150,60,150)); x=0
for f,n,corte,bu in LS:
    a=limpa(f'/mnt/user-data/uploads/{f}-image.png'); orig=Image.open(f'/mnt/user-data/uploads/{f}-image.png').convert('RGBA'); [a.paste(orig.crop(r),r[:2]) for r in((322,84,372,108),(1030,338,1205,376))];   # olhos verdes voltam da arte
    o=np.array(a.crop(corte)); L,k=N.label(o[...,3]>0,np.ones((3,3))); t=np.bincount(L.ravel())[1:]; big=np.argmax(t)+1
    borda=set(np.unique(L[:,-3:]))-{0,big}; o[np.isin(L,list(borda))]=0   # pedaço do busto que entrou no corte
    e=o[...,1].astype(int)-np.maximum(o[...,0],o[...,2]).astype(int); q=(o[...,3]>0)&(e>10); q[84:108,322:372]=False; q&=N.distance_transform_edt(o[...,3]>0)<=5; o[...,3][q&(e>60)]=0; o[...,1][q]=np.maximum(o[...,0],o[...,2])[q]
    c=Image.fromarray(o); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c.save(U+n+'_corpo.png'); b=a.crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png'); print(n,c.size,q.sum())
    for i in(c,b): W.paste(i,(x,0),i); x+=i.width+5
W.save('/tmp/aa.png')
