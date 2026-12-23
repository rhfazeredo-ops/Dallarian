# Lyandra: talentos e casos especiais (aparar, escudo que quebra, renascer, cura do corte, cair com escudo, trocar de mapa com ave no ar)
import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8787','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8787/index.html'); pg.evaluate("localStorage.pa40_save_paladina=JSON.stringify({lv:22,mapa:'pradaria',q:{},teste:1,tal:{}});localStorage.pa40_ultimo='\"paladina\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(7000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true};window.ZERA=()=>{P.st='idle';P.hp=vmax();P.mp=mmax();P.cd.fill(0);P.inv=0;P.esc=P.esr=null;P.av=0;P.eg=0;[P.x,P.y]=[M.w/2-30,M.h/2+10];MB.forEach((o,i)=>{o.x=P.x+40+i*14;o.y=P.y+i*8-12;o.vx=o.vy=0;o.at=0;o.hp=o.mhp=99999;o.dm=0;o.st='para'})};MB=MB.slice(0,4);ZERA();pausa=true")
    print('aparar em 4000:',J("(()=>{S.tal={aparar:3};let n=0;for(let i=0;i<4000;i++)if(aoApanhar(MB[0])==='aparou')n++;NUM=[];EFX=[];return n})()"))
    print('escudo quebra:',J("(()=>{ZERA();S.tal={estouro:1};P.d=2;pausa=false;golpe(2);PASSA(.6);const a=!!P.esc,v=Math.round(P.esc.v);MB.forEach(m=>{m.hp=m.mhp=99999});P.inv=0;P.esc.v=1;MB[0].dm=5;apanha(MB[0]);const q=P.esc;PASSA(.1);return[a,v,q,MB.map(m=>99999-m.hp),MB.map(m=>m.at>0)]})()"))
    print('corte cura:',J("(()=>{ZERA();S.tal={cura:2};P.hp=100;P.d=2;pausa=false;golpe(1);PASSA(1);return[Math.round(P.hp),MB.map(m=>99999-m.hp)]})()"))
    print('voo:',J("(()=>{ZERA();S.tal={ricochete:2};pausa=false;golpe(3);PASSA(2);return[MB.map(m=>99999-m.hp),AVE.length]})()"))
    print('voo sem alvo:',J("(()=>{ZERA();MB.forEach(m=>{m.x+=900});pausa=false;golpe(3);PASSA(3);return AVE.length})()"))
    print('voto:',J("(()=>{ZERA();P.hp=50;MB.forEach((m,i)=>{m.x=P.x+130});S.tal={aurora:1};pausa=false;golpe(4);PASSA(.9);return[Math.round(P.hp),P.esr&&[P.esr.t.toFixed(1),P.esr.r],MB.map(m=>Math.round(dist(m,P))),MB.map(m=>m.st)]})()"))
    print('cai com escudo:',J("(()=>{ZERA();S.tal={};pausa=false;golpe(2);PASSA(.6);P.esc.v=1;P.inv=0;P.hp=1;MB[0].dm=900;apanha(MB[0]);const h=P.st;PASSA(.3);return[h,P.eg,P.esc]})()"))
    J("P.st='idle';P.fan=0;P.hp=vmax();ZERA();S.tal={fenix:1,leao:1};S.leao=0"); print('renasce:',J("(()=>{P.hp=1;MB[0].dm=900;P.inv=0;apanha(MB[0]);return[P.st,Math.round(P.hp),vmax()]})()"))
    print('fenix:',J("(()=>{ZERA();P.cd.fill(9);P.cd[6]=0;pausa=false;golpe(6);PASSA(1.1);const r=[P.av.toFixed(1),P.cd.map(x=>+x.toFixed(1))];MB.forEach(m=>{m.hp=99999;m.x=P.x+110;m.y=P.y;m.st='para';m.vx=0});P.d=2;golpe(0);PASSA(.7);return[...r,MB.map(m=>99999-m.hp)]})()"))
    J("ZERA();pausa=false;golpe(3)"); W(320); J("vai('campos')"); W(4000); print('mapa novo',J("[id,AVE.length,CTL.length]"),'erros',er)
finally: sv.kill()
