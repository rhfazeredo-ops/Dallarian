"""Atual (em cima) x novo (embaixo) com o cavaleiro em cima, no tamanho do jogo: python3 jogoa6.py <nome da folha> <quadros> <saida>"""
import sys,json,base64,numpy as np; from PIL import Image,ImageDraw
from math import sin,tau
from scipy.ndimage import distance_transform_edt as E_
K=sys.argv[1]; P='/home/claude/mont6/q/'+K; QS=[int(x) for x in sys.argv[2].split(',')]; OUT=sys.argv[3]; W0='/home/claude/mundo40/'; VO=K.endswith('_v'); MT=K.startswith('mt_'); NIV=(0,.5,1.); IDC=np.array([(a,b,c) for a in NIV for b in NIV for c in NIV][1:])*255; J=json.load(open(P+'/cl.json')); cc=np.array([J['cor'][c] for c in J['cl']],float)
def novo(n,suf=''):
    a=np.array(Image.open(f'{P}/{n}.png').convert('RGBA')).astype(float); m=np.array(Image.open(f'{P}/{n}_m.png').convert('RGBA')).astype(float); k=((m[...,None,:3]-IDC[None,None,:len(cc)])**2).sum(-1).argmin(-1); k=k[tuple(E_(m[...,3]<100,return_distances=False,return_indices=True))]; o=np.dstack([np.clip(cc[k]*a[...,:3]/195,0,255),a[...,3]]).astype(np.uint8)
    if suf: z=np.array(Image.open(f'{P}/{n}_f.png').convert('RGBA')); o[~((z[...,0]>127)&(z[...,3]>40))]=0
    return Image.fromarray(o)
if __name__=='__main__':
    import glob
    t=json.load(open(f'/home/claude/mobs5/t/{K}.json')); a=np.concatenate([np.array(Image.open(f'{W0}pv_m_{K}{"~%d"%i if i else ""}.webp'))[...,0] for i in range(t.get('g',1))]); Q=np.frombuffer(base64.b64decode(t['p']),np.uint8).reshape(-1,5).astype(float); c=np.array(t['c']); R=np.concatenate([np.clip(c[Q[:,4].astype(int)]*Q[:,:3]/195,0,255),Q[:,3:4]],1).astype(np.uint8); R[0]=0; q_=np.array(t['q']).reshape(-1,6)
    def velho(k,d): x,y,w,h,ox,oy=q_[k*8+d]; return Image.fromarray(R[a[y:y+h,x:x+w]]),int(ox),int(oy)
    KR=J['KR']; PX=J['PX']; Z0=.66 if MT else .6 if VO else .5; PE=round(PX/2+Z0*54*.766); Z=1.5 if not VO else 1.25; S_=int((210 if not VO else 250)*Z); H_=int((210 if not VO else 250)*Z); W=Image.new('RGB',(S_*8+90,H_*2*len(QS)),(122,150,107)); D=ImageDraw.Draw(W); rid=Image.open(W0+'paladino_sela.png').convert('RGBA'); L=json.loads(open(W0+'mts.js').read().split('MTS=')[1].split('};')[0]+'}')[K[3:]][3] if MT else dict(grifo=12,hipogrifo=14,manticora=12)[K.split('_')[0]]; e=K[3:]
    def alto(q):
        if MT: c_=q<8; f=(q+.25)/8 if c_ else [0,.25,.75][q-8]; return round(51.3*((.045*sin(f*tau*2) if c_ else .01*sin(f*tau)) if e[:3]=='ave' else (.02*sin(f*tau*2) if c_ else .012*sin(f*tau)) if e[:3]=='ara' else (.045 if c_ else .035)*sin(f*tau)))
        if not VO and q>5: return 0
        f=(q+(.5 if VO else .25))/6; return round(49.6*(.05*sin(f*tau) if VO else .035*sin(f*tau*2+.6)+.01))
    def cola(im,cx,cy,k): im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),1); W.paste(im,(round(cx),round(cy)),im)
    for iq,q in enumerate(QS):
        for l in(0,1):
            for d in range(8):
                cx=90+S_*(d+.5); cy=H_*(iq*2+l)+H_*(.73 if not VO else .74); D.ellipse([cx-24*Z*1.4,cy-15*Z,cx+24*Z*1.4,cy+15*Z],fill=(92,116,82))
                if l: im=novo(q*8+d); cola(im,cx-PX/2*Z,cy-PE*Z,Z/KR)
                else: im,ox,oy=velho(q,d); cola(im,cx+ox*Z/t['k'],cy+oy*Z/t['k'],Z/t['k'])
                r=rid.crop((0,d*138,138,d*138+138)); cola(r,cx-69*Z,cy+(-L-91-alto(q))*Z,Z)
                if d in(0,1,7) and l: cola(novo(q*8+d,'f'),cx-PX/2*Z,cy-PE*Z,Z/KR)
            D.text((10,int(cy-60)),['ATUAL','NOVO'][l],fill=(20,24,18),font_size=22)
    W.save(OUT); print(OUT,W.size)
