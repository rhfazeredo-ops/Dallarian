import json,sys
R={}; [R.update(json.load(open(f))) for f in sys.argv[1].split(',')]
N=sorted({o['L'] for c in R for o in R[c]})
def tab(tit,T,k):
    L=[n for n in N if any(k in o for c in R for o in R[c] if o['L']==n and o['tier']==T)]
    if not L: return
    print('##',tit,T); print(' '*12+''.join(f'{n:>15}' for n in L)); S={n:[] for n in L}
    for c in R:
        d={o['L']:o for o in R[c] if o['tier']==T}; l=f'{c:12}'
        for n in L:
            z=d.get(n,{}).get(k)
            if z: S[n].append(z['t'] if z['m']<1 else z['t']/max(.05,1-z['rs'])); l+=f"{str(z['t'])+'/'+str(z['rec'])+('p'+str(z['pc']) if z['pc'] else '')+('+'+format(z['m'],'.2g') if z['m'] else ''):>15}"
            else: l+=' '*15
        print(l)
    print('media t'.ljust(12)+''.join(f"{sum(S[n])/max(1,len(S[n])):>15.1f}" for n in L))
q=sys.argv[2].split(',') if len(sys.argv)>2 else ['um','tres','el','ch','chd','ra','rad','rb','rbd','rc','rcd','rp','wd']
for k in q:
    for T in(['m','t'] if k not in('um','el') else ['m']): tab(k,T,k)
c=next(iter(R)); print([(o['L'],o['tier'],o['vida'],o['dano'],o['f']) for o in R[c]])
