# Vaelor: casos especiais
import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8783','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8783/index.html'); pg.evaluate("localStorage.pa40_save_arcano=JSON.stringify({lv:22,mapa:'pradaria',q:{},teste:1,tal:{}});localStorage.pa40_ultimo='\"arcano\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(7000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true};window.ZERA=()=>{P.st='idle';P.hp=vmax();P.mp=mmax();P.cd.fill(0);P.inv=0;P.esc=P.esr=null;P.av=0;P.mx=P.my=0;[P.x,P.y]=perto(M.w/2-30,M.h/2+10);MB.forEach((o,i)=>{o.x=P.x+70+i*20;o.y=P.y+i*12-16;o.vx=o.vy=0;o.at=0;o.hp=o.mhp=99999;o.dm=0;o.st='para'})};MB=MB.slice(0,4);ZERA();pausa=true")
    print('partida+reflexo:',J("(()=>{ZERA();S.tal={partida:1,reflexo:1,longe:2};MB.forEach(m=>{m.x=P.x+20});P.hp=100;P.mx=-1;pausa=false;golpe(2);PASSA(.3);P.mx=0;return[Math.round(P.hp),MB.map(m=>99999-m.hp)]})()"))
    print('barreira devolve:',J("(()=>{ZERA();S.tal={prisma:2};pausa=false;golpe(4);PASSA(.7);const v=P.esc&&Math.round(P.esc.v),t=P.esc&&P.esc.t.toFixed(1);P.inv=0;MB[0].dm=30;apanha(MB[0]);PASSA(.8);return[v,t,P.esc&&Math.round(P.esc.v),MB.map(m=>99999-m.hp)]})()"))
    print('fenda puxa:',J("(()=>{ZERA();S.tal={};MB.forEach((m,i)=>{m.x=P.x+90+(i%2)*70;m.y=P.y-50+i*30;m.B.ch=0});const q=()=>{const X=MB.reduce((a,m)=>a+m.x,0)/4,Y=MB.reduce((a,m)=>a+m.y,0)/4;return Math.round(MB.reduce((a,m)=>a+Math.hypot(m.x-X,m.y-Y),0)/4)},a=q();pausa=false;golpe(3);PASSA(2.6);const d=q();PASSA(.6);return[a,d,MB.map(m=>99999-m.hp),FEN.length]})()"))
    print('raio:',J("(()=>{ZERA();MB.forEach((m,i)=>{m.x=P.x+60+i*40;m.y=P.y});P.d=2;pausa=false;golpe(5);PASSA(1.7);return[P.st,P.ra===undefined,MB.map(m=>99999-m.hp)]})()"))
    print('misseis sem alvo:',J("(()=>{ZERA();MB.forEach(m=>{m.x+=1500});pausa=false;golpe(1);PASSA(3);return MIS.length})()"))
    print('ascensão:',J("(()=>{ZERA();S.tal={semfim:1};pausa=false;golpe(6);PASSA(1.2);MB.forEach(m=>{m.st='caca';m.hp=99999;m.x=P.x+80});PASSA(3);return[P.av.toFixed(1),MB.map(m=>99999-m.hp)]})()"))
    print('renasce:',J("(()=>{ZERA();S.tal={leao:1};S.leao=0;P.hp=1;MB[0].dm=900;apanha(MB[0]);return[P.st,Math.round(P.hp)]})()"))
    J("ZERA();S.mts=['redea_castanho'];S.mt='redea_castanho';pausa=false;golpe(1)"); W(320); J("vai('dg_tumba')"); W(5000); print('masmorra',J("[id,MIS.length,M.dg]")); f.locator('#mm').tap(); W(400); pg.screenshot(path='/tmp/dgl.png'); f.locator('#lcx').tap(); print('fechou',J("[pausa,$('local').style.display]"),'erros',er)
    print('teleporte 300x sempre em lugar livre:',J("(()=>{let r=0,d=[],k=0;for(let i=0;i<300;i++){[P.x,P.y]=perto(80+Math.random()*(M.w-160),80+Math.random()*(M.h-160));if(!livre(P.x,P.y))continue;k++;P.st='idle';P.cd.fill(0);P.mp=mmax();const a=Math.random()*TAU,X=P.x,Y=P.y;P.mx=Math.cos(a);P.my=Math.sin(a);pausa=false;golpe(2);for(let j=0;j<11;j++)habUpd(1/60),P.t+=1/60,habAtk(1/60);if(!livre(P.x,P.y))r++;d.push(Math.hypot(P.x-X,P.y-Y))}P.mx=P.my=0;return[k,'presos',r,'média',Math.round(d.reduce((a,b)=>a+b)/d.length),'máx',Math.round(Math.max(...d))]})()"))
finally: sv.kill()
