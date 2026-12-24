# Murgash: criação, habilidades (combate de perto, sem nomes), talentos e coleção
import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8805','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; A=[];B=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True).new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url)); W=pg.wait_for_timeout
    def s(L,crop=None):
        f=f'/tmp/bx_{len(A)}_{len(B)}.png'; pg.screenshot(path=f); i=Image.open(f).convert('RGB'); L.append(i.crop(crop) if crop else i)
    pg.goto('http://localhost:8805/index.html'); pg.wait_for_selector('#go'); pg.tap('#go'); W(500); pg.tap('#nv') if pg.locator('#nv').count() else None; W(300); pg.tap('[data-r=gor]'); W(500); s(A); pg.tap('[data-h=bruxo]'); W(700); s(A); pg.tap('#mk'); W(700); s(A); pg.tap('#jg'); W(8000); f=pg.frames[-1]; J=f.evaluate; print(J("[id,S.lv,HAB.map(h=>h.n).join()]")); s(A)
    J("S.lv=22;S.tal={gula:2,garras:1,casca:1,coro:1};S.roupa=0;recalc();veste();botoesHab();vai('campos')"); W(5000)
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true}")
    J("(()=>{MB=MB.slice(0,4);[P.x,P.y]=perto(M.w/2-40,M.h/2);window.P0=[P.x,P.y];MB.forEach((o,i)=>{Object.assign(o,{B:Object.assign({},o.B,{n:''}),ox:P.x+100+(i%2)*46,oy:P.y-40+i*26,st:'caca',hp:99999,mhp:99999,dm:1});[o.x,o.y]=perto(o.ox,o.oy)});pausa=true})()")
    Z=(390,60,1290,640)
    for r,k,d,T in((0,0,2,(.38,.5)),(0,1,2,(.42,.62)),(0,2,2,(.6,1.5)),(1,2,1,(1.2,)),(1,3,2,(.5,2.5)),(1,4,2,(.5,1.4,3)),(1,5,2,(.15,.38)),(1,6,2,(.4,1.4)),(2,0,2,(.42,)),(2,2,5,(1.,))):
        J(f"S.roupa={r};veste()"); W(350); J(f"pausa=false;P.st='idle';P.hp=vmax()*.5;P.mp=mmax();P.cd.fill(0);if({k}!==0)P.av=0;[P.x,P.y]=P0;P.d={d};P.mx=P.my=0;MB.forEach(o=>{{o.x=o.ox;o.y=o.oy;o.mj=o.co=0}});P.d={d};if({k}===2)MB.forEach((o,i)=>{{o.x=P.x+({d}===5?-1:1)*(120+i*22);o.y=P.y+({d}===5?-60:-26)+i*30;o.at=4}});golpe({k});{'P.mx=1;' if k==5 else ''}pausa=true"); t=0
        for q in T: J(f"PASSA({q-t})"); t=q; s(B,Z)
        if k==2: print('dreno vida',J("[Math.round(P.hp),vmax(),P.st,P.esr]"))
        J("P.mx=0;PASSA(2)")
        if k==2: print('  depois',J("[Math.round(P.hp),P.st,P.esc&&Math.round(P.esc.v)]"))
    print('danos',J("MB.map(m=>99999-Math.round(m.hp))"))
    J("P.st='idle';P.cd.fill(0);MB.forEach(o=>{o.x=P.x+900});P.mp=mmax();pausa=false;golpe(2);PASSA(.3)"); print('sem alvo',J("[P.st,P.mp===mmax(),$('log').innerText]"))
    J("pausa=false;abreTalentos()"); W(400); f.locator('.tn').nth(2).tap(); W(300); s(A); f.locator('.ab button').nth(1).tap(); W(300); s(A); J("fechaJan()"); J("abreColecao()"); W(700); s(A); b.close()
finally: sv.kill(); print('erros',er)
W=Image.new('RGB',(3*640,-(-len(B)//3)*412)); [W.paste(x.resize((640,412)),(i%3*640,i//3*412)) for i,x in enumerate(B)]; W.save('/tmp/BB.png')
W=Image.new('RGB',(2*844,-(-len(A)//2)*390)); [W.paste(x.resize((844,390)),(i%2*844,i//2*390)) for i,x in enumerate(A)]; W.save('/tmp/BA.png')
