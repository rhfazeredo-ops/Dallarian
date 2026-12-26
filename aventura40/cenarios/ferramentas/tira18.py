import sys; from PIL import Image
L=sys.argv[1:]; W=Image.new('RGBA',(14*92,len(L)*2*108),(96,130,72,255))
for i,n in enumerate(L):
    a=Image.open(n+'.png').convert('RGBA'); 
    for r,(d,qs) in enumerate(((1,list(range(4,12))+[14,16,17,22,24,25]),(3,list(range(4,12))+[14,16,17,22,24,25]))):
        for j,q in enumerate(qs): x,y=q%14*138,(d*2+q//14)*138; W.alpha_composite(a.crop((x+22,y+8,x+114,y+116)),(j*92,(i*2+r)*108))
W.resize((W.width*3//2,W.height*3//2),0).save('/tmp/t18.png')
