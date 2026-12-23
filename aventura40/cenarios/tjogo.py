import subprocess,time,sys
from playwright.sync_api import sync_playwright
D=sys.argv[1]; sv=subprocess.Popen(['python3','-m','http.server','8790','-d',D],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:200])); pg.goto('http://localhost:8790/jogo.html'); pg.wait_for_timeout(3500); E=lambda s:pg.evaluate(s)
    def ate(k): E(f"(()=>{{const n=JOGO.NP.find(n=>n.k==='{k}');n.w=99;n.gx=undefined;JOGO.P.x=n.x;JOGO.P.y=n.y+22}})()"); pg.wait_for_timeout(250)
    def usa(): 
        r=E("JOGO.alvo&&JOGO.alvo.t"); E("JOGO.alvo&&JOGO.alvo.f()"); pg.wait_for_timeout(300); return r
    def bt(i=-1): pg.locator('#fala button').nth(i).tap(); pg.wait_for_timeout(700)
    print('id',E("JOGO.id")); ate('elisa'); pg.screenshot(path='/tmp/j1.png'); print(usa()); pg.screenshot(path='/tmp/j2.png'); bt(); ate('odilon'); print(usa()); bt(); ate('lia'); print(usa()); bt(); print(E("JSON.stringify(JOGO.S.q)"))
    for t in('capela','casa','taverna'):
        E(f"(()=>{{const o=JOGO.M.portas.find(p=>p[2]==='{t}');JOGO.P.x=o[0];JOGO.P.y=o[1]+8}})()"); pg.wait_for_timeout(250); print(t,usa()); pg.wait_for_timeout(1500); print(' ',E("JOGO.id")); pg.screenshot(path=f'/tmp/j_{t}.png'); pg.keyboard.down('s'); pg.wait_for_timeout(900); pg.keyboard.up('s'); pg.wait_for_timeout(1200); print('  volta',E("JOGO.id"))
    E("(()=>{const s=JOGO.M.saidas[0].r;JOGO.P.x=s[0]-30;JOGO.P.y=(s[1]+s[3])/2})()"); pg.keyboard.down('d'); pg.wait_for_timeout(1500); pg.keyboard.up('d'); pg.wait_for_timeout(2000); print('mapa',E("JOGO.id"))
    ate('lyssa'); print(usa()); bt(); pg.wait_for_timeout(500); bt(); pg.screenshot(path='/tmp/j3.png'); print(E("JSON.stringify(JOGO.S.q)"))
    for i in range(3): E(f"(()=>{{const o=JOGO.M.pontos[{i}];JOGO.P.x=o[0];JOGO.P.y=o[1]+6}})()"); pg.wait_for_timeout(250); print(usa()); bt()
    for i in range(5): E(f"(()=>{{const e=JOGO.EV[{i}];JOGO.P.x=e.x;JOGO.P.y=e.y+8}})()"); pg.wait_for_timeout(200); print(usa(),end=' ')
    print(E("JSON.stringify(JOGO.S.q)")); mn=1e9
    for k in range(60):
        E("(()=>{const m=JOGO.MB.filter(m=>m.hp>0&&m.k==='javali')[0];if(m&&JOGO.P.st!=='atk'&&Math.hypot(m.x-JOGO.P.x,m.y-JOGO.P.y)>60){JOGO.P.x=m.x-34;JOGO.P.y=m.y+4}JOGO.golpe(0)})()"); pg.wait_for_timeout(390); mn=min(mn,E("JOGO.P.hp"))
        if k==5: pg.screenshot(path='/tmp/j4.png')
        if E("(JOGO.S.q.r1||{}).n")==6: break
    print('golpes',k,'menor vida',round(mn),'nivel',E("JOGO.S.lv"),E("JSON.stringify(JOGO.S.q)")); print('fps',E("new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>1000?r(n):requestAnimationFrame(f)};f()})")); E("JOGO.P.hp=0.5"); print('erros',er); b.close()
finally: sv.kill()
