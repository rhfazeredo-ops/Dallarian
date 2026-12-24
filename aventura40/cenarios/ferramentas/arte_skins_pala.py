"""Recorte das skins do Dallarian (Estelar e Titã da Alvorada) -> img/ui/<n>_corpo.png e _busto.png"""
_s=open('arte_gelo_feral.py').read(); exec(_s[:_s.index('LS'+'=(')])
LS=(('126d502b','paladino_tita',(0,0,580,1024),(830,100,1430,700)),('8a55d491','paladino_estrela',(0,0,580,1024),(800,90,1420,710)))
W=Image.new('RGB',(1600,960),(150,60,150)); x=0
for f,n,corte,bu in LS:
    a=limpa(f'/mnt/user-data/uploads/{f}-image.png'); o=np.array(a.crop(corte)); L,k=N.label(o[...,3]>0,np.ones((3,3))); big=np.argmax(np.bincount(L.ravel())[1:])+1; o[L!=big]=0
    c=Image.fromarray(o); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c.save(U+n+'_corpo.png'); b=a.crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png'); print(n,c.size)
    for i in(c,b): W.paste(i,(x,0),i); x+=i.width+5
W.save('/tmp/aa.png')
