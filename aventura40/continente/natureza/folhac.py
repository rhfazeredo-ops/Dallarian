import sys,json; from PIL import Image
J=json.load(open('qc/pecas.json')); N=sys.argv[2:] or list(J); W=2600; x=y=20; al=0; im=Image.new('RGB',(W,9000),(112,146,74))
for n in N:
    o=J[n]['o']; s=J[n]['s']; a=Image.open(f'qc/{n}.png').convert('RGBA'); b=Image.open(f'qc/{n}_s.png').convert('RGBA'); b=b.resize((int(b.width*2.5),int(b.height*2.5)),1); L=max(o[2],s[2]*2.5); T=max(o[3],s[3]*2.5); w=int(L+max(o[0]-o[2],b.width-s[2]*2.5)); h=int(T+max(o[1]-o[3],b.height-s[3]*2.5))
    if x+w>W: x=20; y+=al+16; al=0
    im.paste(b,(int(x+L-s[2]*2.5),int(y+T-s[3]*2.5)),b); im.paste(a,(int(x+L-o[2]),int(y+T-o[3])),a); x+=w+16; al=max(al,h)
im.crop((0,0,W,y+al+20)).save(sys.argv[1])
