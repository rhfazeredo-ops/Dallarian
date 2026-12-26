"""Recorte das 18 skins novas (26/dez/2026) -> img/ui/<n>_corpo.png e _busto.png"""
import sys,glob
_s=open('arte_gelo_feral.py').read(); exec(_s[:_s.index('LS'+'=(')])
LS=(('02270e8c','arcano_eclipse'),('cc411abd','feral_estrela'),('5ff1ace0','sacerdotisa_rubi'),('e4504670','sacerdotisa_cristal'),('2e897571','maga_rubra'),('7e62972e','paladino_rei'),('7ff4adf9','paladina_aurora'),('b99cd5d9','paladina_eclipse'),('fa17c9fe','xama_lobo'),('259fe6de','bruxo_lobo'),('6a7a64cc','paladino_barbaro'),('2e3eaba2','maga_vinho'),('1720ed4d','sacerdotisa_peregrina'),('a4c38490','arcano_dragao'),('71b977f2','orc_lava'),('14b20e1f','feral_pantera'),('f6df757c','feral_gelo'),('8a9ab4b4','gelo_coruja'))
OLHO=dict(arcano_eclipse=((330,48,385,75),(1040,235,1200,335)),arcano_dragao=((325,45,400,72),(1050,225,1210,325)),paladina_aurora=((345,85,420,115),(1080,235,1240,335)),paladina_eclipse=((335,95,410,122),(1060,250,1220,350)))   # olhos verdes de volta
SUJO=dict(maga_vinho=((118,203),(398,206),(215,290)),feral_pantera=((410,490),(70,490)),feral_gelo=((95,520),(365,520)),arcano_eclipse=((355,300),(180,300)),gelo_coruja=((72,115),(345,325),(160,140)),maga_rubra=((70,206),(440,206)),paladino_rei=((195,942),(425,942)),feral_estrela=((50,500),(490,500)))   # fiapos de fundo no corpo
BU=dict()
if __name__=='__main__':
    W=Image.new('RGB',(3400,3*640),(150,60,150)); x=y=0
    for f,n in LS:
        p=glob.glob(f'/mnt/user-data/uploads/{f}*-image.png')[0]; o=np.array(limpa(p)); z=np.array(Image.open(p).convert('RGB')); 
        for x0,y0,x1,y1 in OLHO.get(n,()):
            f_=o[y0:y1,x0:x1,3]<255; l_,k_=N.label(f_); q_=np.zeros_like(f_)
            for i_ in range(1,k_+1):
                m_=l_==i_; ys,xs=np.where(m_)
                if m_.sum()<900 and ys.min()>0 and xs.min()>0 and ys.max()<f_.shape[0]-1 and xs.max()<f_.shape[1]-1: q_|=m_
            q_=N.binary_dilation(q_,iterations=6); o[y0:y1,x0:x1,:3][q_]=z[y0:y1,x0:x1][q_]; o[y0:y1,x0:x1,3][q_]=255; print(n,'olho',int(q_.sum()))
        L,k=N.label(o[...,3]>0,np.ones((3,3))); ob=N.find_objects(L); ar=np.bincount(L.ravel())
        big=int(np.argmax([ar[i+1] if s[1].start<330 else 0 for i,s in enumerate(ob)]))+1; bus=int(np.argmax([ar[i+1] if s[1].start>=330 else 0 for i,s in enumerate(ob)]))+1; lim=ob[bus-1][1].start
        c=o.copy(); b=o.copy()
        for i,s in enumerate(ob,1):
            esq_=i==big or (i!=bus and (s[1].start+s[1].stop)/2<(ob[big-1][1].stop+lim)/2+10)
            (b if esq_ else c)[L==i]=0
        c=Image.fromarray(c); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); a_=np.array(c)
        for x_,y_ in SUJO.get(n,()):
            w_=a_[max(0,y_-45):y_+45,max(0,x_-45):x_+45]; v_=w_.astype(int); d_=v_[...,1]-np.maximum(v_[...,0],v_[...,2]); w_[d_>95]=0; m_=(d_>4)&(d_<=95); w_[...,1][m_]=np.maximum(v_[...,0],v_[...,2])[m_]
        if n=='arcano_eclipse':   # mecha loura esverdeada ao lado da cintura
            for x_ in(180,355): w_=a_[250:350,x_-45:x_+45]; r_,g_,b_=[w_[...,i_].astype(float) for i_ in range(3)]; m_=(g_>r_*.86)&(b_<r_*.62)&(r_>60); w_[...,1][m_]=(r_*.76)[m_]; w_[...,2][m_]=(r_*.36)[m_]
        c=Image.fromarray(a_); c.save(U+n+'_corpo.png')
        b=Image.fromarray(b); bb=b.getbbox(); l=min(bb[3]-bb[1],bb[2]-bb[0]); l=min(l,790 if n=='arcano_eclipse' else 720); cx_=(bb[0]+bb[2])//2+BU.get(n,(0,0))[0]; y0=bb[1]+BU.get(n,(0,0))[1]; b=b.crop((cx_-l//2,y0,cx_-l//2+l,y0+l)).resize((256,256),Image.LANCZOS); b_=np.array(b); l_,k_=N.label(b_[...,3]>0,np.ones((3,3))); ar_=np.bincount(l_.ravel()); b_[np.isin(l_,[i_ for i_ in range(1,k_+1) if ar_[i_]<60])]=0; b=Image.fromarray(b_); b.save(U+n+'_busto.png')
        a_=np.array(c).astype(int); v=(a_[...,1]-np.maximum(a_[...,0],a_[...,2])>40)&(a_[...,3]>60); print(n,c.size,'verdes',int(v.sum()))
        m=c.resize((c.width*620//960,620))
        if x+m.width>3400: x=0;y+=640
        W.paste(m,(x,y),m); W.paste(b.resize((160,160)),(x+m.width-60,y+460),b.resize((160,160))); x+=m.width+110
    W.save('/tmp/aa.png')
