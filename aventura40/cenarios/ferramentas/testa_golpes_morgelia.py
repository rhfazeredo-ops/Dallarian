# exercita o golpe de cada monstro novo e fotografa
import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8798','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); W=pg.wait_for_timeout
    pg.goto('http://localhost:8798/index.html'); pg.evaluate("localStorage.pa40_save_arcano=JSON.stringify({lv:75,mapa:'geada',q:{}});localStorage.pa40_ultimo='\"arcano\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(6000); J=pg.frames[-1].evaluate; k=0
    for mp,L in(('aurora',['mg_medusa','mg_peregrino','mg_golemau']),('velmor',['mg_guardavel','mg_cortesa','mg_gargula']),('dg_ninho',['mg_ovado','mg_verme','mg_couraca']),('dg_cripta',['mg_valete','mg_bobo','mg_estatuav'])):
      J(f"S.q={{mg_20:{{s:'a',n:0}},mg_27:{{s:'a',n:0}}}};vai('{mp}')"); W(4000); J("window.PASSA=s=>{for(let i=0;i<Math.round(s*60);i++){P.hp=vmax();P.inv=9;upd(1/60)}des()};pausa=true;0")
      for m in L:
        n=J(f"MAG['{m}'].length")
        r=J(f"(()=>{{const m=MB.find(m=>m.k==='{m}');if(!m)return'SEM';window.TD=window.TD||MB;TD=MB;MB=[m];[P.x,P.y]=perto(M.w*.45,M.h*.55);[m.x,m.y]=perto(P.x-110,P.y-20);m.ox=m.x;m.oy=m.y;m.st='caca';m.H=null;m.pz=99;chLimpa();chLanca(m);PASSA(m.H.d*1.12);const d=m.H&&m.H.d;return m.B.n+' '+n(m)}})()".replace("return m.B.n+' '+n(m)","return m.B.n+' '+d")); print(r); pg.screenshot(path=f'/tmp/mg_mm{k}.png'); k+=1; J("PASSA(3);MB=TD;0")
    print(er); b.close()
finally: sv.kill()
