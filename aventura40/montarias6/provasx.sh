#!/bin/bash
# provas finais: provasx.sh cervo|lagarto|raptor
cd /home/claude/mont6; B=$1; case $B in cervo) V=CER; G="cervo_aurora cervo_selvagem"; T="cervo_musgo cervo_aurora cervo_brasa cervo_lua cervo_crepusculo cervo_selvagem";; lagarto) V=LAG; G="varano_safira varano_areia"; T="varano_areia varano_folha varano_rubro varano_safira";; raptor) V=RAP6; G="raptor_rubro raptor_selva"; T="raptor_roxo raptor_rubro raptor_mar raptor_selva";; esac
for k in $G; do env $V=$k timeout 1500 python3 provasx.py $B t 30 >/dev/null 2>/tmp/px_$k.err; echo "t $k"; done
for k in $T; do env $V=$k timeout 900 python3 provasx.py $B lados 30 >/dev/null 2>/tmp/px_$k.err; echo "lados $k"; done
python3 - $B $G -- $T <<'P'
import sys; from PIL import Image,ImageDraw
a=sys.argv[1:]; B=dict(cervo='cervo',lagarto='varano',raptor='raptor')[a[0]]; i=a.index('--'); G,T=a[1:i],a[i+1:]
for q,n in(('v','vistas'),('g','galope')):
    I=[Image.open(f'/tmp/m6x_{q}_{k}.png') for k in G]; W=Image.new('RGB',(I[0].width,sum(x.height for x in I)+10)); y=0
    for x in I: W.paste(x,(0,y)); y+=x.height+10
    W.save(f'/tmp/m6_{B}_{n}.png')
w,h=1200,467; W=Image.new('RGB',(w*2,h*((len(T)+1)//2)),(122,150,107)); D=ImageDraw.Draw(W)
for i,k in enumerate(T): W.paste(Image.open(f'/tmp/m6x_l_{k}.png').resize((w,h),1),((i%2)*w,(i//2)*h)); D.text(((i%2)*w+12,(i//2)*h+8),k,fill=(20,24,18),font_size=26)
W.save(f'/tmp/m6_{B}.png'); print('PRONTO',B)
P
