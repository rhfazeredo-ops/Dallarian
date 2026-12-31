import folhao,bpy,time
from extrai import malha
from cen import SE,CO
from PIL import Image
def vai(nm,L):
    vi={}; Q=[]
    for p in L:
        if p['y'] is None or (p['n'] not in __import__('os').environ['SO'].split(',') and __import__('os').environ['SO']!='*'): continue
        vi[p['n']]=vi.get(p['n'],0)+1
        if vi[p['n']]>int(__import__('os').environ.get('NV','2')): continue
        o=bpy.data.objects[p['o']]; v=malha(o); X=v[:,0]; Y=v[:,1]*SE+v[:,2]*CO; Q.append((p['o'],o,(X.min(),Y.min(),X.max(),Y.max())))
    t=time.time(); R=folhao.faz(Q); print(len(Q),'pecas',time.time()-t); print(sorted(vi.items()))
    x=y=lh=0; W=Image.new('RGBA',(3000,6000),(104,150,72,255))
    for k,(a,_,_) in sorted(R.items(),key=lambda q:-q[1][0].shape[0]):
        h,w=a.shape[:2]
        if x+w>3000: x=0; y+=lh; lh=0
        i=Image.fromarray(a); W.paste(i,(x,y),i); x+=w; lh=max(lh,h)
    W.crop((0,0,3000,y+lh)).convert('RGB').save(f'/tmp/pv_{nm}.png')
