import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8899','-d','/tmp/tj'],stdout=-3,stderr=-3); time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for D,K,lv in(('dg_minas','dgb_minas',8),('dg_forja','dgb_forja',24),('dg_colmeia','dgb_colmeia',44),('dg_covil','rdb_nyxaros',60)):
        c=b.new_context(viewport={'width':844,'height':390}); pg=c.new_page(); pg.goto('http://localhost:8899/index.html'); pg.evaluate("l=>{localStorage.pa40_save_orc=JSON.stringify({lv:l,mapa:'campos',q:{}});localStorage.pa40_ultimo='\"orc\"'}",lv); pg.reload(); pg.click('#go'); pg.wait_for_timeout(400); pg.click('#jg'); pg.wait_for_timeout(5000); f=pg.frames[-1]
        f.evaluate(f"vai('{D}')"); pg.wait_for_timeout(5000)
        print(K,lv,f.evaluate("""(K)=>{const o=[];const rq=window.requestAnimationFrame;pausa=false;for(const foge of[0,1,2]){const m=MB.find(m=>m.k===K);MB=[m];Object.assign(m,{hp:m.mhp,x:m.ox,y:m.oy,st:'caca',H:null,pz:3,t:0});chLimpa();P.hp=vmax();P.st='idle';P.x=m.x;P.y=m.y+70;segA=true;let s=0,sofre=0,h=P.hp;while(s<240&&m.hp>0&&P.st!=='cai'){upd(1/30);s+=1/30;if(foge===2)m.pz=9;P.d=dirDe(m.x-P.x,m.y-P.y);if(P.hp<h)sofre+=h-P.hp;h=P.hp;P.mx=P.my=0;const z=ARE.find(z=>!z.ok&&z.k&&dentro(z,P,14));if(foge&&z){let best=null;for(let i=0;i<12;i++){const a=i*Math.PI/6,q={x:P.x+Math.cos(a)*60,y:P.y+Math.sin(a)*50};if(livre(q.x,q.y)&&!ARE.some(w=>!w.ok&&w.k&&dentro(w,q,10))){best=a;break}}if(best!==null){P.mx=Math.cos(best);P.my=Math.sin(best);segA=false}}else{segA=true;const q=dist(m,P);if(q>60&&!z){const a=Math.atan2(m.y-P.y,m.x-P.x);P.mx=Math.cos(a);P.my=Math.sin(a)}}}o.push(['parado','desviando','só golpe comum'][foge]+': '+(P.st==='cai'?'morreu':m.hp<=0?'venceu':'tempo')+' em '+Math.round(s)+'s, chefe '+Math.round(100*Math.max(0,m.hp)/m.mhp)+'%, dano sofrido '+Math.round(100*sofre/vmax())+'% da vida')}pausa=true;return o}""",K)); c.close()
    b.close()
finally: sv.kill()
