# quem aparece em cada momento da história e foto dos chefes de missão da parte 3
import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8803','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); W=pg.wait_for_timeout
    pg.goto('http://localhost:8803/index.html'); pg.evaluate("localStorage.pa40_save_arcano=JSON.stringify({lv:76,mapa:'geada',q:{}});localStorage.pa40_ultimo='\"arcano\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(6000); J=pg.frames[-1].evaluate
    J("window.ATE=k=>{S.q={};const L=MISS.filter(q=>q.p||/^dg_(urso|oficina|ninho|cripta)$/.test(q.id));for(const q of L){S.q[q.id]={s:'d'};if(q.id===k)break}};0")
    # a cadeia inteira: em cada passo, quem dá e quem recebe está presente?
    print('cadeia',J("""(()=>{const o=[];S.q={};for(const q of MISS)if(q.p&&!/^mg_/.test(q.id))S.q[q.id]={s:'d'};let n=0;for(let g=0;g<120;g++){const q=MISS.find(q=>(q.p&&/^mg_/.test(q.id)||/^dg_(urso|oficina|ninho|cripta)$/.test(q.id))&&!S.q[q.id]&&(!q.rq||S.q[q.rq]));if(!q)break;for(const k of[q.de,q.para])if(!presente(k))o.push(q.id+' ausente '+k);S.q[q.id]={s:'d'};n++}return[n,o]})()"""))
    print('secundarias',J("""(()=>{const o=[];for(const q of MISS.filter(q=>/^mg_s/.test(q.id))){const r=q.rq&&/^mg_\\d/.test(q.rq)?q.rq:null;S.q={};ATE('mg_60');for(const k of[q.de,q.para])if(!presente(k))o.push(q.id+' fim '+k)}return o})()"""))
    for m,k in(('serpes','mg_44'),('serpes','mg_45'),('aurora','mg_44'),('aurora','mg_51'),('serpes','mg_51'),('aurora','mg_53'),('velmor','dg_ninho'),('velmor','dg_cripta'),('lagofundo','dg_cripta')): J(f"ATE('{k}');vai('{m}')"); W(3200); print(m,k,J("NP.filter(n=>/mgn_|aldric/.test(n.k)).map(n=>n.k+(escondido(n.x,n.y)?'!':'')).join()"))
    J("window.PASSA=s=>{for(let i=0;i<Math.round(s*60);i++){P.hp=vmax();P.inv=9;upd(1/60)}des()};0"); i=0
    for mp,L in(('aurora',['mg_sineiro']),('velmor',['mg_gargulao'])):
      J(f"S.q={{mg_52:{{s:'a',n:0}},mg_58:{{s:'a',n:0}}}};vai('{mp}')"); W(4000); J("pausa=true;0")
      for m in L:
        for t in(0,1,2,3):
          J(f"(()=>{{const m=MB.find(m=>m.k==='{m}')||TD.find(m=>m.k==='{m}');window.TD=MB.length>1?MB:TD;MB=[m];m.hp=m.mhp;[P.x,P.y]=perto(M.w*.47,M.h*.5);[m.x,m.y]=perto(P.x-120,P.y-20);m.ox=m.x;m.oy=m.y;m.st='caca';m.H=null;m.pz=99;chLimpa();m.ns={t}-1;chLanca(m);PASSA(m.H.d*.85)}})()"); pg.screenshot(path=f'/tmp/mg_hh{i}.png'); i+=1; J("PASSA(3);MB=TD;0")
    print(er); b.close()
finally: sv.kill()
