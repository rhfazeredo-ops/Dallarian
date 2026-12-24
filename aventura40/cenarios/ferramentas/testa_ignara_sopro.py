import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8798','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True).new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300]))
    pg.goto('http://localhost:8798/index.html'); pg.wait_for_selector('#go'); pg.evaluate("localStorage.pa40_ultimo=JSON.stringify('maga');localStorage.pa40_save_maga=JSON.stringify({lv:22,mapa:'pradaria',tal:{}})"); pg.goto('http://localhost:8798/mundo40/jogo.html'); pg.wait_for_timeout(8000)
    J=pg.evaluate; J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true}"); J("MB=[];S.roupa=1;recalc();[P.x,P.y]=perto(M.w/2-40,M.h/2);pausa=true"); pg.wait_for_timeout(300); L=[]
    def s():
        f=f'/tmp/jt{len(L)}.png'; pg.screenshot(path=f); L.append(Image.open(f).convert('RGB').crop((444,130,1244,650)))
    for d in (2,0,4,7): J(f"pausa=false;P.st='idle';P.cd.fill(0);P.mp=mmax();P.d={d};P.mx=P.my=0;golpe(5);PASSA(.75)"); s(); J("PASSA(1.2)")
    print(J("[P.s,P.d,P.x,P.y,SP()]"))
    for t in ("golpe(1);PASSA(.4)","golpe(2);PASSA(.6)"): J("pausa=false;P.st='idle';P.cd.fill(0);P.d=1;"+t); s(); J("PASSA(.9)")
    J("P.esc=null;P.st='run';P.d=2;P.mx=1;P.my=0;PASSA(.5)"); s(); J("P.mx=0;pausa=false;PASSA(.4);P.d=0;P.cd.fill(0);golpe(6);PASSA(1.6)"); s(); print(er); b.close()
    W=Image.new('RGB',(1600,2080)); [W.paste(x,(i%2*800,i//2*520)) for i,x in enumerate(L)]; W.save('/tmp/jt.png')
finally: sv.kill()
