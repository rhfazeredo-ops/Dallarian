# toca cada herói de verdade e conta o que soou; grava o áudio sintetizado do Lyandra não: só confere nomes
import subprocess,time,json
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8795','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); 
    for cl in 'paladino paladina orc xama feral arqueiro druida arcano sacerdotisa maga gelo bruxo'.split():
        c=b.new_context(viewport={'width':915,'height':412},has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(cl+' '+str(e)[:200])); W=pg.wait_for_timeout
        pg.goto('http://localhost:8795/index.html'); pg.evaluate("""cl=>{const k=cl==='paladino'?'pa40_save':'pa40_save_'+cl;localStorage[k]=JSON.stringify({lv:60,mapa:'tundra',q:{},teste:1});localStorage.pa40_ultimo=JSON.stringify(cl)}""",cl); pg.reload(); pg.tap('#go'); W(300); pg.tap('#jg'); W(5000); J=pg.frames[-1].evaluate
        pg.touchscreen.tap(400,200); W(700)
        r=J("""(async()=>{const L={},es=ms=>new Promise(r=>setTimeout(r,ms));let ctx='';const S0=sfx;sfx=(n,o)=>{const u=SFXN;S0(n,o);(L[ctx]=L[ctx]||{})[n+(SFXN>u?'':'-')]=1};const bip=som;let bi=0;som=(...a)=>{bi++;bip(...a)};pausa=false;
          const o=[CLASSE,ac&&ac.state,!!SFXB];for(let b=0;b<7;b++){if(!HAB[b])continue;ctx='b'+b;const m=MB.filter(m=>m.hp>0&&!m.B.ch)[0];m.hp=m.mhp=1e7;m.x=P.x+40;m.y=P.y;P.hp=vmax();P.mp=mmax();P.cd[b]=0;P.st='idle';P.inv=9;golpe(b);await es(b?1700:800)}ctx='dor';P.inv=0;apanha(MB[0]);await es(150);sfx=S0;som=bip;return[...o,bi,L]})()"""); print(json.dumps(r)); c.close()
    print(er); b.close()
finally: sv.kill()
