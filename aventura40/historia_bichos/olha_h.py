import sys,json,numpy as np; from PIL import Image
sys.path.insert(0,'/home/claude/hist_art'); import junta_h as J
def cor(p,n):
    c=json.load(open(p+'/cl.json')); v=J.le(p,n,0)
    if not v: return None
    a,m,ox,oy,_=v; k=J.classe(m,len(c['cl'])); a=J.limpa(a,k); C=np.array([c['cor'].get(x,(200,)*3) for x in c['cl']])[k]; o=a.copy(); o[...,:3]=np.clip(C*a[...,:3]/195.,0,255); return o,ox,oy
if __name__=='__main__':
    for b in sys.argv[1].split(','):
        L=[int(x) for x in sys.argv[2].split(',')]; z=float(sys.argv[3]); nc=int(sys.argv[4]); I=[cor('/home/claude/hist_art/q/'+b,n) for n in L]; x0=min(i[1] for i in I);y0=min(i[2] for i in I); w=int(max(i[1]+i[0].shape[1] for i in I)-x0)+6; h=int(max(i[2]+i[0].shape[0] for i in I)-y0)+6
        W=Image.new('RGB',(w*nc,h*-(-len(L)//nc)),(122,150,107))
        for j,i in enumerate(I): im=Image.fromarray(i[0]); W.paste(im,(int(j%nc*w+i[1]-x0),int(j//nc*h+i[2]-y0)),im)
        W=W.resize((int(W.width*z),int(W.height*z)),3); W.save(f'/tmp/H_{b}.png'); print(W.size)
