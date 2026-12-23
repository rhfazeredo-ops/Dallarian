# Elarion: telas de seleção, combate (cada habilidade em passos fixos), talentos. python3 e1.py [raiz]
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
R=sys.argv[1] if len(sys.argv)>1 else '/home/claude/dallarian/aventura/jogo'
sv=subprocess.Popen(['python3','-m','http.server','8786','-d',R],stdout=-3,stderr=-3); time.sleep(1); er=[]; n=0
def cola(L,f,c=2,w=844,h=390):
    W=Image.new('RGB',(c*w,-(-len(L)//c)*h)); [W.paste(Image.open(x).convert('RGB').resize((w,h),Image.LANCZOS),(i%c*w,i//c*h)) for i,x in enumerate(L)]; W.save(f)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url)); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300]))
    A=[]; B=[]
    def s(L):
        global n; n+=1; f=f'/tmp/e_{n}.png'; pg.screenshot(path=f); L.append(f)
    W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8786/index.html'); pg.wait_for_selector('#go'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:7,mapa:'pradaria'})"); pg.tap('#go'); pg.tap('#nv'); pg.tap('[data-r=sol]'); W(400); pg.tap('[data-h=arqueiro]'); W(700); s(A); pg.tap('#mk'); W(700); s(A)
    pg.tap('#jg'); W(8000); f=pg.frames[-1]; J=lambda x:f.evaluate(x); print(J("[id,S.lv,HAB.map(h=>h.n+h.nv).join(),MB.length]")); s(A)
    J("S.lv=22;S.tal={multi:3,braco:3,ampla:1,nos:2,espinhos:1};S.roupa=0;recalc();veste();botoesHab();vai('outono')"); W(4500); J("diz('x')")
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true}")
    J("(()=>{const m=MB.slice(0,4);MB=m;m.forEach((o,i)=>{Object.assign(o,{ox:M.w/2+110+(i%2)*52,oy:M.h/2-30+i*26,st:'caca',hp:99999,mhp:99999,dm:1});[o.x,o.y]=perto(o.ox,o.oy)});[P.x,P.y]=perto(M.w/2-40,M.h/2);P.d=2;pausa=true})()")
    for b_,T in((0,(.24,.3,.42)),(1,(.24,.33,.4)),(2,(.2,.45,.9)),(3,(.38,.9,1.6)),(4,(.25,.6,1.0)),(5,(.1,.2,.3)),(6,(.35,.9,1.4))):
        J(f"pausa=false;P.st='idle';P.hp=vmax();P.mp=mmax();P.cd.fill(0);[P.x,P.y]=perto(M.w/2-40,M.h/2);P.d=2;P.mx=0;P.my={1 if b_==5 else 0};golpe({b_});{'P.my=1;' if b_==5 else ''}pausa=true"); t=0
        for q in T: J(f"PASSA({q-t})"); t=q; s(B)
        J("P.mx=P.my=0;PASSA(1.2)")
    J("P.cd.fill(0);S.roupa=1;pausa=false;veste();golpe(0);pausa=true"); W(700); J("PASSA(.4)"); s(B); J("PASSA(.3);pausa=false;golpe(1);PASSA(.36)"); s(B); print('danos',J("MB.map(m=>99999-m.hp)")); J("PASSA(1);P.mx=1;P.my=.3;PASSA(.2)"); s(B)
    J("P.mx=P.my=0;P.av=0;PASSA(.3);S.mts=['redea_castanho'];S.mt='redea_castanho';pausa=false;abreTalentos()"); W(400); f.locator('.tn').nth(9).tap(); W(400); s(A); f.locator('.ab button').nth(1).tap(); W(400); s(A); J("fechaJan()"); J("abreColecao()"); W(700); s(A)
    print('erros',er); cola(A,'/tmp/EA.png'); cola(B,'/tmp/EB.png',3,700,324); b.close()
finally: sv.kill()
