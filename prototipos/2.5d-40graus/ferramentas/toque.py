import subprocess,time,io
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8765'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)))
    pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(2500)
    P=lambda:pg.evaluate("(()=>{const P=JOGO.P;return [Math.round(P.x),Math.round(P.y),P.st,P.d]})()")
    try: print('antes',P())
    except Exception as e: print('sem P',str(e)[:150]); print(pg.evaluate("Object.keys(JOGO)"))
    cd=c.new_cdp_session(pg); T=lambda t,pts:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y} for x,y in pts]})
    # deitado: alavanca perto de (100,300) => em pe x=390-300=90,y=100 ; direita do jogo = y maior
    T('touchStart',[(90,100)]); T('touchMove',[(90,150)]); pg.wait_for_timeout(700); print('direita',P()); T('touchEnd',[]); pg.wait_for_timeout(200)
    T('touchStart',[(90,100)]); T('touchMove',[(140,100)]); pg.wait_for_timeout(500); print('cima',P()); T('touchEnd',[])
    bt=pg.evaluate("[...document.querySelectorAll('.ac button')].map(e=>{const r=e.getBoundingClientRect();return [e.id,r.x+r.width/2,r.y+r.height/2]})"); print(bt)
    for i,x,y in bt: T('touchStart',[(x,y)]); T('touchEnd',[]); pg.wait_for_timeout(150); print(i,P()); pg.wait_for_timeout(900)
    print('erros',er); b.close()
finally: sv.kill()
S=Image.open('paladino.png').convert('RGBA'); W=Image.new('RGBA',(8*184,5*184),(96,130,74,255))
for r,(d,q0) in enumerate(((2,4),(0,4),(2,12),(0,12),(4,12))):
  for i in range(8):
    q=q0+i; f=S.crop((q%14*184,(d*2+q//14)*184,q%14*184+184,(d*2+q//14)*184+184)); W.alpha_composite(f,(i*184,r*184))
W.save('/tmp/seq.png')
import numpy as np
a=np.array(S)[...,3]; ruim=[]
for d in range(8):
  for q in range(28):
    y=(d*2+q//14)*184;x=q%14*184;f=a[y:y+184,x:x+184]; n=(f[0]>0).sum()+(f[-1]>0).sum()+(f[:,0]>0).sum()+(f[:,-1]>0).sum()
    if n: ruim.append((d,q,int(n)))
print('cortados',ruim,'alfa',np.unique(a))
