import json, numpy as np
from PIL import Image
from slice import cut
import sys; sys.path.insert(0,'/home/claude/pal/city/assets'); from cortar import cortar
MAP = {
 'd99d7404': ['mirena','tobias','brann','elena','yorik','nilo','doran','sigrid','garrik','lysa','thorvald','hilda'],
 'b86b3236': ['bento','ivo','rosa','kael','marisa','ysolda','orivaldo','kaya','tavi','maeva','corvin','iko'],
 '98cbdde9': ['sahir','ormund','jamal','nadira','nyssa','varek','cassiano','cid_d1','cid_d2','cid_h1','cid_h2','cid_h3'],
 '67f8eded': ['thrakka','uzra','moktal','borga','grok','cid_g1','cid_g2','cid_g3','cid_s2','cid_s3','cid_h4','cid_h5','caelan'],
 '3389f6ca': [None]*12+['cid_h6'],
 'sold_h': ['gd_h1','gd_h2','gd_h3','gd_h4'],
 'sold_e': ['gd_e1','gd_e2','gd_e3','gd_e4'],
 '5b2d31ee': ['aelyra','thalion','lirien','selene','cid_l1','cid_l2','velanis','faelan','sylvaris','lorien','ithren','cid_s1'],
 # Sanvari (elfos de Valsanthar) feitos pelo dono, dez/2026
 'elfos2': ['tarel','saelis','sylvaris','cid_s4','cid_s5','cid_s6','ithren','lorien'],
 'elfos3': ['cid_s1','cid_s2','cid_s3','cid_s7','cid_s8','cid_s9','cid_s10','cid_s11','cid_s12','cid_s13','cid_s14','cid_s15'],
 # humanos novos do dono (dez/2026): vendedores/NPCs de função e povo
 'humanos_funcao': ['elena','garrik','yorik','brann','nilo','hilda','orivaldo','cid_h25','bento','cid_h26','cassiano','nyssa'],
 'humanos_povo1': ['tobias','cid_h1','cid_h2','cid_h3','cid_h4','cid_h5','cid_h6','cid_h7','cid_h8','cid_h9','cid_h10','cid_h11'],
 'humanos_povo2': ['cid_h12','cid_h13','cid_h14','cid_h15','cid_h16','cid_h17','cid_h18','cid_h19','cid_h20','cid_h21','cid_h22','cid_h23'],
}
# NPCs que usam o sprite de outro (só sprites novos do dono)
ALIAS = {'dgn_gaspar': 'yorik', 'dgn_lyra': 'cid_h12', 'dgn_odo': 'cid_h3', 'dgn_celina': 'hilda', 'dgn_bjorn': 'cid_h10', 'dgn_kael': 'brann', 'dgn_nerissa': 'cid_h8', 'dgn_mirto': 'elena', 'dgn_zafira': 'jamal', 'dgn_lumen': 'cid_s9', 'dgn_anselmo': 'cid_h14', 'dgn_tora': 'gd_h2', 'barto': 'cid_h10', 'faelwen': 'cid_s9', 'ilse': 'cid_h12', 'durn': 'cid_d1', 'zahir': 'jamal', 'silas': 'cid_h14', 'morwen': 'cid_l1', 'nema': 'cid_l2', 'odilon': 'tobias', 'rosalva': 'hilda', 'tonho': 'brann', 'lia': 'elena', 'zeca': 'nilo', 'dimas': 'yorik', 'juvencio': 'bento', 'iara': 'gd_h2', 'nara': 'cid_h8', 'bia': 'garrik', 'liriel': 'ithren', 'elowen': 'lorien', 'thalor': 'sylvaris', 'nym': 'saelis', 'sael': 'cid_s6', 'vaela': 'gd_e2', 'kaelis': 'gd_e3', 'orien': 'cid_s7', 'ilya': 'tarel', 'rolan': 'cid_h25', 'mirena': 'gd_h1', 'kaya': 'gd_h2', 'varek': 'gd_h3', 'faelan': 'gd_e1', 'velanis': 'cid_s5', 'caelan': 'tarel',
         'lysa': 'garrik', 'thorvald': 'garrik', 'corvin': 'garrik', 'nadira': 'garrik', 'kael': 'yorik', 'sigrid': 'yorik', 'ysolda': 'brann',
         'tavi': 'nilo', 'sahir': 'nilo', 'ivo': 'nilo', 'rosa': 'nilo', 'maeva': 'hilda', 'jamal': 'bento', 'ormund': 'orivaldo', 'doran': 'orivaldo', 'iko': 'cassiano', 'marisa': 'cid_h26'}
