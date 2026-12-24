"""Remenda o chão dos mapas onde um prédio ou estátua antiga aparecia e a peça nova não cobre. Guarda o chão original em antes_vilas/ e lê de lá.
Copia o chão de um trecho limpo vizinho (nunca borra)."""
import json,os,sys,re,subprocess,numpy as np
from PIL import Image,ImageFilter
os.makedirs('antes_vilas',exist_ok=True)
D=json.loads(subprocess.check_output(['node','-e',"""const fs=require('fs'),vm=require('vm');const c={B:0};vm.createContext(c);
vm.runInContext(fs.readFileSync('base.js','utf8').replace(/^const B=/,'B=')+';'+fs.readFileSync('cores.js','utf8').replace(/^const /,'var ')+';'+fs.readFileSync('vilas.js','utf8').replace(/^const /gm,'var '),c);
const O={};for(const f of fs.readdirSync('.').filter(f=>/^[a-z_]+\\.json$/.test(f))){let m;try{m=JSON.parse(fs.readFileSync(f))}catch(e){continue}if(!m.pecas||!m.mask)continue;const n=f.slice(0,-5);if(!fs.existsSync(n+'_fundo.png'))continue;const old=m.pecas.map(p=>p.slice());c.M=m;c.us=[];c.np=[];c.fecha_=c.abre_=()=>{};c.n=n;vm.runInContext('globalThis.M=M;vilasNovas(n,np,us)',c);const s=new Set(c.M.pecas.map(p=>p.slice(0,8).join())),v=old.filter(p=>!s.has(p.slice(0,8).join()));const nv=c.M.pecas.filter(p=>p[8]);if(v.length)O[n]={v,nv}}console.log(JSON.stringify(O))"""]))
FO={k:Image.open(k+'.png').convert('RGBA') for k in('templos','bancas','estatuas')}; so=sys.argv[1:]
for n,q in D.items():
    if so and n not in so: continue
    a='antes_vilas/'+n+'_fundo.png'
    if not os.path.exists(a): Image.open(n+'_fundo.png').save(a)
    F=np.array(Image.open(a).convert('RGB')); H,W=F.shape[:2]; j=json.load(open(n+'.json')); R=Image.open(n+'_frente.png').convert('RGBA')
    def sil(L,fo):
        A=Image.new('L',(W,H))
        for p in L: c=fo(p).crop((p[0],p[1],p[0]+p[4],p[1]+p[5])).getchannel('A').point(lambda v:255*(v>90)); A.paste(255,(int(p[2]),int(p[3])),c)
        return A
    ve=np.array(sil(q['v'],lambda p:R).filter(ImageFilter.MaxFilter(5)))>0; no=np.array(sil(q['nv'],lambda p:FO[p[8]]))>0
    outras=np.array(sil([p for p in j['pecas'] if p not in q['v']],lambda p:R).filter(ImageFilter.MaxFilter(5)))>0
    CA=[p for p in q['v'] if p[7] in('capela','torre','casa','tenda')]; ca=np.array(sil(CA,lambda p:R).filter(ImageFilter.MaxFilter(5)))>0
    falta=(ve&~no)|(ca&~outras); tot=0   # casa antiga some inteira (o templo fica transparente quando o herói passa atrás)
    for p in q['v']:
        x0,y0,x1,y1=max(0,p[2]-6),max(0,p[3]-6),min(W,p[2]+p[4]+6),min(H,p[3]+p[5]+6); m=falta[y0:y1,x0:x1]
        if not m.any(): continue
        oc=(ve|outras); best=None   # deslocamento cujo trecho está limpo e combina melhor na borda
        an=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)))>0; an&=~ve[y0:y1,x0:x1]&~outras[y0:y1,x0:x1]
        for dy in range(-260,261,20):
            for dx in range(-420,421,20):
                a0,b0=x0+dx,y0+dy
                if a0<0 or b0<0 or a0+x1-x0>W or b0+y1-y0>H: continue
                su=(oc[b0:b0+y1-y0,a0:a0+x1-x0]&m).sum()
                if su>m.sum()*.004: continue
                S=F[b0:b0+y1-y0,a0:a0+x1-x0].astype(int); e=np.abs(S[an]-F[y0:y1,x0:x1].astype(int)[an]).mean()+(abs(dx)+abs(dy))*.01+su
                if best is None or e<best[0]: best=(e,a0,b0)
        if best is None:   # sem um trecho único: remenda em quadros pequenos, cada um com o seu vizinho limpo
            O=np.array(Image.open(a).convert('RGB')); q_=36
            for by in range(y0,y1,q_):
                for bx in range(x0,x1,q_):
                    mm=falta[by:min(by+q_,y1),bx:min(bx+q_,x1)]
                    if not mm.any(): continue
                    hh,ww=mm.shape; b2=None
                    X0,Y0=max(0,bx-8),max(0,by-8); viz=~oc[Y0:by+hh+8,X0:bx+ww+8]; alvo=np.median(O[Y0:by+hh+8,X0:bx+ww+8][viz],0) if viz.sum()>40 else None
                    for r in range(12,560,12):
                        for t in range(0,360,20):
                            a0=bx+int(r*np.cos(np.radians(t))); b0=by+int(r*np.sin(np.radians(t)))
                            if a0<0 or b0<0 or a0+ww>W or b0+hh>H or (oc[b0:b0+hh,a0:a0+ww]&mm).any(): continue
                            e=r*.12+(np.abs(np.median(O[b0:b0+hh,a0:a0+ww].reshape(-1,3),0)-alvo).sum() if alvo is not None else 0)
                            if b2 is None or e<b2[0]: b2=(e,a0,b0)
                        if b2 and r>b2[0]/.12: break
                    if b2: F[by:by+hh,bx:bx+ww][mm]=O[b2[2]:b2[2]+hh,b2[1]:b2[1]+ww][mm]
                    else: print('   quadro sem vizinho',n,bx,by)
            print(n,p[7],int(m.sum()),'em quadros'); continue
        _,a0,b0=best; F[y0:y1,x0:x1][m]=np.array(Image.open(a).convert('RGB'))[b0:b0+y1-y0,a0:a0+x1-x0][m]; tot+=int(m.sum()); print(n,p[7],int(m.sum()),'dif',round(best[0],1))
    Image.fromarray(F).save(n+'_fundo.png')

    if n=='ribeira':   # a cerca atrás da torre antiga trazia pedaços dela no recorte
        a2='antes_vilas/ribeira_frente.png'
        if not os.path.exists(a2): R.save(a2)
        R2=np.array(Image.open(a2).convert('RGBA')); vv=np.array(sil(CA,lambda p:Image.open(a2).convert('RGBA')))>0
        for p in j['pecas']:
            if p[7] in('cerca','casa','horta','poste','moita') and p not in q['v']:
                s_=vv[p[3]:p[3]+p[5],p[2]:p[2]+p[4]]; c_=R2[p[1]:p[1]+p[5],p[0]:p[0]+p[4]]; h_=min(s_.shape[0],c_.shape[0]); w_=min(s_.shape[1],c_.shape[1])
                if p[7]!='casa' and (s_[:h_,:w_]&(c_[:h_,:w_,3]>0)).any(): c_[:h_,:w_,3][s_[:h_,:w_]]=0; print('limpou',p[7],p[2:4])
        Image.fromarray(R2).save('ribeira_frente.png')
