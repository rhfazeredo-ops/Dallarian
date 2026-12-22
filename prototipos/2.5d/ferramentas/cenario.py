import sys,json
from cena3d import *
H='/tmp/rep/hex/'; import glob
G={f.split('/')[-1][:-5]:f for f in glob.glob(H+'**/gltf/**/*.gltf',recursive=True)}
# nome, escala, giro, px da célula
P=[('building_home_A_blue',5.2,0,320),('building_home_B_blue',5.2,0,320),('building_church_blue',5.6,0,416),('building_blacksmith_blue',5.4,0,352),('building_tavern_blue',5.4,0,384),('building_well_blue',4.2,0,160),('building_windmill_blue',5.6,0,448),('building_market_blue',5,0,384),
('tree_single_A',7,0,192),('tree_single_B',7,0,192),('rock_single_A',4.5,0,96),('rock_single_C',5,0,96),('rock_single_D',4.5,0,96),('fence_wood_straight',5.2,90,224),('barrel',4.5,0,64),('crate_A_big',4.5,0,64),('haybale',4.5,0,96),('trees_A_medium',6.5,0,384)]
print([n for n,*_ in P if n not in G],[g for g in G if any(k in g for k in('barrel','crate','hay','bucket','sack','tent','flag','wheel'))])
PP=32
from scipy.spatial import cKDTree
def folhas(n,a):   # tufos de folha em pixel art por cima da copa lisa
    if 'tree' not in n: return a
    rs=np.random.RandomState(4); H,W=a.shape[:2]; p=np.array([(x+rs.uniform(-6,6),y+rs.uniform(-6,6)) for y in range(0,H,8) for x in range(0,W,9)]); yy,xx=np.mgrid[:H,:W]; d,i=cKDTree(p).query(np.dstack([xx,yy]).reshape(-1,2),k=2); q=p[i[:,0]]; l=((q[:,0]-xx.ravel())+1.4*(q[:,1]-yy.ravel()))/9; b=(d[:,1]-d[:,0])<1.0
    k=np.where(b&(l<0),.8,np.select([l>.55,l>.1,l>-.5],[1.24,1.1,1.0],.88)).reshape(H,W)[...,None]; o=a.copy(); o[...,:3]=np.clip(a[...,:3]*k*np.array((1.12,1.02,.8))+np.array((8,4,0)),0,255); return o
for elev in map(int,sys.argv[1:]):
    cels={}
    for n,e,gz,px in P:
        if n not in G: continue
        sc=zera(); bpy.ops.import_scene.gltf(filepath=G[n]); r=bpy.data.objects.new('r',None); sc.collection.objects.link(r)
        for o in list(bpy.data.objects):
            if o.type=='MESH' and o.parent is None or (o.type=='EMPTY' and o!=r and o.parent is None): o.parent=r
        r.scale=(e,)*3; r.rotation_euler=(0,0,math.radians(gz)); bpy.context.view_layer.update()
        v=[o.matrix_world@Vector(c) for o in bpy.data.objects if o.type=='MESH' for c in o.bound_box]; mn=[min(q[i] for q in v) for i in range(3)]; mx=[max(q[i] for q in v) for i in range(3)]
        r.location=(-(mn[0]+mx[0])/2,-(mn[1]+mx[1])/2,-mn[2]); h=mx[2]-mn[2]; bpy.context.view_layer.update(); camera(sc,px/PP,(0,0,h/2),px,ss=3,elev=elev)
        a=contorno(folhas(n,pixel(sc,px,ss=3,idm=mat_id(),tmp=f'/tmp/c{elev}.png',linha=.7))); al=a[...,3]>0; q=np.array(Image.fromarray(a[...,:3]).quantize(56,dither=0).convert('RGB')); a=np.dstack([q,a[...,3]]); im=Image.fromarray(a); b=im.getbbox(); cels[n]=(im.crop(b),(px/2-b[0],px/2+h/2*math.cos(math.radians(elev))*PP-b[1]),(round((mx[0]-mn[0])*PP),round((mx[1]-mn[1])*PP),round(h*PP)))
    x=y=lh=0; W=Image.new('RGBA',(1400,2600)); inf={}
    for n,(im,an,dim) in sorted(cels.items(),key=lambda k:-k[1][0].height):
        if x+im.width>1400: x=0; y+=lh+2; lh=0
        W.paste(im,(x,y)); inf[n]=[x,y,im.width,im.height,round(an[0]),round(an[1]),*dim]; x+=im.width+2; lh=max(lh,im.height)
    W=W.crop((0,0,1400,y+lh)); W.save(f'cen_{elev}.png'); json.dump(inf,open(f'cen_{elev}.json','w')); print('OK',elev,W.size,inf)
