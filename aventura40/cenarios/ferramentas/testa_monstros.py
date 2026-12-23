# monstros no jogo
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8792','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[];A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8792/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:40,mapa:'campos',q:{},teste:1});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(9000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    T=J("Object.keys(MOBS).filter(k=>!/^ch_/.test(MOBS[k].f))"); print(len(T),'monstros')
    n=0
    while n<len(T):
        L=T[n:n+14]; n+=14
        J("async(L)=>{pausa=true;for(let i=0;i<L.length;i++){}const O=[];for(const k of L){O.push(await folha(...spMob(k)))}window.OO=O;const cv2=document.createElement('canvas');cv2.id='pp';cv2.width=1830;cv2.height=824;cv2.style='position:fixed;inset:0;z-index:9999;width:915px;height:412px';document.getElementById('pp')?.remove();document.body.append(cv2);const h=cv2.getContext('2d');h.imageSmoothingEnabled=false;h.fillStyle='#6a8f4e';h.fillRect(0,0,1830,824);h.fillStyle='#fff';h.font='18px sans-serif';O.forEach((o,i)=>{const s=CELULA(o)[0],X=i%7*261,Y=(i/7|0)*412,e=s>200?1.35:2;for(const[q,d,y]of[[1,1,0],[8,2,200]]){const w=s*e;h.save();h.beginPath();h.rect(X,Y+y,261,206);h.clip();h.drawImage(I[o],q*s,d*s,s,s,X+130-w/2,Y+y+100-w/2,w,w);h.restore()}h.fillText((MOBS[L[i]].n||L[i]).slice(0,26),X+4,Y+18)})}".replace('async(L)','(async L')+")("+__import__('json').dumps(L)+")")
        W(300); fn=f'/tmp/mo_{len(A)}.png'; pg.screenshot(path=fn); A.append(fn)
    print('erros',er,len(A)); b.close()
finally: sv.kill()
