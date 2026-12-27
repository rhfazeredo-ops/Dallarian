import json,glob,numpy as np,sys
from scipy import ndimage as nd
for f in sorted(glob.glob('okg_dg_*')):
    n=f[4:]; j=json.load(open(n+'.json')); A=np.array(list(j['mask'])).reshape(-1,j['gw'])=='1'; L,_=nd.label(A); i=j['inicio']; k=L[i[1]//8,i[0]//8]; r=[]
    for x,y,w,h in j['salas']: r.append(round(float((L[max(0,(y-h//2)//8):(y+h//2)//8,max(0,(x-w//2)//8):(x+w//2)//8]==k).mean()),2))
    print(n,j['w'],j['h'],r)
