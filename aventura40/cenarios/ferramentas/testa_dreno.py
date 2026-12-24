import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8803','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for cl in('bruxo','xama'):
        c=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.goto('http://localhost:8803/index.html'); pg.evaluate("c=>{localStorage['pa40_save_'+c]=JSON.stringify({lv:22,mapa:'pradaria',q:{}});localStorage.pa40_ultimo=JSON.stringify(c)}",cl); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(500); pg.tap('#jg'); pg.wait_for_timeout(8000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
        J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true}")
        J("(()=>{MB=MB.slice(0,1);[P.x,P.y]=perto(M.w/2-40,M.h/2);MB.forEach((o,i)=>{Object.assign(o,{ox:P.x+90,oy:P.y,st:'caca',hp:99999,mhp:99999,dm:0,v:0});[o.x,o.y]=perto(o.ox,o.oy)});pausa=true})()")
        if cl=='bruxo':
            print(J("HAB[2].d()")); print(J("(()=>{const r=[];for(const m0 of[1,.25]){P.st='idle';P.hp=vmax()*.3;P.mp=mmax()*m0;P.cd.fill(0);pausa=false;golpe(2);const t=[];for(let i=0;i<9;i++){PASSA(.4);t.push([Math.round(P.mp),Math.round(P.hp),!!P.dr])}r.push([mmax(),vmax(),t])}return JSON.stringify(r)})()"))
        else: print(J("(()=>{P.mp=mmax();P.cd.fill(0);pausa=false;const h=MB[0].hp;golpe(1);PASSA(.6);return[HAB[1].v,danoBase(),h-MB[0].hp]})()"))
        c.close()
    print('erros',er); b.close()
finally: sv.kill()
