import sys,json; sys.path.insert(0,'/home/claude/t'); import base,time
CL='paladino xama druida orc arqueiro paladina arcano sacerdotisa maga gelo feral bruxo'.split()
B=json.load(open('/tmp/B.json')); alvo=(sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else CL); out=sys.argv[1]; porta=int(sys.argv[3]) if len(sys.argv)>3 else 8811
R={}
NIV=sys.argv[4] if len(sys.argv)>4 else '3,8,14,20,30,40,50,60,70,80'
JS='''()=>{const N=['''+NIV+'''],R=[];const med=v=>{v=[...v].sort((a,b)=>a-b);return v[v.length>>1]};const K='lobo_gelo';
 const J=(L,mb,op,n)=>{const v=[];for(let i=0;i<n;i++)v.push(LUTA(L,mb,op));return{t:med(v.map(x=>x.t)),m:+(v.reduce((a,x)=>a+(x.m||x.rs>0?1:0),0)/n).toFixed(2),rec:+med(v.map(x=>x.rec)).toFixed(2),rs:+med(v.map(x=>x.rs)).toFixed(2),mp:med(v.map(x=>x.mp)),pc:med(v.map(x=>x.pc))}};
 for(const L of N)for(const tier of['c','m','t']){EQUIPA(L,tier);TALENTOS('atq');recalc();const nv=L,o={L,tier,vida:vmax(),mana:mmax(),dano:Math.round(danoBase()),f:tier==='t'?+FORCAT.toFixed(2):0};
  if(tier!=='c'){o.um=J(L,[{k:K,nv}],{},4);o.tres=J(L,[{k:K,nv},{k:K,nv},{k:K,nv}],{},4)}if(tier==='m')o.el=J(L,[{k:K,nv,el:1}],{},3);
  const D=Object.entries(B.dg).filter(([d,x])=>x.nv[1]<=L+2&&MOBS[x.ch]&&!/covil|semaurora/.test(d)).sort((a,b)=>b[1].nv[1]-a[1].nv[1])[0],F=(k,l,hard,n=4,desv=.75)=>J(L,[{k,nv:l,fim:1,q:170}],{max:500,hard,desv},n);
  if(D){const k=D[1].ch,l=Math.min(L+1,D[1].nv[1]);o.ch=F(k,l,0);if(tier!=='c')o.chd=F(k,l,1)}
  if(L===60&&tier!=='c'){o.ra=F('rdb_nyxaros',60,0,5);o.rad=F('rdb_nyxaros',60,1,5)}
  if(L===80&&tier!=='c'){for(const[a,k]of[['ra','dgb_homem'],['rb','dgb_hroth']]){o[a]=F(k,80,0,5);o[a+'d']=F(k,80,1,5)}o.rp=F('dgb_homem',80,1,5,.93)}
  if(L>=50&&tier==='t')o.wd=F(L===50?'nyxalra':L===60?'mg_urgoth':L===70?'mg_lumis':'mg_avalanche',L,0,2);
  R.push(o)}
 return{R,err:window.ERR||null}}'''
for c in alvo:
    t0=time.time(); t=base.T(c,'pradaria',dict(teste=0,lv=30),porta=porta); t.J("pausa=true"); t.J(open('/home/claude/equil/sim.js').read()); t.J("(()=>{const p=perto(M.w/2,M.h/2);P.x=p[0];P.y=p[1]})()"); r=t.J(JS); R[c]=r['R']; print(c,round(time.time()-t0),r['err'],flush=True); t.fim(); json.dump(R,open(out,'w'))
