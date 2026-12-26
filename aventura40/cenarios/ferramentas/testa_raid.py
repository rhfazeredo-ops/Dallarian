# raid: golpes, luta inteira, história e alcance (python3 testa_raid.py golpes|luta|historia|covil)
import subprocess,time,sys
from playwright.sync_api import sync_playwright
Q=sys.argv[1]; PT={'golpes':8881,'luta':8882,'historia':8883,'covil':8884}[Q]
sv=subprocess.Popen(['python3','-m','http.server',str(PT),'-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=1,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url[-60:])); W=pg.wait_for_timeout
    pg.goto(f'http://localhost:{PT}/index.html'); pg.evaluate("localStorage.pa40_save_paladino=JSON.stringify({lv:80,mapa:'velmor',q:{}});localStorage.pa40_save=JSON.stringify({lv:80,mapa:'velmor',q:{}});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); W(700); pg.tap('#jg'); W(7000); J=pg.frames[-1].evaluate; S_=lambda n:pg.screenshot(path=f'/tmp/r6_{n}.png')
    J("window.PASSA=(s,imu=1)=>{for(let i=0;i<Math.round(s*60);i++){if(imu){P.hp=vmax();P.inv=9}upd(1/60)}des()};window.ATE=k=>{S.q={};for(const q of MISS)if(q.p||/^dg_(urso|oficina|ninho|cripta|portao)$/.test(q.id)){S.q[q.id]={s:'d'};if(q.id===k)break}};window.CV=async()=>{let n=0;while(conv&&n++<40){const b=document.querySelector('#fala button.sim')||document.querySelector('#fala button');if(!b)break;b.click();await new Promise(r=>setTimeout(r,30))}return n};0")
    if Q=='golpes':
      for mp,L in(('dg_semaurora',['dgb_ysmere','dgb_malvek','dgb_hroth','dgb_elyra','mg_guardareal','mg_reflexo','mg_alfaiate','mg_seringa','mg_jurado','mg_carcereiro','mg_leito']),('dg_topo',['dgb_vharen','dgb_coroa','dgb_homem'])):
        J(f"ATE('mg_81');S.q.mg_82={{s:'a',n:0}};S.dgr={{d:'dg_semaurora',t:Date.now(),h:0}};vai('{mp}');0"); W(6000); J("pausa=true;PASSA(.1);0"); print(mp,J("[M.w,M.h,MB.length,NP.length]"))
        for m in L:
          for t in range(J(f"MAG['{m}'].length")):
            r=J(f"(()=>{{const X=window.TL&&TL.id===id?TL.L:(window.TL={{id,L:[...MB,...Object.values(RDA.res)]}}).L,m=X.find(m=>m.k==='{m}');if(!m)return'SEM {m}';MB=[m];const s=M.salas[id==='dg_topo'?3:6];[P.x,P.y]=perto(s[0]+60,s[1]+40);[m.x,m.y]=perto(P.x-130,P.y-40);m.ox=m.x;m.oy=m.y;m.imune=0;m.hp=m.mhp*.45;m.st='caca';m.H=null;m.pz=99;m.cd=99;chLimpa();m.ns={t}-1;chLanca(m);PASSA(m.H.d*.96);return m.B.n+' {t} areas '+ARE.length}})()"); print(r); S_(f'{m}_{t}'); J("PASSA(3);MB=TL.L;0")
            if '--1' in sys.argv: break
    if Q=='historia':
      print('cadeia',J("""(()=>{const o=[];S.q={};for(const q of MISS)if(q.p&&!/^mg_/.test(q.id))S.q[q.id]={s:'d'};let n=0,u='';const R=/^dg_(urso|oficina|ninho|cripta|portao)$/;for(let g=0;g<170;g++){const q=MISS.find(q=>(q.p&&/^mg_/.test(q.id)||R.test(q.id))&&!S.q[q.id]&&(!q.rq||S.q[q.rq])&&(!q.rqs||q.rqs.every(i=>S.q[i])));if(!q)break;if(!livreQ(q))o.push(q.id+' não livre');if(!presente(q.de))o.push(q.id+' de '+q.de);S.q[q.id]={s:'a',n:q.o.n};if(!presente(q.para))o.push(q.id+' para '+q.para);if(!ONDE[q.para])o.push('sem lugar '+q.para);for(const l of[...(q.ci||[]),...(q.cf||[])])if(l[0]&&!NOMES_FALA[l[0]]&&!GENTE[l[0]])o.push(q.id+' fala '+l[0]);S.q[q.id]={s:'d'};n++;u=q.id}return[n,u,o]})()"""))
      print('secundárias',J("(()=>{const o=[];for(const q of MISS.filter(q=>/^mg_s5[5-8]/.test(q.id))){ATE('mg_86');for(const k of[q.de,q.para])if(!presente(k))o.push(q.id+' '+k)}return o})()"))
      J("ATE('mg_80');S.q.mg_81={s:'a',n:0};vai('tronob');0"); W(6000); print(J("[PDG.map(p=>[p.d,p.x,p.y,p.s||0,livre(p.x,p.y)]),MISS.find(q=>q.id==='mg_81').o.pt[0].slice(0,2)]")); J("[P.x,P.y]=perto(1134,590);PASSA(.5);0"); S_('porta'); print('botao',J("alvoC&&alvoC.t")); J("(async()=>{alvoC&&alvoC.f();await CV();PASSA(.2)})()"); print('mg_81',J("S.q.mg_81"))
      J("ATE('mg_81');S.q.mg_82={s:'a',n:0};PASSA(.2);[P.x,P.y]=[PDG[0].x,PDG[0].y+8];PASSA(.2);0"); print(J("alvoC&&alvoC.t")); J("alvoC&&alvoC.f();0"); W(400); S_('portal'); J("ATE('mg_85');vai('tronob');0"); W(5000); print(J("NP.filter(n=>/mgn_/.test(n.k)).map(n=>n.k+' '+(n.x/M.w).toFixed(2)+','+(n.y/M.h).toFixed(2)+(livre(n.x,n.y)?'':' PRESO'))")); J("(()=>{const n=NP.find(n=>n.k==='mgn_elyra');[P.x,P.y]=perto(n.x+50,n.y+30);PASSA(.3)})()"); S_('elyranpc')
      J("ATE('mg_87');vai('cidade');0"); W(6000); print(J("NP.filter(n=>/aldric/.test(n.k)).map(n=>[n.k,n.x,n.y])")); J("(()=>{const n=NP.find(n=>n.k==='mgn_aldric7');[P.x,P.y]=perto(n.x+40,n.y+30);PASSA(.3)})()"); S_('cidade')
      J("abreDGs(1,'dg_semaurora');0"); W(800); S_('menu')
    if Q in('luta','covil'):
      R='dg_semaurora' if Q=='luta' else 'dg_covil'
      J(f"ATE('mg_81');S.q.mg_82={{s:'a',n:0}};S.q.mg_86={{s:'a',n:0}};S.st.dg={{}};S.dgl={{}};S.dgr=null;S.volta={{m:'{'tronob' if Q=='luta' else 'cinzas'}',x:1134,y:640}};S.dgl['{R}']=1;entraDG('{R}');0"); W(7000); J("pausa=true;PASSA(.1);0"); print(J("[id,MB.length,MB.filter(m=>m.B.ch).map(m=>[m.k,Math.round(m.x),Math.round(m.y),livre(m.x,m.y)]),MB.filter(m=>!livre(m.x,m.y)).length,rumo()&&1]")); S_(Q+'_ini')
      # alcance
      print('alcance',J("""(()=>{const g=M.g,w=M.gw,k=M.mask,v=new Uint8Array(k.length),s=[(P.y/g|0)*w+(P.x/g|0)];v[s[0]]=1;while(s.length){const i=s.pop();for(const d of[1,-1,w,-w]){const j=i+d;if(j>=0&&j<k.length&&!v[j]&&k[j]==='1'){v[j]=1;s.push(j)}}}return MB.filter(m=>!v[(m.y/g|0)*w+(m.x/g|0)]).map(m=>[m.k,m.x|0,m.y|0])})()"""))
      mata=lambda k:J(f"(()=>{{const m=MB.find(m=>m.k==='{k}'&&m.hp>0);if(!m)return'sem {k}';[P.x,P.y]=perto(m.x+70,m.y+40);PASSA(.2);let n=0;while(m.hp>1&&n++<4000){{fere(m,3,0,0)}}des();return[m.k,m.hp,n]}})()")
      if Q=='luta':
        J("(()=>{const p=portaR();[P.x,P.y]=perto(p.x,p.y+40);PASSA(.2)})()"); print('porta',J("alvoC&&alvoC.t")); S_('portafechada'); J("alvoC.f();0"); print(J("$('fala').textContent")); J("CV()")
        for k in('dgb_ysmere','dgb_malvek','dgb_hroth','dgb_elyra'): print(mata(k)); S_('morre_'+k); W(1500 if k!='dgb_elyra' else 3200); J("PASSA(.5);0"); print(J("[conv,Object.keys(S.dgr.mt)]")); k=='dgb_elyra' and S_('elyralivre'); J("CV()")
        print('npc elyra',J("NP.map(n=>n.k)")); J("(()=>{const p=portaR();[P.x,P.y]=perto(p.x,p.y+40);PASSA(.2)})()"); S_('portaaberta'); J("alvoC.f();0"); W(6500); J("pausa=true;PASSA(.2);0"); print(J("[id,MB.filter(m=>m.B.ch).map(m=>[m.k,m.st,Math.round(m.x),Math.round(m.y)]),NP.map(n=>n.k),RDA.f]")); S_('topo_ini')
        print(mata('dgb_vharen')); W(900); J("PASSA(.1);0"); S_('f2cena'); print(J("(async()=>[conv,await CV()])()")); J("PASSA(1);0"); print(J("[RDA.f,MB.filter(m=>m.B.ch).map(m=>[m.k,m.st,m.imune])]")); J("PASSA(3);0"); S_('f2')
        # morte no meio da fase 2: tem de recomeçar nela
        J("P.fan=1;S.corpo={m:id,x:P.x,y:P.y};PASSA(.2);P.fan=0;S.corpo=null;PASSA(.2);0"); print('refaz',J("[RDA.f,MB.filter(m=>m.B.ch).map(m=>[m.k,m.st,m.imune,m.hp===m.mhp])]"))
        print(mata('dgb_coroa')); W(1300); J("PASSA(.1);0"); S_('f3cena'); print(J("(async()=>[conv,await CV()])()")); J("PASSA(1);0"); print(J("[RDA.f,MB.filter(m=>m.B.ch).map(m=>[m.k,m.st]),RDA.lem.map(l=>[l.x,l.y,livre(l.x,l.y)])]")); S_('f3')
        for i in range(3):
          print(J("(()=>{const m=MB.find(m=>m.k==='dgb_homem');for(let i=0;i<300;i++)fere(m,3,0,0);return m.hp/m.mhp})()")); J("(()=>{const l=RDA.lem.find(l=>!l.on);[P.x,P.y]=perto(l.x,l.y);PASSA(.1)})()"); print(J("alvoC&&alvoC.t")); S_(f'lem{i}'); J("(async()=>{alvoC.f();await CV();PASSA(.3)})()")
        print(mata('dgb_homem')); J("fere(MB.find(m=>m.k==='dgb_homem'),9,0,0);0"); print(J("[!!BAU,S.q.mg_86,dgOk('dg_semaurora')]")); W(2000); J("PASSA(.1);0"); S_('fimcena'); print(J("(async()=>[conv,await CV()])()")); J("PASSA(2);0"); S_('fim'); J("[P.x,P.y]=[BAU.x+20,BAU.y+30];PASSA(.1);alvoC.f();PASSA(.2);0"); print(J("[S.st.dg,S.dgr,S.inv.map(i=>i[0]).filter(k=>/semaurora|mg_r_/.test(k))]")); S_('bau')
      else:
        print(J("(()=>{const m=MB.find(m=>m.fim);[P.x,P.y]=perto(m.x+60,m.y+120);PASSA(.3);return[m.k,m.st,m.imune]})()")); S_('nyx_dorme')
        for k in('rdb_maelor','rdb_syrith','rdb_ignarok'): print(mata(k)); W(1600); J("PASSA(.3);0"); S_('morre_'+k)
        print(J("(()=>{const m=MB.find(m=>m.fim);[P.x,P.y]=perto(m.x+60,m.y+120);PASSA(2);return[m.k,m.st,m.imune]})()")); S_('nyx'); print(mata('rdb_nyxaros')); J("fere(MB.find(m=>m.fim),9,0,0);0"); print(J("[!!BAU,dgOk('dg_covil'),dgOk('dg_semaurora')]"))
    print('ERROS',er[:8]); b.close()
finally: sv.kill()
