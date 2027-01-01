# python3 foto.py modulo [nome,nome] : fotografa os ícones do ic_<modulo>.js -> out/<nome>.png (256 px) e /tmp/ic_<modulo>.png (folha para conferir)
import sys,subprocess,time,base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance,ImageChops
import numpy as np
mod=sys.argv[1]; so=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else None
os.chdir('/home/claude/icones'); os.makedirs('out',exist_ok=True)
def trata(im):
    a=np.asarray(im).astype(float); al=a[...,3:]/255; c=a[...,:3]/255
    h=np.linspace(0,1,c.shape[0])[:,None,None]; c=c*(1.08-.20*h)                       # clareia em cima, pesa embaixo
    l=c.mean(2,keepdims=True); c=l+(c-l)*1.22; c=np.clip(c,0,1); c=c+.16*(c*c*(3-2*c)-c)*2  # cor viva e contraste
    c=c+np.array([-.012,-.008,.03])*(1-l)*h
    im=Image.fromarray(np.uint8(np.clip(np.concatenate([c,al],2),0,1)*255),'RGBA')
    im.paste(Image.merge('RGB',im.split()[:3]).filter(ImageFilter.UnsharpMask(14,38,0)).filter(ImageFilter.UnsharpMask(3,70,0)),(0,0)); im.putalpha(Image.fromarray(np.uint8(al[...,0]*255))); im=im.resize((256,256),Image.LANCZOS)
    A=im.getchannel('A'); out=A.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.7)); base=Image.new('RGBA',im.size,(26,14,30,0)); base.putalpha(out.point(lambda v:int(v*.92))); base.alpha_composite(im); return base
if __name__=='__main__':
    sv=subprocess.Popen(['python3','-m','http.server','8931'],stdout=-3,stderr=-3); time.sleep(1)
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']); g=b.new_page(); g.on('pageerror',lambda e:print('ERRO',str(e)[:400])); g.on('console',lambda m:m.type=='error' and print('ERRO',m.text[:300]))
            g.goto(f'http://localhost:8931/estudio.html?m={mod}'); g.wait_for_function('window.pronto',timeout=30000); L=g.evaluate('Object.keys(IC)')
            for n in (so or L):
                t=time.time(); im=Image.open(io.BytesIO(base64.b64decode(g.evaluate('n=>foto(n)',n).split(',')[1]))); trata(im).save(f'out/{n}.png'); print(n,round(time.time()-t,1),end=' ',flush=True)
            b.close()
    finally: sv.kill()
    C=6; W=Image.new('RGB',(C*200,-(-len(L)//C)*200),'#1d1530'); d=ImageDraw.Draw(W)
    for i,n in enumerate(L):
        if os.path.exists(f'out/{n}.png'): a=Image.open(f'out/{n}.png').resize((180,180),1); W.paste(a,(i%C*200+10,i//C*200+4),a); d.text((i%C*200+6,i//C*200+186),n,fill='white'); s=a.resize((40,40),1); W.paste(s,(i%C*200+158,i//C*200+156),s)
    W.save(f'/tmp/ic_{mod}.png')
