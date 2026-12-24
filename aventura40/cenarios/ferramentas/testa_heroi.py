import sys; CL,RX,MX=sys.argv[1:4]
# Aurélia: coleção com 4 skins, luz de cada roupa, montada, costas
import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8801','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[];A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url)); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8801/index.html'); pg.evaluate(("localStorage['pa40_save%s']=JSON.stringify({lv:22,mapa:'pradaria',q:{},teste:1,roupa:RXX,skok:{1:1,2:1,3:1},mts:['MONTX'],mt:'MONTX'});localStorage.pa40_ultimo=JSON.stringify('%s')"%('' if CL=='paladino' else '_'+CL,CL)).replace('RXX',RX).replace('MONTX',MX)); pg.reload(); pg.tap('#go'); W(700); pg.screenshot(path='/tmp/sb_x.png'); A.append('/tmp/sb_x.png'); pg.tap('#jg'); W(9000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    def s(clip=None): fn=f'/tmp/sb_{len(A)}.png'; pg.screenshot(path=fn); A.append(fn)
    J("abreColecao()"); W(900); s(); J("fechaJan()")
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true}")
    J("(()=>{MB=MB.slice(0,3);[P.x,P.y]=perto(M.w/2-40,M.h/2);MB.forEach((o,i)=>{Object.assign(o,{ox:P.x+90+i*30,oy:P.y-20+i*24,st:'caca',hp:99999,mhp:99999,dm:1});[o.x,o.y]=perto(o.ox,o.oy)});window.P0=[P.x,P.y];pausa=true})()")
    for r in(int(RX),):
        J(f"S.roupa={r};veste()"); W(900)
        for k,T in((0,.32),(1,.45),(2,.5),(3,.6),(4,.6),(5,.3),(6,.95)):
            if 0 and k==6: continue
            J(f"pausa=false;P.st='idle';P.av=0;P.hp=vmax()*.4;P.mp=mmax();P.cd.fill(0);[P.x,P.y]=P0;P.d=1;P.mx=P.my=0;golpe({k});PASSA({T})"); s()
            J("PASSA(1.4)")
    J("P.av=0;P.mx=1;P.my=0;PASSA(.3)"); s(); J("P.mx=P.my=0;PASSA(.3);monta()"); W(1500); J("PASSA(.4)"); s(); J("P.mx=.7;P.my=.7;PASSA(.3)"); s()
    print('erros',er); b.close()
finally: sv.kill(); print(er[:5])
n=len(A); W=Image.new('RGB',(3*844,-(-n//3)*390)); [W.paste(Image.open(x).convert('RGB').resize((844,390),Image.LANCZOS),(i%3*844,i//3*390)) for i,x in enumerate(A)]; W.resize((W.width*3//4,W.height*3//4),Image.LANCZOS).save('/tmp/SK_'+CL+RX+'.png')
