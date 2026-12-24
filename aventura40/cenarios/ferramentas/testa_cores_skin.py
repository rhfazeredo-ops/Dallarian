# magias das skins Carmesim (vermelho) e Estelar (azul-marinho): 6 magias por skin
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
L=[('paladino',2),('orc',1),('maga',3),('sacerdotisa',3),('arcano',2),('sacerdotisa',2),('paladina',2),('maga',2)] if len(sys.argv)<2 else [(a.split(':')[0],int(a.split(':')[1])) for a in sys.argv[1:]]
sv=subprocess.Popen(['python3','-m','http.server','8809','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; W=Image.new('RGB',(7*270,len(L)*200))
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for r,(cl,sk) in enumerate(L):
      c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=1,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(cl+' '+str(e)[:300])); pg.goto('http://localhost:8809/index.html')
      pg.evaluate("localStorage['pa40_save%s']=JSON.stringify({lv:22,mapa:'pradaria',q:{},teste:1,roupa:%d,skok:{1:1,2:1,3:1,4:1,5:1}});localStorage.pa40_ultimo=JSON.stringify('%s')"%('' if cl=='paladino' else '_'+cl,sk,cl)); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(600); pg.tap('#jg'); pg.wait_for_timeout(8000); J=pg.frames[-1].evaluate
      print(cl,sk,J("(()=>{pausa=true;MB=MB.slice(0,2);[P.x,P.y]=perto(M.w/2-40,M.h/2);window.P0=[P.x,P.y];window.PASSA=s=>{pausa=false;for(let i=0;i<Math.round(s*60);i++){P.inv=9;MB.forEach((o,k)=>{o.x=P0[0]+72+k*20;o.y=P0[1]+k*24-8;o.st='caca';o.hp=99999;o.mhp=99999;o.dm=0;o.fl=0});upd(1/60)}des();pausa=true};return [HEROI.art[roupa()],CSK&&CSK[0]].join(' ')})()"),flush=True)
      for k,t in enumerate((.34,.5,.62,.75,.62,.22,.9)):
        J(f"pausa=false;P.st='idle';P.av=0;P.esc=null;P.cd.fill(0);P.mp=mmax();P.hp=vmax()*.5;[P.x,P.y]=P0;P.d=2;P.mx=P.my=0;golpe({k});PASSA({t})"); fn='/tmp/cs.png'; pg.screenshot(path=fn,clip={'x':287,'y':70,'width':270,'height':200}); W.paste(Image.open(fn).convert('RGB'),(k*270,r*200)); J("PASSA(3)")
      c.close()
    print('erros',er); b.close()
finally: sv.kill()
W.save('/tmp/CS.png')