FS = {'elfos2': .134, 'elfos3': .2, 'humanos_funcao': .15, 'humanos_povo1': .165, 'humanos_povo2': .165}   # escala por folha: o corpo tem de ficar do tamanho do herói
INK=(26,20,38); F=0.142; CELL=96
# dez/2026 (dono): humanos e elfos do tamanho exato do herói (corpo ~30 px); só os Rakk (orcs) e os soldados ficam maiores
MENOR = .64
GRANDES = {'67f8eded', 'sold_h', 'sold_e'}
def shrink(sp,F=F):
    w,h=sp.size; nw,nh=max(1,round(w*F)),max(1,round(h*F))
    a=np.array(sp).astype(float); al=a[...,3:]/255
    pre=Image.fromarray((a[...,:3]*al).astype(np.uint8)).resize((nw,nh),Image.BOX)
    sa=np.array(Image.fromarray((al[...,0]*255).astype(np.uint8)).resize((nw,nh),Image.BOX)).astype(float)/255
    rgb=np.array(pre).astype(float)/np.maximum(sa[...,None],1e-3)
    op=sa>.5
    img=Image.fromarray(np.clip(rgb,0,255).astype(np.uint8),'RGB')
    q=img.quantize(colors=40,method=Image.Quantize.MEDIANCUT).convert('RGB')
    out=np.zeros((nh,nw,4),np.uint8); qa=np.array(q); out[op,:3]=qa[op]; out[op,3]=255
    # crisp 1px outline on the silhouette
    pad=np.pad(op,1); nb=pad[:-2,1:-1]|pad[2:,1:-1]|pad[1:-1,:-2]|pad[1:-1,2:]
    edge=(~op)&nb; out[edge,:3]=INK; out[edge,3]=255
    return Image.fromarray(out,'RGBA')
