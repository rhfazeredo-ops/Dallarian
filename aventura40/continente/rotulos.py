from plano import *; from PIL import Image, ImageDraw, ImageFont, ImageFilter
im=Image.open('puro.png').convert('RGB').resize((3400,2822),1); k=3400/50; F=lambda s:ImageFont.truetype('alm.ttf',s); FN=lambda s:ImageFont.truetype('nun.ttf',s)
def cor(a): 
    for m,c in((12,(120,214,96)),(24,(240,214,88)),(36,(246,160,64)),(48,(236,92,72)),(99,(196,110,240))):
        if a<=m: return c
som=Image.new('L',im.size,0); ds=ImageDraw.Draw(som); T=[]
def t(x,y,s,f,c,an='mm',b=6): T.append((x,y,s,f,c,an)); ds.text((x,y),s,font=f,fill=255,anchor=an,stroke_width=b)
def quebra(s):
    p=s.split(' '); 
    if len(s)<13 or len(p)<2: return [s]
    i=min(range(1,len(p)),key=lambda i:abs(len(' '.join(p[:i]))-len(' '.join(p[i:])))); return [' '.join(p[:i]),' '.join(p[i:])]
DES=dict(lago=(0,1.9),selva=(-1.2,.6),mangue=(1,0),cinzas=(1.6,1.0),trono=(-.5,-1.0),campos=(1.2,2.2),velmor=(.6,.7),costa=(-1.2,2.3),outono=(-.9,.6),trigais=(.4,1.6),clareira=(2.2,-1.9),vidro=(1.1,-1.3),seco=(-.2,.3),picos=(-1.4,.9),aldren=(-1.8,-.5),pradaria=(1.6,-.6),lodosos=(1.3,-.6),brumas=(.5,-1.7),cervos=(1.4,.5),savana=(-.9,1.4),dourado=(-2.2,-.2),planicie=(-1.4,.6),abismo=(.2,-1.2),ossos=(.1,-1.5),fungos=(.6,-.3),mata=(-1.0,-.6),cristal=(-.6,-.5),vagalumes=(-.9,0),garganta=(.7,.5),valsanthar=(1.0,.2))
pil=[]
for z,(n,x,y,a,b,bi) in Z.items():
    dx,dy=DES.get(z,(0,0)); x,y=(x+dx)*k,(y+dy)*k; L=quebra(n); f=F(52)
    for i,l in enumerate(L): t(x,y+(i-(len(L)-1)/2)*46,l,f,(255,250,232))
    pil.append((x,y+(len(L)*46)/2+22,f'{a}–{b}',cor((a+b)/2)))
for v,(n,x,y,tp,ra) in V.items():
    r=dict(capital=1.12,porto=.85,inicial=.72,vila=.5)[tp]; t(x*k,(y-r)*k-14,n,F(66 if tp=='capital' else 50 if tp!='vila' else 38),(255,226,140) if tp!='vila' else (255,238,190))
t(23.6*k,32.9*k,'Baía de',F(46),(190,224,240)); t(23.9*k,33.6*k,'Brumamar',F(46),(190,224,240)); t(40.3*k,34.4*k,'Mar das Conchas',F(44),(190,224,240)); t(32.9*k,2.2*k,'Golfo da Tempestade',F(44),(190,224,240)); t(9.0*k,39.3*k,'Mar de Aldren',F(54),(190,224,240)); t(15.6*k,1.6*k,'Mar Pálido',F(46),(190,224,240))
s=som.filter(ImageFilter.GaussianBlur(7)); im.paste((14,16,26),(0,0),s.point(lambda v:int(v*.72))); d=ImageDraw.Draw(im)
for x,y,s_,f,c,an in T: d.text((x,y),s_,font=f,fill=c,anchor=an,stroke_width=3,stroke_fill=(28,22,26))
for x,y,s_,c in pil: f=FN(33); w=d.textlength(s_,font=f)/2+16; d.rounded_rectangle([x-w,y-21,x+w,y+21],19,fill=(26,22,32),outline=c,width=4); d.text((x,y-1),s_,font=f,fill=c,anchor='mm')
im.save('/home/claude/saida/continente_novo.png'); im.resize((1700,1411),1).save('/tmp/c3.png')
