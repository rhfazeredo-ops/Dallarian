# Morgélia de ponta a ponta: navio, vila, mapas, missões, saque e mapa. python3 testa_morgelia.py [fotos|missoes]
import subprocess,time,sys
from playwright.sync_api import sync_playwright
RAIZ='/tmp/tm'; sv=subprocess.Popen(['python3','-m','http.server','8791','-d',RAIZ],stdout=-3,stderr=-3); time.sleep(1); er=[]; so=sys.argv[1:]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8791/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:60,mapa:'porto',q:{}});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(7000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    J("for(const q of MISS)if(q.p&&!/^mg_/.test(q.id))S.q[q.id]={s:'d'};['mg_01','mg_02','mg_03','mg_04'].forEach(k=>S.q[k]={s:'d'});quadro();window.PASSA=s=>{pausa=false;for(let i=0;i<Math.round(s*60);i++){P.hp=vmax();upd(1/60)}des()};window.PERTO=k=>{const n=NP.find(n=>n.k===k);[P.x,P.y]=perto(n.x+10,n.y+46);cx=P.x-VW/2;cy=P.y-VH/2;PASSA(.4)};0")
    foto=lambda n:pg.screenshot(path=f'/tmp/mg_{n}.png')
    print('mapa',J("id"),'xp',J("(()=>{const a=S.lv;xp(nec()+5);return[a,S.lv,NVMAX]})()")); J("S.lv=60;S.xp=0")
    J("PERTO('mgn_yrsa')"); foto('porto'); J("S.q.mg_05={s:'a',n:0};conversa(NP.find(n=>n.k==='mgn_yrsa'))"); W(300); foto('fala'); J("fecha();embarca();0"); W(2300); foto('navio1'); W(2700); foto('navio2'); W(5000); foto('chegada'); print('chegou',J("[id,P.x,P.y,NP.filter(n=>n.k&&n.k.startsWith('mgn')).map(n=>n.k+':'+(escondido(n.x,n.y)?'ESCONDIDO':'ok'))]"))
    if 'missoes' not in so:
      for k,x,y in(('fogo',1134,960),('templo',1706,780),('barraca',860,800),('estab',1580,1130)): J(f"[P.x,P.y]=perto({x},{y});cx=P.x-VW/2;cy=P.y-VH/2;PASSA(.3)"); foto(k)
      J("abre(true)"); W(800); foto('mapa'); J("abre(false)")
      for m,ps in(('costa_ossos',((960,900),(1500,760),(1100,1200))),('tundra',((1400,1150),(700,900),(1950,800))),('dg_frota',((1350,2250),(700,1750),(1350,500))),('vidrofrio',((640,560),(900,1000),(1500,700))),('geada',((950,1380),(600,900),(1700,900))),('skarn',((1134,860),(1650,760),(860,800))),('dg_urso',((1350,2250),(400,1450),(1350,420))),('lagofundo',((620,1020),(1040,1430),(1300,900),(2090,480))),('serpes',((950,480),(1700,560),(700,1050),(1960,820))),('dg_oficina',((1350,2250),(400,1900),(2300,1880),(1350,420))),('aurora',((400,560),(560,1180),(1000,620),(1900,1000),(1130,300))),('velmor',((560,700),(960,380),(1640,1160),(1250,700),(700,980))),('dg_ninho',((1350,2250),(420,1900),(2100,1850),(1350,420))),('dg_cripta',((1350,2250),(700,1950),(500,1300),(1350,420)))):
        if len(so)>1 and m not in so: continue
        J(f"S.st.dg.dg_frota=S.st.dg.dg_urso=S.st.dg.dg_oficina=S.st.dg.dg_ninho=S.st.dg.dg_cripta=1;vai('{m}')"); W(5000); print(m,J("[MB.length,MB.filter(m=>escondido(m.x,m.y)).length,M.nome,M.sub,NP.map(n=>n.k||n.bicho).join()]"))
        for i,(x,y) in enumerate(ps): J(f"[P.x,P.y]=perto({x},{y});cx=P.x-VW/2;cy=P.y-VH/2;PASSA(.5)"); foto(f'{m}{i}')
      print('saque', J("(()=>{const R={};const ga=ganha;const o={};for(const[mp,lv]of[['tundra',63],['costa',13],['trono',58]]){const i0=id;id=mp;const r=[];ganha=k=>{r.push(k);return true};for(let i=0;i<4000;i++)saque({k:'x',B:{ch:i%3?0:3,lo:[],n:''},el:i%2,lv,x:0,y:0});ganha=ga;id=i0;o[mp]=[r.length,r.filter(k=>/^mg_/.test(k)).length,r.filter(k=>/^art|rara/.test(k)).length,r.filter(k=>/^mg_\\d+e/.test(k)).length]}return o})()"))
      print('lojas vendendo artefato novo', J("Object.keys(B.loj).filter(k=>B.loj[k].some(i=>/^(mg_|dga_frota|dga_urso|dga_oficina|dga_ninho|dga_cripta)/.test(i[0])))"),J("JSON.stringify(CONQ.filter(c=>/estelar|dg13|nivel80/.test(JSON.stringify(c))))"))
    else:
      R=J("""(async()=>{const o=[],es=ms=>new Promise(r=>setTimeout(r,ms));S.q.mg_05={s:'a',n:1};for(const q of MISS.filter(q=>/^(mg_|dg_frota|dg_urso|dg_oficina|dg_ninho|dg_cripta)/.test(q.id))){if(/mg_0[1-5]/.test(q.id)&&q.o.m!=='cinzas')continue;const L=[q.id,q.o.k];for(const k of[q.de,q.para])if(!GENTE[k]||!ONDE[k])L.push('SEM LUGAR '+k);if(q.o.m!==id){await vai(q.o.m);await es(300)}S.q[q.id]={s:'a',n:0};await poeMissao(q);
       if(q.o.k==='kill'||q.o.k==='loot'){const v=MB.filter(m=>m.k===q.o.b);L.push('vivos '+v.length);if(!v.length)L.push('ERRO SEM ALVO');for(let t=0;t<60&&!pronta(q);t++){const m=v[t%v.length];m.hp=1;P.x=m.x;P.y=m.y;fere(m,9,0,0)}}
       if(q.o.k==='inspect'){upd(.02);L.push('pontos '+Object.values(q.o.px||{}).length,Object.values(q.o.px||{}).every(p=>livre(p[0],p[1]))?'livres':'PRESO');S.q[q.id].n=q.o.n}if(q.o.k==='collect'){L.push('ervas '+EV.filter(e=>e.q===q).length);S.q[q.id].n=q.o.n}if(q.o.k==='hold'||q.o.k==='wave'){L.push(ZN&&livre(ZN.x,ZN.y)?'zona livre':'ZONA RUIM');S.q[q.id].n=q.o.n}if(q.o.k==='escort'){L.push(ESC?'escolta':'SEM ESCOLTA');S.q[q.id].n=1}if(q.o.k==='talk'){const w=ONDE[q.para];L.push(w[0]===q.o.m?'ok':'MAPA ERRADO')}L.push(pronta(q)?'pronta':'NAO PRONTA');S.q[q.id]={s:'d'};MB=MB.filter(m=>m.q!==q.id);o.push(L.join(' '))}return o})()"""); print('\n'.join(R))
    print('erros',er); b.close()
finally: sv.kill()