def sh(c,k): return tuple(max(0,min(255,int(v*k))) for v in c)
def legs_info(sp):
    a=np.array(sp); op=a[...,3]>0; h,w=op.shape
    cx=w//2; band=slice(max(0,cx-int(w*.18)),cx+int(w*.18))
    rows=np.where(op[:,band].any(1))[0]; by=rows.max()
    px=a[max(0,by-int(h*.16)):by-1,band][...,:3].reshape(-1,3); al=a[max(0,by-int(h*.16)):by-1,band][...,3].reshape(-1)
    px=px[al>0]; lum=px.sum(1); px=px[(lum>110)]
    if len(px)==0: pants=(80,60,44)
    else:
        cols,counts=np.unique((px//16)*16+8,axis=0,return_counts=True); pants=tuple(int(v) for v in cols[counts.argmax()])
    pants=sh(pants,.95); boots=tuple(int(.55*a+.45*b) for a,b in zip(sh(pants,.45),(64,44,32)))
    return by,pants,boots
def leg(d,x,top,L,pants,boots,k=1):
    if k<1: return leg_p(d,x,top,L,pants,boots)
    # perna de vista de cima: calça arredondada com dobra do joelho + bota oval com bico, contorno e luz (nada de palito)
    hi,lo=sh(pants,1.22),sh(pants,.68); bh,bl=sh(boots,1.55),sh(boots,.7)
    d.rounded_rectangle([x-4,top-1,x+4,top+L+1],3,fill=INK)              # contorno da calça
    d.rounded_rectangle([x-3,top,x+3,top+L],2,fill=pants)
    d.line([(x-2,top+1),(x-2,top+L-2)],fill=hi); d.line([(x+2,top+1),(x+2,top+L-1)],fill=lo)
    if L>6: d.line([(x-1,top+L//2),(x+1,top+L//2)],fill=lo)               # dobra do joelho
    by=top+L-2
    d.ellipse([x-5,by-1,x+5,by+8],fill=INK)                                # bota (contorno)
    d.ellipse([x-4,by,x+4,by+7],fill=boots)
    d.line([(x-3,by+2),(x-3,by+4)],fill=bh); d.point((x-2,by+1),fill=bh)  # brilho do couro
    d.line([(x-2,by+6),(x+2,by+6)],fill=bl)                                # sola
def leg_p(d,x,top,L,pants,boots):
    # perna menor para os NPCs do tamanho do herói
    hi,lo=sh(pants,1.22),sh(pants,.68); bh,bl=sh(boots,1.55),sh(boots,.7)
    d.rounded_rectangle([x-3,top-1,x+3,top+L+1],2,fill=INK)
    d.rectangle([x-2,top,x+2,top+L],fill=pants); d.line([(x-1,top+1),(x-1,top+L-1)],fill=hi)
    by=top+L-1
    d.ellipse([x-4,by-1,x+4,by+6],fill=INK); d.ellipse([x-3,by,x+3,by+5],fill=boots)
    d.point((x-2,by+1),fill=bh); d.line([(x-1,by+4),(x+1,by+4)],fill=bl)
from PIL import ImageDraw
def frame(sp,info,wk=None,f=0):
    by,pants,boots=info; w,h=sp.size
    c=Image.new('RGBA',(CELL,CELL)); d=ImageDraw.Draw(c)
    ox=CELL//2-w//2; oy=58-by
    s=[0,1,0,-1][wk] if wk is not None else 0
    bob=(1 if (wk is not None and wk%2==1) else 0)+(1 if f else 0)
    gap=4 if w>36 else 3
    gap=5 if w>36 else 4
    k=1 if w>36 else .7
    if k<1: gap=3
    if wk is not None:                                                     # parado = igual ao herói, sem pernas; andando = pernas aparecem
        for sd,ext in ((-1,(4 if k==1 else 3)*s),(1,-(4 if k==1 else 3)*s)):   # passo: um pé à frente, o outro recolhe
            leg(d,CELL//2+sd*gap,oy+by-(6 if k==1 else 4),(8 if k==1 else 6)+ext,pants,boots,k)
    sway=[0,1,0,-1][wk] if wk is not None else 0                           # o corpo balança de leve com o passo
    c.alpha_composite(sp,(ox+(sway if wk is not None and wk%2==1 else 0),oy+bob))
    return c
if __name__=='__main__':
    spr={}
    for f,ids in MAP.items():
        for i,s in zip(ids,(cortar(f+'.png',gap=12) if f.startswith('humanos') else cut(f+'.png'))[:len(ids)]):
            if i: spr[i]=shrink(s,FS.get(f,F)*(1 if f in GRANDES else MENOR))
    for a in ALIAS: spr.pop(a, None)   # o sprite antigo sai; o NPC usa o sprite novo do alias
    print(len(spr))
    order=json.load(open('../px_order.json')) if False else None
    ids=list(spr); PER=6
    BW,BH=CELL*6,CELL*4; rows=(len(ids)+PER-1)//PER
    sheet=Image.new('RGBA',(BW*PER,BH*rows))
    ROTA={'down':0,'left':-90,'right':90,'up':180}
    for k,i in enumerate(ids):
        info=legs_info(spr[i]); ox,oy=(k%PER)*BW,(k//PER)*BH
        for r,dn in enumerate(['down','left','right','up']):
            fr=[frame(spr[i],info,None,0),frame(spr[i],info,None,1)]+[frame(spr[i],info,w) for w in range(4)]
            for cidx,im in enumerate(fr):
                sheet.alpha_composite(im.rotate(ROTA[dn],resample=Image.NEAREST) if ROTA[dn] else im,(ox+cidx*CELL,oy+r*CELL))
    sheet.save('../dist/img/npcs.png',optimize=True)
    idx={i:k for k,i in enumerate(ids)}
    for a,b in ALIAS.items():
        if b in idx: idx[a]=idx[b]
    open('../dist/npcsheet.js','w').write('window.NPC_SHEET = '+json.dumps({'cell':CELL,'per':PER,'ids':idx})+';\n')
    # preview
    pv=Image.new('RGBA',(CELL*12,CELL*2),(96,120,72,255))
    for j,i in enumerate([x for x in ['elena','brann','hilda','nilo','orivaldo','thrakka','moktal','grok','sylvaris','lorien','aelyra','tarel'] if x in ids]):
        k=ids.index(i); ox,oy=(k%PER)*BW,(k//PER)*BH
        pv.alpha_composite(sheet.crop((ox,oy,ox+CELL,oy+CELL)),(j*CELL,0)); pv.alpha_composite(sheet.crop((ox+3*CELL,oy+2*CELL,ox+4*CELL,oy+3*CELL)),(j*CELL,CELL))
    pv.alpha_composite(Image.open('../dist/img/paladino_idle.png').crop((16,16,112,112)),(0,CELL)) if False else None
    pv.resize((pv.width*2,pv.height*2),Image.NEAREST).save('/tmp/gptnpc.png')
    print(sheet.size)
