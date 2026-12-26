# parte 5: golpes, cadeia da história e chefes (python3 testa_parte5.py golpes|historia|chefes)
import subprocess,time,sys
from playwright.sync_api import sync_playwright
Q=sys.argv[1]; PT={'golpes':8871,'historia':8872,'chefes':8873}[Q]
sv=subprocess.Popen(['python3','-m','http.server',str(PT),'-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=1,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url[-60:])); W=pg.wait_for_timeout
    pg.goto(f'http://localhost:{PT}/index.html'); pg.evaluate("localStorage.pa40_save_paladino=JSON.stringify({lv:80,mapa:'velmor',q:{}});localStorage.pa40_save=JSON.stringify({lv:80,mapa:'velmor',q:{}});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); W(700); pg.tap('#jg'); W(7000); J=pg.frames[-1].evaluate; k=0
    PASSA="window.PASSA=s=>{for(let i=0;i<Math.round(s*60);i++){P.hp=vmax();P.inv=9;upd(1/60)}des()};pausa=true;0"
    ATE="window.ATE=k=>{S.q={};for(const q of MISS)if(q.p||/^dg_(urso|oficina|ninho|cripta|portao)$/.test(q.id)){S.q[q.id]={s:'d'};if(q.id===k)break}};0"
    if Q=='golpes':
      for mp,L in(('joelhos',['mg_penitente','mg_cavalosem','mg_joelhado']),('tronob',['mg_corista','mg_espadas','mg_titan','mg_avalanche']),('dg_portao',['mg_muralha','mg_besteira','mg_mastim'])):
        J(f"vai('{mp}');0"); W(5000); J(PASSA)
        for m in L:
          for t in range(J(f"MAG['{m}'].length")):
            r=J(f"(()=>{{const m=(window.TD&&TD.id===id?TD.L:MB).find(m=>m.k==='{m}');if(!m)return'SEM {m}';if(!window.TD||TD.id!==id)window.TD={{id,L:MB}};MB=[m];[P.x,P.y]=perto(M.w*.42,M.h*.6);[m.x,m.y]=perto(P.x-120,P.y-20);m.ox=m.x;m.oy=m.y;m.hp=m.mhp;m.st='caca';m.H=null;m.pz=99;chLimpa();m.ns={t}-1;chLanca(m);const n=m.H&&m.H.g&&m.H.g.n;PASSA((m.H?m.H.d:1)*.9);return m.B.n+' {t} '+(m.H?JSON.stringify(Object.keys(m.H)).slice(0,60):'')}})()"); print(r)
            pg.screenshot(path=f'/tmp/g5_{k}.png'); k+=1; J("PASSA(3);MB=TD.L;0")
    if Q=='historia':
      print(J(ATE),'cadeia',J("""(()=>{const o=[];S.q={};for(const q of MISS)if(q.p&&!/^mg_/.test(q.id))S.q[q.id]={s:'d'};let n=0,u='';const R=/^dg_(urso|oficina|ninho|cripta|portao)$/;for(let g=0;g<150;g++){const q=MISS.find(q=>(q.p&&/^mg_/.test(q.id)||R.test(q.id))&&!S.q[q.id]&&(!q.rq||S.q[q.rq]));if(!q)break;for(const k of[q.de,q.para])if(!presente(k))o.push(q.id+' '+k);const c=[...(q.ci||[]),...(q.cf||[])].map(x=>x[0]).filter(x=>x&&x!=='H'&&!GENTE[x]&&x!=='mg_v');if(c.length)o.push(q.id+' fala '+c);S.q[q.id]={s:'d'};n++;u=q.id}return[n,u,o]})()"""))
      print('secundarias',J("(()=>{const o=[];for(const q of MISS.filter(q=>/^mg_s/.test(q.id))){ATE('mg_80');for(const k of[q.de,q.para])if(!presente(k))o.push(q.id+' fim '+k)}return o})()"))
      for m,k in(('joelhos','mg_60'),('joelhos','mg_64'),('joelhos','dg_portao'),('tronob','mg_70'),('tronob','mg_78')): J(f"ATE('{k}');vai('{m}');0"); W(5000); print(m,k,J("NP.filter(n=>/mgn_/.test(n.k)).map(n=>n.k+' '+(n.x/M.w).toFixed(2)+','+(n.y/M.h).toFixed(2)+(livre(n.x,n.y)?'':' PRESO'))"))
      # alcance: todo ponto de missão e NPC é alcançável da entrada?
      for m in('joelhos','tronob','dg_portao'):
        J(f"ATE('mg_80');vai('{m}');0"); W(5000); print(m,J("""(()=>{const g=M.g,w=M.gw,k=M.mask,v=new Uint8Array(k.length),s=[(P.y/g|0)*w+(P.x/g|0)];v[s[0]]=1;while(s.length){const i=s.pop();for(const d of[1,-1,w,-w]){const j=i+d;if(j>=0&&j<k.length&&!v[j]&&k[j]==='1'){v[j]=1;s.push(j)}}}const ok=(x,y)=>{const[a,b]=perto(x,y);return!!v[(b/g|0)*w+(a/g|0)]},o=[];NP.forEach(n=>{if(n.k&&/mgn/.test(n.k)&&!ok(n.x,n.y+14))o.push(n.k)});for(const q of MISS)if(q.o.m===id){(q.o.pt||[]).forEach(p=>ok(p[0]*M.w,p[1]*M.h)||o.push(q.id+' ponto'));q.o.p&&!ok(q.o.p[0]*M.w,q.o.p[1]*M.h)&&o.push(q.id+' p')}MB.forEach(m=>ok(m.x,m.y)||o.push(m.k));return[o,MB.length,PDG.map(p=>[p.d,ok(p.x,p.y+20)]),(M.saidas||[]).map(s=>s.para+' '+ok((s.r[0]+s.r[2])/2,Math.min(M.h-20,Math.max(20,(s.r[1]+s.r[3])/2))))]})()"""))
        pg.screenshot(path=f'/tmp/h5_{m}.png')
    if Q=='chefes':
      for mp,m,qs in(('dg_portao','dgb_portao',''),('joelhos','mg_cobrador','mg_67'),('tronob','mg_fundidor','mg_77')):
        J(ATE); 
        if qs: J(f"ATE('mg_60');S.q.{qs}={{s:'a',n:0}};0")
        J(f"vai('{mp}');0"); W(5000); J(PASSA)
        for t in range(J(f"MAG['{m}'].length")):
          print(J(f"(()=>{{const m=(window.TD&&TD.id===id?TD.L:MB).find(m=>m.k==='{m}');if(!m)return'SEM {m}';if(!window.TD||TD.id!==id)window.TD={{id,L:MB}};MB=[m];[P.x,P.y]=perto(M.w*.5,M.h*(id==='dg_portao'?.26:.5));[m.x,m.y]=perto(P.x-130,P.y-30);m.ox=m.x;m.oy=m.y;m.hp=m.mhp*.45;m.st='caca';m.H=null;m.pz=99;chLimpa();m.ns={t}-1;chLanca(m);PASSA((m.H?m.H.d:1)*.92);return m.B.n+' {t}'}})()")); pg.screenshot(path=f'/tmp/c5_{k}.png'); k+=1; J("PASSA(3);MB=TD.L;0")
    print(er[:8]); b.close()
finally: sv.kill()
