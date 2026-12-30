import sys; from corpo import *
from scipy.ndimage import gaussian_filter1d as gf
H=1.8
# juntas lidas no desenho (altura do boneco = 700; x = distancia do meio)
import os
DYF=float(np.load('dallf_m.npz')['DY']) if os.path.exists('dallf_m.npz') else -.3
JU=dict(dallf_m=dict(pelvis=322,s1=290,s2=262,s3=236,pesc=118,cab=90,topo=6,clav=(12,134),om=(80,150),cot=(136,238),pun=(178,308),dedo=(226,392),quad=(44,330),joe=(62,480),tor=(92,632),pe=(1.45,1.3),dy=DYF,olho=48,queixo=96,axila=208,cint=258,nuca=165,semcabelo=1,hem=420,voltas=6,suav=4,ya=(862,866,846,832),mao=1.35,K=44,liso=.8),
humano_m=dict(pelvis=322,s1=290,s2=262,s3=236,pesc=122,cab=94,topo=6,clav=(12,136),om=(90,154),cot=(122,238),pun=(182,324),dedo=(232,408),quad=(46,326),joe=(46,470),tor=(74,640),pe=(1.45,1.3),olho=50,queixo=98,axila=222))
ALV=dict(dallf_m=[('macrodetails/caucasian-male-young',1),('macrodetails/universal-male-young-maxmuscle-averageweight',1),('torso/torso-vshape-incr',.5)],humano_m=[('macrodetails/caucasian-male-young',1),('macrodetails/universal-male-young-maxmuscle-averageweight',1),('torso/torso-vshape-incr',.6)])
def P(p): return np.array([p[0]/700*H,(1-p[1]/700)*H])
def mascara(n):
    a=np.array(Image.open(f'ref/{n}.png')); return a[...,3]>127,a[...,:3]
def deforma(n):
    V,F,G,B,W,Ho=base(ALV[n]); J=JU[n]; Ds={}
    zz=lambda y:(1-y/700)*H
    def c(b,z0,z1): a,t=Ho[b]; Ds[b]=(np.array([0,a[1],z0]),np.array([0,t[1],z1]))
    c('pelvis',zz(J['pelvis']),zz(J['s1'])); c('spine_01',zz(J['s1']),zz(J['s2'])); c('spine_02',zz(J['s2']),zz(J['s3'])); c('spine_03',zz(J['s3']),zz(J['s3'])+(Ho['spine_03'][1][2]-Ho['spine_03'][0][2])*(zz(J['pesc'])-zz(J['s3']))/(Ho['neck_01'][0][2]-Ho['spine_03'][0][2]))
    c('neck_01',zz(J['pesc']),zz(J['cab'])); c('head',zz(J['cab']),zz(J['topo']))
    olho=ponto(V,dict(strategy='CUBE',cube_name='joint-l-eye')); fr=(np.abs(V[:13380,0])<.012)&(V[:13380,2]>olho[2]-.2)&(V[:13380,2]<olho[2]-.05)&(V[:13380,1]<olho[1]+.01); qx=V[:13380][fr]; qx=qx[qx[:,1]<olho[1]-.0]; q0=qx[:,2].min(); m=(zz(J['olho'])-zz(J['queixo']))/(olho[2]-q0); print('cabeca',m,olho,q0); Ds['head']=(np.eye(3)*m,np.array([0,olho[1]-(1-m)*.05,zz(J['olho'])]),np.array([0,olho[1],olho[2]]))
    for s,k in(('l',1),('r',-1)):
        def d(b,p,q,y0=None,y1=None):
            a,t=Ho[f'{b}_{s}']; p=P(p);q=P(q); Ds[f'{b}_{s}']=(np.array([k*p[0],a[1] if y0 is None else y0,p[1]]),np.array([k*q[0],t[1] if y1 is None else y1,q[1]]))
        d('clavicle',J['clav'],J['om']); d('upperarm',J['om'],J['cot']); d('lowerarm',J['cot'],J['pun'],None,-.10); d('thigh',J['quad'],J['joe']); d('calf',J['joe'],J['tor'])
        if 'ya' in J:
            Y=[(v-766)*H/705+J['dy'] for v in J['ya']]; o_=lambda b:Ds[f'{b}_{s}']; o_('clavicle')[1][1]=Y[0]; o_('upperarm')[0][1]=Y[0]; o_('upperarm')[1][1]=Y[1]; o_('lowerarm')[0][1]=Y[1]; o_('lowerarm')[1][1]=Y[2]
        # mao: tamanho pelo comprimento punho->ponta do dedo
        a=Ho[f'hand_{s}'][0]; t=Ho[f'middle_03_{s}'][1]; p=P(J['pun']); q=P(J['dedo']); yp=Y[2:] if 'ya' in J else (-.10,-.17); w0=np.array([k*p[0],yp[0],p[1]]); w1=np.array([k*q[0],yp[1],q[1]]); m=np.linalg.norm(w1-w0)/np.linalg.norm(t-a); Rm=rot(t-a,w1-w0)@eixo(t-a,m,m*J.get('mao',1.22))
        for b in B:
            if b.endswith('_'+s) and b.split('_')[0] in('hand','index','middle','ring','pinky','thumb'): Ds[b]=(Rm,w0,a)
        e=Ho[f'foot_{s}'][0]; o=P(J['tor']); 
        for b in('foot','ball'): Ds[f'{b}_{s}']=(np.diag([J['pe'][0],J['pe'][1],o[1]/e[2]]),np.array([k*o[0],e[1],o[1]]),e)
    N=np.zeros_like(V)
    novo={}
    for i,b in enumerate(B):
        if b=='Root': A=np.eye(3);p0=q0=np.zeros(3)
        elif len(Ds[b])==3: A,q0,p0=Ds[b]
        else:
            p0,p1=Ho[b]; q0,q1=Ds[b]; al=np.linalg.norm(q1-q0)/np.linalg.norm(p1-p0); A=rot(p1-p0,q1-q0)@eixo(p1-p0,al,1.0)
        N+=W[:,i:i+1]*((V-p0)@A.T+q0); novo[b]=((Ho[b][0]-p0)@A.T+q0,(Ho[b][1]-p0)@A.T+q0)
    return N,F,G,B,W,novo
