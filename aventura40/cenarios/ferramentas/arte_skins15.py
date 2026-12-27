"""Recorte das 15 skins de raça e de fragmento (27/dez/2026) -> img/ui/<n>_corpo.png e _busto.png"""
import sys,glob
_s=open('arte_gelo_feral.py').read(); exec(_s[:_s.index('LS'+'=(')])
LS=(('226b8405','feral_luarh'),('555be739','druida_luarh'),('0e451b51','gelo_luarh'),('a1e26d3e','bruxo_alcateia'),('ec51e985','orc_alcateia'),('37ad30a8','xama_alcateia'),('9f44d267','paladino_leal'),('3f737b16','maga_leal'),('c33558d2','sacerdotisa_leal'),('c56da4d9','paladina_asa'),('cc52cd39','arcano_asa'),('684ce6cb','arqueiro_asa'),('4c3fc363','sacerdotisa_coroa'),('4c42c713','paladino_cruz'),('b97452dc','paladina_cruz'))
OLHO=dict(paladina_asa=((350,75,410,105),(1090,270,1250,325)),arcano_asa=((300,45,355,75),(1050,245,1190,290)),arqueiro_asa=((320,70,375,105),(1030,330,1210,380)),paladina_cruz=((345,60,405,90),(1060,275,1210,320)))   # olhos verdes de volta
SUJO=dict()
GEMA=dict(paladina_asa=((382,186,412,222),(545,338,592,416),(1180,536,1256,612),(360,84,404,100)),arcano_asa=((318,168,346,212),(512,50,540,84),(428,126,452,164),(592,124,618,160),(1114,534,1184,624),(302,54,350,70)),arqueiro_asa=((338,188,372,238),(1136,608,1198,716),(324,80,372,96)),paladina_cruz=((350,66,402,84),))   # esmeraldas e olhos: cor original de volta
BRILHO=dict(sacerdotisa_coroa=((92,52,206,160),(562,200,640,276)))   # luz amarela pintada por cima do verde
BU=dict()
if __name__=='__main__':
    W=Image.new('RGB',(3400,3*640),(120,110,130)); x=y=0
    for f,n in LS:
        p=glob.glob(f'/mnt/user-data/uploads/{f}*-image.png')[0]; o=np.array(limpa(p)); z=np.array(Image.open(p).convert('RGB')); 
        for x0,y0,x1,y1 in OLHO.get(n,()):
            f_=o[y0:y1,x0:x1,3]<255; l_,k_=N.label(f_); q_=np.zeros_like(f_)
            for i_ in range(1,k_+1):
                m_=l_==i_; ys,xs=np.where(m_)
                if m_.sum()<900 and ys.min()>0 and xs.min()>0 and ys.max()<f_.shape[0]-1 and xs.max()<f_.shape[1]-1: q_|=m_
            q_=N.binary_dilation(q_,iterations=6); o[y0:y1,x0:x1,:3][q_]=z[y0:y1,x0:x1][q_]; o[y0:y1,x0:x1,3][q_]=255; print(n,'olho',int(q_.sum()))
        for x0,y0,x1,y1 in GEMA.get(n,()):
            v=z[y0:y1,x0:x1].astype(int); m_=~((v[...,1]>200)&(v[...,0]<70)&(v[...,2]<70)); o[y0:y1,x0:x1,:3][m_]=z[y0:y1,x0:x1][m_]; o[y0:y1,x0:x1,3][m_]=255
        for x0,y0,x1,y1 in BRILHO.get(n,()):
            v=z[y0:y1,x0:x1].astype(float); m_=(v[...,1]-v[...,0]>10)&(v[...,1]>120)&(v[...,2]<200); w_=o[y0:y1,x0:x1]; w_[m_]=np.dstack([np.full(m_.shape,255.),np.full(m_.shape,214.),np.full(m_.shape,96.),np.clip((v[...,0]-40)*1.1,0,255)])[m_].astype(np.uint8)
        L,k=N.label(o[...,3]>0,np.ones((3,3))); ob=N.find_objects(L); ar=np.bincount(L.ravel())
        big=int(np.argmax([ar[i+1] if s[1].start<330 else 0 for i,s in enumerate(ob)]))+1; bus=int(np.argmax([ar[i+1] if s[1].start>=330 else 0 for i,s in enumerate(ob)]))+1; lim=ob[bus-1][1].start
        c=o.copy(); b=o.copy()
        for i,s in enumerate(ob,1):
            esq_=i==big or (i!=bus and (s[1].start+s[1].stop)/2<(ob[big-1][1].stop+lim)/2+10)
            (b if esq_ else c)[L==i]=0
        c=Image.fromarray(c); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); a_=np.array(c)
        for x_,y_ in SUJO.get(n,()):
            w_=a_[max(0,y_-45):y_+45,max(0,x_-45):x_+45]; v_=w_.astype(int); d_=v_[...,1]-np.maximum(v_[...,0],v_[...,2]); w_[d_>95]=0; m_=(d_>4)&(d_<=95); w_[...,1][m_]=np.maximum(v_[...,0],v_[...,2])[m_]
        if n=='-':   # mecha loura esverdeada ao lado da cintura
            for x_ in(180,355): w_=a_[250:350,x_-45:x_+45]; r_,g_,b_=[w_[...,i_].astype(float) for i_ in range(3)]; m_=(g_>r_*.86)&(b_<r_*.62)&(r_>60); w_[...,1][m_]=(r_*.76)[m_]; w_[...,2][m_]=(r_*.36)[m_]
        c=Image.fromarray(a_); c.save(U+n+'_corpo.png')
        b=Image.fromarray(b); bb=b.getbbox(); l=min(bb[3]-bb[1],bb[2]-bb[0]); l=min(l,790 if n=='-' else 720); cx_=(bb[0]+bb[2])//2+BU.get(n,(0,0))[0]; y0=bb[1]+BU.get(n,(0,0))[1]; b=b.crop((cx_-l//2,y0,cx_-l//2+l,y0+l)).resize((256,256),Image.LANCZOS); b_=np.array(b); l_,k_=N.label(b_[...,3]>0,np.ones((3,3))); ar_=np.bincount(l_.ravel()); b_[np.isin(l_,[i_ for i_ in range(1,k_+1) if ar_[i_]<60])]=0; b=Image.fromarray(b_); b.save(U+n+'_busto.png')
        a_=np.array(c).astype(int); v=(a_[...,1]-np.maximum(a_[...,0],a_[...,2])>40)&(a_[...,3]>60); print(n,c.size,'verdes',int(v.sum()))
        m=c.resize((c.width*620//960,620))
        if x+m.width>3400: x=0;y+=640
        W.paste(m,(x,y),m); W.paste(b.resize((160,160)),(x+m.width-60,y+460),b.resize((160,160))); x+=m.width+110
    W.save('/tmp/aa.png')
