"""Ícones dos fragmentos e das montarias de fragmento -> img/frag_m.png (8 montarias: caco, inteira) e img/frag_s.png (skins: caco, busto)"""
import sys,re,json; import numpy as np
from PIL import Image,ImageDraw,ImageFilter
sys.path.insert(0,'/home/claude/gente'); J='/home/claude/dallarian/aventura/jogo/img/'; G='/home/claude/gente/'
def rampa(c):
    o=[]
    for f,m,a in((.5,.3,(58,40,110)),(.76,.14,(70,52,120)),(1,0,(0,0,0)),(1.17,.12,(255,240,196))): o.append([int(max(0,min(255,v*f*(1-m)+a[i]*m))) for i,v in enumerate(c)])
    o.append([int(max(0,min(255,c[i]*.5))*.7*.42+(58,40,110)[i]*.3*.42+(22,16,40)[i]*.5) for i in range(3)]); return o
CO=json.load(open(G+'cores.json')); s=open('/home/claude/mundo40/sistemas.js').read()
def var(b):
    t=s[s.index(b+":['"+b+"'"):]; t=t[len(b)+3:]; i=t.index(','); d=0; j=i+1
    while True:
        d+=t[j] in'[{'; d-=t[j] in']}'
        if d<0: break
        j+=1
    return json.loads('['+re.sub(r'(\w+):',r'"\1":',t[i+1:j])+']')
def troca(b,c):
    a=np.array(Image.open(G+b+'.png').convert('RGBA')); o=a.copy()
    for m in c or {}:
        for x,y in zip(rampa(CO[b][m]),rampa(c[m])): o[(np.abs(a[...,:3].astype(int)-x).max(-1)<=1)&(a[...,3]>0),:3]=y
    return Image.fromarray(o)
fr=Image.open(J+'raposa_saber.png').convert('RGBA').resize((96,96),0); B_=8; _f=np.array(fr); _g=(_f[...,1].astype(int)>_f[...,0]+4); _g[4:]=False; _f[_g,:3]=(232,184,64); fr=Image.fromarray(_f)   # sobra verde da moldura
def fundo(c):
    f=Image.new('RGBA',(96,96),tuple(int(v*.22) for v in c)+(255,)); d=ImageDraw.Draw(f); d.ellipse([10,10,86,86],fill=tuple(int(v*.42) for v in c)+(255,)); d.ellipse([22,22,74,74],fill=tuple(int(v*.62) for v in c)+(255,)); return f
def moldura(im): m=Image.new('L',(96,96),0); ImageDraw.Draw(m).rectangle([B_,B_,95-B_,95-B_],fill=255); return Image.composite(im,fr,m)
PT=[(30,14),(58,10),(76,30),(66,52),(80,70),(52,86),(36,70),(16,62),(26,40)]
def caco(im,c):   # pedaço quebrado da figura, com borda clara e faísca
    f=fundo([int(v*.7) for v in c]); m=Image.new('L',(96,96),0); ImageDraw.Draw(m).polygon(PT,fill=255); g=Image.new('RGBA',(96,96)); d=ImageDraw.Draw(g); d.polygon(PT,fill=tuple(c)+(255,)); f.alpha_composite(g.filter(ImageFilter.GaussianBlur(6))); base=fundo(c); base.alpha_composite(im); f.paste(base,(0,0),m); d=ImageDraw.Draw(f); d.line(PT+[PT[0]],fill=(255,244,206,255),width=3); d.line([(30,14),(44,40),(36,70)],fill=(255,244,206,150),width=1); d.line([(44,40),(66,52)],fill=(255,244,206,150),width=1)
    for x,y in((80,18),(16,78)): d.rectangle([x-1,y-5,x+1,y+5],fill=(255,250,220,255)); d.rectangle([x-5,y-1,x+5,y+1],fill=(255,250,220,255))
    f.putalpha(255); return moldura(f)
W=Image.new('RGBA',(96*16,96)); k=0
for b in():   # montarias: hoje os ícones delas vêm de icones_montaria.py
    for c in var(b):
        c=c or {}; im=troca(b,c); d_=1 if b=='varano' else 2; a=im.crop((6*200,d_*200,1400,d_*200+200)); a=a.crop(a.getbbox())
        if b=='varano': a=a.crop((a.width-86,0,a.width,a.height))   # cabeça, leque e sela
        z=min(80/a.width,80/a.height,1); a=a.resize((round(a.width*z),round(a.height*z)),0 if z==1 else Image.LANCZOS); T=Image.new('RGBA',(96,96)); T.alpha_composite(a,((96-a.width)//2,(96-a.height)//2)); cor=c.get('brilho') or c.get('pelo') or CO[b]['pelo']; cor=[int(v*.55+90*.45) for v in cor] if b=='varano' else cor
        full=fundo(cor); full.alpha_composite(T); W.paste(caco(T,cor),(k*96,0)); W.paste(moldura(full),(k*96+96,0)); k+=2
S=Image.new('RGBA',(96*72,96))
for i,(n,c) in enumerate((('orc_ossos',(200,120,70)),('bruxo_negro',(150,90,210)),('xama_rino',(110,170,190)),('druida_lua',(200,170,60)),('druida_bosque',(70,170,90)),('gelo_lua',(150,130,230)),('gelo_neve',(90,130,210)),('gelo_cristal',(70,180,230)),('feral_lobo',(130,120,200)),('feral_urso',(190,120,60)),('arqueiro_fenix',(220,80,50)),('arqueiro_branco',(210,170,80)),('paladino_tita',(230,170,40)),('arcano_sangue',(200,60,70)),('orc_carmesim',(200,60,50)),('paladina_fenix',(230,170,40)),('paladino_rei',(240, 180, 50)),('paladino_barbaro',(200, 170, 120)),('xama_lobo',(120, 160, 100)),('orc_lava',(230, 100, 40)),('paladina_aurora',(230, 60, 120)),('paladina_eclipse',(150, 80, 220)),('arcano_eclipse',(100, 70, 200)),('arcano_dragao',(220, 160, 50)),('sacerdotisa_rubi',(200, 50, 60)),('sacerdotisa_cristal',(240, 110, 200)),('sacerdotisa_peregrina',(230, 190, 90)),('maga_rubra',(220, 60, 40)),('maga_vinho',(150, 70, 200)),('gelo_coruja',(110, 120, 230)),('feral_pantera',(60, 180, 190)),('feral_gelo',(80, 180, 240)),('bruxo_lobo',(200, 180, 150)),('paladino_cruz',(225,165,45)),('paladina_cruz',(200,45,60)),('sacerdotisa_coroa',(130,205,195)))):
    a=Image.open(J+'ui/'+n+'_busto.png').convert('RGBA').resize((92,92),Image.LANCZOS); T=Image.new('RGBA',(96,96)); T.alpha_composite(a,(2,4)); f=fundo(c); f.alpha_composite(T); S.paste(caco(T,c),(i*192,0)); S.paste(moldura(f),(i*192+96,0))
S.save(J+'frag_s.png'); V=Image.new('RGB',(96*17,200),(60,50,70)); V.paste(S.crop((96*38,0,96*55,96)),(0,0)); V.paste(S.crop((96*55,0,96*72,96)),(0,100)); V.save('/tmp/x.png')
