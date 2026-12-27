import sys,json; sys.path.insert(0,'/home/claude/t'); import base,time
out,al,porta=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]); R={}
JS='''()=>{const L=50,D='rdb_nyxaros';EQUIPA(L,'m');const T=(n=2,s=60,k=1)=>{let d=0,r=0;for(let i=0;i<n;i++){const mb=[];for(let j=0;j<k;j++)mb.push({k:'dgb_santuario',nv:L,q:130});MUDO=1;const x=LUTA(L,mb,{max:s,poc:0});d+=x.dps;r+=x.rec}return[d/n,r/n]};
 const n0=nasce;let MUDO=0;window.nasce=m=>{const o=n0(m);if(MUDO){o.mhp=o.hp=1e8;}return o};const v0=window.vmax;
 S.lv=L;TALENTOS('atq');const base=T(4),base3=T(3,60,3),h=[];const sb=window.sabe_;
 for(let i=0;i<7;i++){SEM=i;const a=T(2),b=T(2,60,3);h.push([HAB[i].n,+(1-a[0]/base[0]).toFixed(3),+(1-b[0]/base3[0]).toFixed(3),+(a[1]-base[1]).toFixed(2)])}SEM=-1;
 S.tal={};const z=T(4),z3=T(3,60,3),t=[];for(const A of TAL)for(const o of A.L){S.tal={};if(o.r)S.tal[o.r]=TALI[o.r].m;let r0=z,r3=z3;if(o.r){r0=T(3);r3=T(2,60,3)}S.tal[o.id]=o.m;recalc();const a=T(3),b=T(2,60,3);t.push([o.id,o.n,o.m,+(a[0]/r0[0]-1).toFixed(3),+(b[0]/r3[0]-1).toFixed(3),+(a[1]-r0[1]).toFixed(2)])}
 return{base,base3,h,t,err:window.ERR||null}}'''
for c in al:
    t=base.T(c,'pradaria',dict(teste=0,lv=50),porta=porta); t.J("pausa=true;window.SEM=-1")
    sm=open('/home/claude/equil/sim.js').read().replace("sab=i=>sabe(i)&&","sab=i=>i!==window.SEM&&sabe(i)&&").replace("if(P.st==='cai'||P.hp<=0){morreu=1;break}","P.hp=Math.max(P.hp,vmax()*.5);if(P.st==='cai')P.st='idle';")
    t.J(sm); t.J("(()=>{const p=perto(M.w/2,M.h/2);P.x=p[0];P.y=p[1]})()"); R[c]=t.J(JS); print(c,R[c]['err'],flush=True); t.fim(); json.dump(R,open(out,'w'))
