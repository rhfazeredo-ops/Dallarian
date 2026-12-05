# Lê modelos .vxm do VoxEdit (Sandbox) e salva voxels + paleta + pivô em JSON. Formato baseado no leitor do vengi (MIT).
import struct,sys,json,os
def ler(path):
    b=open(path,'rb').read();p=0
    def u8():
        nonlocal p;v=b[p];p+=1;return v
    def u32():
        nonlocal p;v=struct.unpack_from('<I',b,p)[0];p+=4;return v
    def f32():
        nonlocal p;v=struct.unpack_from('<f',b,p)[0];p+=4;return v
    def sz():
        nonlocal p;e=b.index(0,p);s=b[p:e].decode('latin1');p=e+1;return s
    assert b[:3]==b'VXM';c=chr(b[3]);p=4
    ver=ord(c)-48 if c.isdigit() else 10+ord(c)-65
    size=(0,0,0);piv=[.5,0,.5]
    if ver>=6:size=(u32(),u32(),u32())
    if ver>=5:
        piv=[f32(),f32(),f32()]
        if ver<=10:piv[0]=1-piv[0]
    if ver>=9:
        if u8():
            vals=[u32() for _ in range(7)];sw=sh=0
            if ver>=10:sw,sh=u32(),u32()
            else:
                n=vals[6];sx,sy,sz_,ex,ey,ez=vals[:6]
                sw,sh={0:(ez-sz_,ey-sy),1:(ez-sz_,ey-sy),2:(ex-sx,ez-sz_),3:(ex-sx,ez-sz_)}.get(n,(ex-sx,ey-sy))
            p+=sw*sh
    if 8<=ver<=12:p+=16
    lods=1
    if 7<=ver<=12:lods=u32()
    for _ in range(lods):
        u32();u32()
        if ver>=11:n=u32();p+=n
        else:
            for t in range(u32()):
                sz()
                if ver>=6:n=u32();p+=n
        for i in range(6):q=u32();p+=q*4*20
    if ver<=5:size=(u32(),u32(),u32())
    if ver>=11:
        p+=256*4*2;ch=u8()
        for i in range(ch):sz();p+=2
    nm=u8();pal=[]
    for i in range(nm):
        bl,g,r,a=u8(),u8(),u8(),u8()
        if ver>3:u8()
        pal.append('#%02x%02x%02x'%(r,g,b_) if False else '#%02x%02x%02x'%(r,g,bl))
    models=1
    if ver>=12:models=u8()
    out=[]
    for m in range(models):
        if ver>=12:nome=sz();u8()
        idx=0;vox=[]
        while True:
            L=u8()
            if L==0:break
            mi=u8()
            if mi==255 or mi>=nm:idx+=L;continue
            for i in range(idx,idx+L):
                x=i//(size[1]*size[2]);y=(i//size[2])%size[1];z=i%size[2]
                vox.append([size[0]-x-1,y,z,mi])
            idx+=L
        out.append(vox)
    return {'ver':ver,'size':size,'pivo':piv,'pal':pal,'vox':out[0] if out else []}
if __name__=='__main__':
    d=sys.argv[1];res={}
    for f in sys.argv[2:]:
        r=ler(os.path.join(d,f+'.vxm'));res[f]=r;print(f,r['ver'],r['size'],[round(v,2) for v in r['pivo']],len(r['pal']),len(r['vox']))
    json.dump(res,open('/tmp/vox_parts.json','w'))
