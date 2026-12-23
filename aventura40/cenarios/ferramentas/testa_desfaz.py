import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8793','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[];A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8793/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:30,mapa:'campos',q:{},teste:1,inv:[['pocao',5],['mana1',5]]});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(9000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++){upd(1/60);des()}pausa=true}")
    def s(): fn=f'/tmp/dz_{len(A)}.png'; pg.screenshot(path=fn,clip=dict(x=J('Math.max(0,Math.min(515,(P.x-cx)*AW/VW-200))'),y=J('Math.max(0,Math.min(112,(P.y-cy)*AW/VW-190))'),width=400,height=300)); A.append(fn)
    J("const q0=perto(M.w/2,M.h/2);P.x=q0[0];P.y=q0[1];PASSA(1);const L=MB.filter(m=>m.hp>0).slice(0,3);P.inv=1e9;L.forEach((m,i)=>{m.x=P.x+[-62,0,64][i];m.y=P.y+[8,46,8][i];m.vx=m.vy=0});window.LL=L;PASSA(.05);for(const m of L){m.hp=1;fere(m,5,0,0)}; ")
    print(J("LL.map(m=>[m.nome,m.hp,m.t])"))
    for d in(.3,.45,.3,.25,.25,.4): J(f'PASSA({d})'); s()
    print(J("[DZP.length,LL.map(m=>m.t)]"))
    for k in('pocao','mana1'):
        J(f"P.hp=50;P.mp=5;P.cdp=0;usa('{k}')")
        for d in(.2,.25,.3): J(f'PASSA({d})'); s()
        J('PASSA(1.5)')
    print(J("(()=>{const t=performance.now();const L=MB.filter(m=>m.hp>0).slice(0,8);L.forEach((m,i)=>{m.x=P.x+i*20-80;m.y=P.y+20;m.hp=1;fere(m,5,0,0)});PASSA(.5);const a=performance.now();PASSA(1);return[(performance.now()-a)/60]})()"),er); b.close()
finally: sv.kill()
w=Image.new('RGB',(1800,4*450)); [w.paste(Image.open(x).convert('RGB').resize((600,450),Image.LANCZOS),(i%3*600,i//3*450)) for i,x in enumerate(A)]; w.save('/tmp/DZ.png')
