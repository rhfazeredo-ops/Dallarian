"""Recorte das skins de fragmento da Sylveth e do Fenric -> img/ui/<n>_corpo.png e _busto.png, e img/frag_s.png (figura da skin)"""
_s=open('arte_gelo_feral.py').read(); exec(_s[:_s.index('LS=(')])
LS=(('0c4d49c4','feral_lobo',(0,0,602,1024),(730,20,1400,690)),('823bd3ce','feral_urso',(0,0,545,1024),(700,20,1420,740)),('aa9020e2','gelo_lua',(0,0,735,1024),(770,10,1420,660)),('a4312d8e','gelo_neve',(0,0,600,1024),(780,30,1400,650)),('97f31eee','gelo_cristal',(0,0,712,1024),(800,110,1440,750)))
W=Image.new('RGB',(4300,960),(150,60,150)); x=0
for f,n,corte,bu in LS:
    a=limpa(f'/mnt/user-data/uploads/{f}-image.png'); o=np.array(a.crop(corte)); L,k=N.label(o[...,3]>0,np.ones((3,3))); t=np.bincount(L.ravel())[1:]; big=np.argmax(t)+1
    borda=set(np.unique(L[:,-3:]))-{0,big}; o[np.isin(L,list(borda))]=0   # pedaço do busto que entrou no corte
    e=o[...,1].astype(int)-np.maximum(o[...,0],o[...,2]).astype(int); q=(o[...,3]>0)&(e>10); o[...,3][q&(e>60)]=0; o[...,1][q]=np.maximum(o[...,0],o[...,2])[q]
    c=Image.fromarray(o); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c.save(U+n+'_corpo.png'); b=a.crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png'); print(n,c.size,q.sum())
    for i in(c,b): W.paste(i,(x,0),i); x+=i.width+5
W.save('/tmp/aa.png')
