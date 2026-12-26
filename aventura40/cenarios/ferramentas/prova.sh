# bash prova.sh a b c -> poses de prova lado a lado em /tmp/prova.png (2 por vez)
echo $@ | tr ' ' '\n' | xargs -P2 -I{} sh -c 'HEROI={} python3 folha.py t > /tmp/l_{} 2>&1; grep -q "^OK" /tmp/l_{} || { echo FALHOU {}; grep -v "^Info\|^$" /tmp/l_{} | tail -4; }'
python3 - $@ <<'P'
import sys; from PIL import Image
L=sys.argv[1:]; Q=(0,1,3,4,6,7,9,13); W=Image.new('RGB',(8*300,330*len(L)),(96,130,72))
for i,n in enumerate(L):
    try:
        a=Image.open(f'/tmp/f_{n}_t.png').convert('RGB')
        for j,k in enumerate(Q): x,y=k%4*460,k//4*460; W.paste(a.crop((x+80,y+40,x+380,y+370)),(j*300,i*330))
    except Exception as e: print(e)
W.save('/tmp/prova.png')
P
