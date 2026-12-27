import json,sys,numpy as np
FIXO={'casa','taverna','moinho','fonte','guarda','castelo','torrao','entrada','muro','murov','estandarte','loja','ferraria','capela','porta_dg','templo','anjo','ponte','poco','altar','palafita','bote','banca','trigo','cerca','canteiro','mesa','piramide','celeiro','navio','farol','catedral','torre','cabana'}
def obst(n,O='',lim=1.1):
    j=json.load(open(O+n+'.json')); d=np.load(f'estr/{n}.npy'); o=[]
    for i,p in enumerate(j['pecas']):
        k=p[7] if len(p)>7 else '?'
        if k in FIXO: continue
        y=int(min(p[6]-6,j['h']-9)//8); xs=[p[2]+p[4]*f for f in((.4,.5,.6) if k=='arv' else (.2,.5,.8))]; m=min(d[y,int(min(max(x,0),j['w']-9)//8)] for x in xs)
        if m<lim: o.append((i,k,round(float(m),2),p[2:7]))
    return j,o
if __name__=='__main__':
    for n in sys.argv[1:]: print(n,obst(n)[1])