def mede(M,o,e,p,lim):   # M mascara; o ponto, p perpendicular (m), devolve ate onde vai a silhueta pros dois lados
    h,w=M.shape; m2=h/H; r=[]
    for s in(1,-1):
        d=0
        while d<lim:
            q=o+p*s*d; x=int(round(w/2+q[0]*m2)); y=int(round(h-1-q[1]*m2))
            if not(0<=x<w and 0<=y<h) or not M[y,x]: break
            d+=.002
        r.append(d if d<lim else np.nan)
    return r
def vizinhos(F,n):
    import scipy.sparse as sp
    a=[];b=[]
    for f in F:
        for i in range(len(f)): a+=[f[i],f[i-1]]; b+=[f[i-1],f[i]]
    A=sp.csr_matrix((np.ones(len(a)),(a,b)),(n,n)); A.data[:]=1; d=np.asarray(A.sum(1)).ravel(); return sp.diags(1/np.maximum(d,1))@A
def ajusta(n,voltas=3):
    voltas=JU[n].get('voltas',voltas)
    N,F,G,B,W,Jn=deforma(n); M,_=mascara(n+'_frente'); L,_=mascara(n+'_esq'); body=np.arange(len(N))<13380
    # centro da vista de lado: alinha pelo tornozelo
    h,w=L.shape; m2=h/H
    def lado(z):
        y=int(np.clip(h-1-z*m2,0,h-1)); x=np.where(L[y])[0]; return (x.min()/m2,x.max()/m2) if len(x) else (np.nan,)*2
    z=Jn['calf_l'][1][2]+.03; a,b=lado(z); q=body&(np.abs(N[:,2]-z)<.012); cy=(N[q,1].min()+N[q,1].max())/2; dy=cy-(a+b)/2
    SEG=[('thigh','calf',0),('calf','foot',0),('upperarm','lowerarm',0),('lowerarm','hand',0)]
    AD=vizinhos(F,len(N))
    for vv in range(voltas):
        T=np.zeros_like(N); soma=np.zeros(len(N))
        for bn,_,_ in SEG:
            for s in'lr':
                i=B.index(f'{bn}_{s}'); p0,p1=Jn[f'{bn}_{s}']; o=p0[[0,2]]; e=p1[[0,2]]-o; C=np.linalg.norm(e); e/=C; p=np.array([-e[1],e[0]]); X=N[:,[0,2]]-o; t=X@e/C; u=X@p; dom=body&(W[:,i]>.5)
                K=JU[n].get('K',24); fa=[]; fb=[]; cc=[]; hd=[]
                for k in range(K):
                    tt=(k+.5)/K; q=dom&(np.abs(t-tt)<.75/K)
                    if q.sum()<6: fa.append(np.nan);fb.append(np.nan);continue
                    if bn=='thigh' and 'hem' in JU[n]: tt=max(tt,(o[1]-(1-JU[n]['hem']/700)*H)/(-e[1]*C))
                    mx,mn=u[q].max(),-u[q].min(); r=mede(M,o+e*tt*C,e,p,1.9*max(mx,mn,.03)); hd.append((tt,(r[0]+r[1])/2/max(np.ptp(N[q,1])/2,.01))); fa.append(r[0]/max(mx,.012) if mx>0 else np.nan); fb.append(r[1]/max(mn,.012) if mn>0 else np.nan)
                def limpa(f):
                    f=np.array(f); ok=~np.isnan(f)&(f>.35)&(f<2.6); f=np.interp(np.arange(K),np.where(ok)[0],f[ok]) if ok.any() else np.ones(K); return gf(f,JU[n].get('liso',1.2),mode='nearest')
                fa,fb=limpa(fa),limpa(fb); tk=np.clip(t,0,1)*K-.5; ka,kb=np.interp(tk,range(K),fa),np.interp(tk,range(K),fb); g=np.where(u>0,ka,kb); un=u*g
                yc=np.interp(np.clip(t,0,1),[0,1],[p0[1],p1[1]]); gy=(ka+kb)/2
                if 'suav' in JU[n] and bn in('upperarm','lowerarm'): h_=np.array(hd); ok=~np.isnan(h_[:,1]); q=dom; yb=np.interp(t,h_[:,0],[ (N[dom&(np.abs(t-tt)<.75/K),1].max()+N[dom&(np.abs(t-tt)<.75/K),1].min())/2 for tt in h_[:,0]]); yc=.5*yc+.5*yb; gy=np.interp(t,h_[ok,0],gf(np.clip(h_[ok,1]*(1.12 if bn=='upperarm' else .9),.5,1.8),1.5,mode='nearest'))
                if bn in('thigh','calf'):
                    fy=[];
                    for k in range(K):
                        tt=(k+.5)/K; q=dom&(np.abs(t-tt)<.75/K); zz=(o+e*tt*C)[1]; a,b=lado(min(zz,(1-JU[n]['hem']/700)*H) if 'hem' in JU[n] else zz)
                        
                        if q.sum()<6: fy.append((np.nan,np.nan)); continue
                        c0=np.interp(tt,[0,1],[p0[1],p1[1]]); fy.append(((c0-(a+dy))/max(c0-N[q,1].min(),.01),((b+dy)-c0)/max(N[q,1].max()-c0,.01)))
                    f1,f2=limpa([v[0] for v in fy]),limpa([v[1] for v in fy]); gy=np.where(N[:,1]<yc,np.interp(tk,range(K),f1),np.interp(tk,range(K),f2))
                R=N.copy(); d=(un-u); R[:,0]+=d*p[0]; R[:,2]+=d*p[1]; R[:,1]=yc+(N[:,1]-yc)*gy; T+=W[:,i:i+1]*(R-N)
        # tronco e quadril por fatias de altura
        ti=[B.index(b) for b in('pelvis','spine_01','spine_02','spine_03')]; wt=W[:,ti].sum(1); K=40; z0,z1=Jn['pelvis'][0][2]-.10,Jn['neck_01'][0][2]; fx=[];f1=[];f2=[]; dom=body&(wt>.5)
        for k in range(K):
            z=z0+(z1-z0)*(k+.5)/K; q=dom&(np.abs(N[:,2]-z)<.75*(z1-z0)/K)
            if q.sum()<6: fx.append(np.nan);f1.append(np.nan);f2.append(np.nan);continue
            mx=np.abs(N[q,0]).max(); r=mede(M,np.array([0,z]),None,np.array([1,0]),.60); axila=(1-JU[n]['axila']/700)*H; fx.append(np.nanmean(r)/mx if z<axila and z>(1-JU[n].get('cint',999)/700)*H and z>Jn['pelvis'][0][2]-.03 else np.nan)
            a,b=lado(z); c0=0.; ok1=z>(1-JU[n].get('cint',999)/700)*H; ok2=ok1 and z<(1-JU[n].get('nuca',0)/700)*H; f1.append(np.nan if not ok1 else (c0-(a+dy))/max(c0-N[q,1].min(),.01)); f2.append(np.nan if not ok2 else ((b+dy)-c0)/max(N[q,1].max()-c0,.01))
        def limpa2(f): f=np.array(f,float); ok=~np.isnan(f)&(f>.4)&(f<2.2); return gf(np.interp(np.arange(K),np.where(ok)[0],f[ok]),1.3,mode='nearest')
        tk=np.clip((N[:,2]-z0)/(z1-z0),0,1)*K-.5; fx,f1,f2=map(limpa2,(fx,f1,f2)); R=N.copy(); R[:,0]*=np.interp(tk,range(K),fx); R[:,1]*=np.where(N[:,1]<0,np.interp(tk,range(K),f1),np.interp(tk,range(K),f2)); T+=wt[:,None]*(R-N)
        for _ in range(JU[n].get('suav',10)): T=.5*T+.5*(AD@T)
        N=N+T
    if JU[n].get('semcabelo'):
        from scipy import ndimage as nd
        h2,w2=M.shape; m_=h2/H; br=W[:,[j for j,b in enumerate(B) if b.split('_')[0] in('upperarm','lowerarm','thigh','calf','hand')]].sum(1); ix=nd.distance_transform_edt(~np.pad(M,80),return_distances=False,return_indices=True)
        for _ in range(3):
            x=np.clip((w2/2+N[:,0]*m_).round().astype(int)+80,0,w2+159); y=np.clip((h2-1-N[:,2]*m_).round().astype(int)+80,0,h2+159); T=np.zeros_like(N); T[:,0]=(ix[1][y,x]-x)/m_; T[:,2]=-(ix[0][y,x]-y)/m_; T*=(br>.5)[:,None]
            for _ in range(2): T=.5*T+.5*(AD@T)
            N=N+T
        Lp=np.pad(L,80); ix=nd.distance_transform_edt(~Lp,return_distances=False,return_indices=True); pe_=W[:,[j for j,b in enumerate(B) if b.split('_')[0] in('thigh','calf')]].sum(1); hz=(1-JU[n]['hem']/700)*H
        for _ in range(3):
            x=np.clip(((N[:,1]-dy)*m2).round().astype(int)+80,0,w+159); y=np.clip((h-1-N[:,2]*m2).round().astype(int)+80,0,h+159); T=np.zeros_like(N); T[:,1]=(ix[1][y,x]-x)/m2*((pe_>.5)&(N[:,2]<hz)&(np.abs(ix[1][y,x]-x)<60))
            for _ in range(2): T=.5*T+.5*(AD@T)
            N=N+T
    if JU[n].get('semcabelo'): return N,F,G,B,W,Jn,dy
    # cabelo: o alto da cabeca cresce ate a silhueta do desenho
    hi=W[:,B.index('head')]; zo=(1-JU[n]['olho']/700)*H+.012; q=body&(hi>.5)&(N[:,2]>zo); zt=N[q,2].max(); hf,wf=M.shape; T=np.zeros_like(N); cyh=(N[q,1].min()+N[q,1].max())/2
    z2=np.where(N[:,2]>zo,zo+(N[:,2]-zo)*(H*.992-zo)/(zt-zo),N[:,2]); K=16; ga=[];g1=[];g2=[]
    for k in range(K):
        a0=zo+(zt-zo)*(k+.5)/K; qq=q&(np.abs(N[:,2]-a0)<.7*(zt-zo)/K); zi=zo+(a0-zo)*(H*.992-zo)/(zt-zo); xs=np.where(M[int(np.clip(hf-1-zi*hf/H,0,hf-1))])[0]; a,b=lado(zi); a+=dy;b+=dy
        ga.append((np.ptp(xs)/2/(hf/H))/max(np.abs(N[qq,0]).max(),.01)); g1.append((cyh-a)/max(cyh-N[qq,1].min(),.01)); g2.append((b-cyh)/max(N[qq,1].max()-cyh,.01))
    ga,g1,g2=[gf(np.clip(v,.8,2.),1.,mode='nearest') for v in(ga,g1,g2)]; tk=np.clip((N[:,2]-zo)/(zt-zo),0,1)*K-.5; f=np.clip((N[:,2]-zo)/.03,0,1)*(hi>.5)
    T[:,0]=N[:,0]*(np.interp(tk,range(K),ga)-1)*f; T[:,1]=(N[:,1]-cyh)*(np.where(N[:,1]<cyh,np.interp(tk,range(K),g1),np.interp(tk,range(K),g2))-1)*f; T[:,2]=(z2-N[:,2])*(hi>.5)
    for _ in range(3): T=.5*T+.5*(AD@T)
    N=N+T
    return N,F,G,B,W,Jn,dy
def confere(n,N,arq):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    f,ax=plt.subplots(1,2,figsize=(13,9)); b=N[:13380]
    for a,v,c in((ax[0],'frente',0),(ax[1],'esq',1)):
        im=np.array(Image.open(f'ref/{n}_{v}.png')); h,w=im.shape[:2]; s=H/h; x0=-w/2*s if c==0 else DY; a.imshow(im,extent=(x0,x0+w*s,0,H)); a.scatter(b[:,c],b[:,2],s=.6,c='cyan'); a.set_aspect('equal')
    plt.tight_layout(); plt.savefig(arq,dpi=70)
if __name__=='__main__':
    n=sys.argv[1]; N,F,G,B,W,Jn,DY=ajusta(n); np.savez(f'{n}.npz',N=N,W=W,B=B,DY=DY,J=np.array([np.concatenate(Jn[b]) for b in B])); confere(n,N,'/tmp/v.png')
