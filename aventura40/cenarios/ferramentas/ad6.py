# python3 ad6.py saida chave:Nome,... : antes (pixel) x agora, no jogo
import sys; sys.path.insert(0,'/home/claude/t')
import base; from base import *
from PIL import ImageDraw,ImageFont; import glob
OUT=sys.argv[1]; K=[x.split(':') for x in sys.argv[2].split(',')]
def tira(d,porta,sai):
    P=subprocess.Popen
    base.subprocess.Popen=lambda a,**k:P([d if x=='/tmp/tm' else x for x in a],**k); t=T('paladino','garganta',porta=porta); base.subprocess.Popen=P; t.W(1500); t.J("document.querySelectorAll('#ac,#hb,#joy,#cr').forEach(e=>e.style.visibility='hidden')")
    for k,_ in K:
        v=k in('grifo','hipogrifo','manticora'); b=(k+'_v') if v else 'mt_'+k
        t.J("""(async()=>{MB.length=0;await folha('%s');try{await folha('%s_f')}catch(e){}})()"""%(b,b))
        t.J("""(()=>{pausa=true;const b='%s',c=CEL[b];des();g.fillStyle='#7a966b';g.fillRect(0,0,VW,VH);[1,2].forEach((d,i)=>{const x=200+i*190,y=VH*.62;somb(x+cx,y+cy,24);cavaleiro(b,c,c[2],%s,d,x,y,0,b)})})()"""%(b,'1' if v else '(i%2?8:2)')); t.pg.screenshot(path=f'/tmp/ad_{sai}_{k}.png')
    t.fim()
tira('/tmp/velho/aventura/jogo',8871,'a'); tira('/tmp/tm',8872,'d')
f=ImageFont.truetype(sorted(x for x in glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True) if 'Sans' in x and 'Mono' not in x)[0],34)
h=[420 if k in('grifo','hipogrifo','manticora') else 340 for k,_ in K]; W=Image.new('RGB',(1780,64+sum(h)+4*len(h)),(28,26,40)); D=ImageDraw.Draw(W); D.text((390,12),'ANTES',font=f,fill='white'); D.text((1280,12),'AGORA',font=f,fill='white'); y=64
for (k,n),a in zip(K,h):
    for j,s in enumerate('ad'): W.paste(Image.open(f'/tmp/ad_{s}_{k}.png').convert('RGB').crop((300,555-a,1180,555)),(5+j*890,y))
    D.text((20,y+8),n,font=f,fill='white'); y+=a+4
W.save(OUT); print(W.size)
