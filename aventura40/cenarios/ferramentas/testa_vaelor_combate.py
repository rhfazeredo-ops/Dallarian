import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8785','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; L=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8785/index.html'); pg.evaluate("localStorage.pa40_save_arcano=JSON.stringify({lv:22,mapa:'pradaria',q:{},roupa:0,tal:{nos:2}});localStorage.pa40_ultimo='\"arcano\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(7000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    J("(()=>{const m=MB.slice(0,4);MB=m;m.forEach((o,i)=>Object.assign(o,{ox:M.w/2+100+(i%2)*46,oy:M.h/2-26+i*22,hp:99999,mhp:99999,dm:0}));window.txt=()=>{};document.querySelectorAll('#hb,#V,#W,#E').forEach(e=>e.style.opacity=0);pausa=true})();window.FIX=()=>{for(const m of MB){[m.x,m.y]=[m.ox,m.oy];m.st='para';m.w=9;m.vx=m.vy=0;m.B.ag=0}};window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++){FIX();upd(1/60)}des();pausa=true}")
    def faz(b_,T,my=0,d=2,prep=''):
        J(f"pausa=false;FIX();{prep};P.st='idle';P.hp=vmax();P.mp=mmax();P.cd.fill(0);P.x=M.w/2-30;P.y=M.h/2+10;P.d={d};P.mx=0;P.my={my};golpe({b_});pausa=true"); t=0
        for q in T: J(f"PASSA({q-t})"); t=q; fn=f'/tmp/xx{len(L)}.png'; pg.screenshot(path=fn); L.append(fn)
        J("P.mx=P.my=0;PASSA(2.6)")
    faz(0,(.12,.26,.34,.42,.5)); faz(1,(.26,.36,.46,.58,.75)); faz(2,(.06,.13,.19,.3,.42),0,2,'P.mx=1'); faz(3,(.2,.4,.8,1.6,2.75)); faz(4,(.1,.25,.4,.8,1.6)); faz(5,(.1,.22,.5,.9,1.3)); faz(6,(.2,.36,.6,.9,1.1)); faz(0,(.3,.36,.42,.5,.6))
    print(er); b.close()
finally: sv.kill()
W=Image.new('RGB',(5*420,8*300))
for i,x in enumerate(L): W.paste(Image.open(x).convert('RGB').crop((560,200,1400,800)).resize((420,300),Image.LANCZOS),(i%5*420,i//5*300))
W.save('/tmp/X2.png')
