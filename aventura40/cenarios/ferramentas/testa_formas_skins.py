# de perto: formas do Fenric e elemental da Sylveth; montar e cair como fera
import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8812','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[];A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for CL,RP in(('feral',2),('feral',3)):
        c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); W=lambda t:pg.wait_for_timeout(t)
        pg.goto('http://localhost:8812/index.html'); pg.evaluate("localStorage['pa40_save_%s']=JSON.stringify({lv:22,mapa:'pradaria',q:{},teste:1,roupa:%d,skok:{1:1},mts:['redea_cervo_lua'],mt:'redea_cervo_lua'});localStorage.pa40_ultimo=JSON.stringify('%s')"%(CL,RP,CL)); pg.reload(); pg.tap('#go'); W(700); pg.tap('#jg'); W(9000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
        def s(): fn=f'/tmp/fs_{len(A)}.png'; pg.screenshot(path=fn,clip={'x':272,'y':70,'width':300,'height':230}); A.append(fn)
        J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true};(()=>{MB=MB.slice(0,1);[P.x,P.y]=perto(M.w/2-40,M.h/2);window.P0=[P.x,P.y];const o=MB[0];Object.assign(o,{hp:99999,mhp:99999,dm:0});pausa=true})()")
        lon="MB[0].x=P.x+900;MB[0].ox=MB[0].x;"; per="MB[0].x=P.x+62;MB[0].y=P.y+6;MB[0].at=9;MB[0].st='idle';"
        if CL=='feral':
            print(J("['fenl','fenl_hab','fen_tigre','fen_urso','fen'].map(n=>!!I[n]).concat([spA,P.forma,roupa(),feraDe(3)])"))
            for fo in(1,2,3):
                J("P.cd.fill(0);P.mp=mmax();P.st='idle';[P.x,P.y]=P0;"+lon+f"pausa=false;golpe({6 if fo==3 else fo});try{{PASSA(1.6)}}catch(e){{window.ER=[e.message,spA,!!I[spA],P.forma,P.st,P.s,P.fan,!!window.ALMA]}}"); print(J('window.ER')); s()
                for mx,my,t in((1,0,.3),(-1,0,.25),(0,1,.35),(0,-1,.3)): J(f"P.mx={mx};P.my={my};PASSA({t})"); s()
                J("P.mx=P.my=0;PASSA(.2);[P.x,P.y]=P0;P.d=2;"+per+"P.cd.fill(0);pausa=false;golpe(0);PASSA(.3)"); s()
                J("PASSA(1);"+per+"P.cd.fill(0);P.mp=mmax();pausa=false;golpe(3);PASSA(.34)"); s(); J("PASSA(.2)"); s()
            J("P.av=.01;PASSA(.5)"); s(); print('forma depois da furia',J("[P.forma,SP()]"))
            J(lon+"PASSA(6);P.cd.fill(0);pausa=false;golpe(1);PASSA(.3)"); print('tigre',J("[P.forma,vChk=velForma()]") if 0 else J("P.forma")); J("pausa=false;monta();pausa=true"); W(1500); J("PASSA(.6)"); s(); print('montado',J("[P.forma,!!montado]"))
            J("montado=null;PASSA(.2);P.cd.fill(0);pausa=false;golpe(2);PASSA(.3);P.inv=0;P.hp=1;MB[0].dm=500;MB[0].x=P.x+20;apanha(MB[0]);PASSA(.6)"); s(); print('caiu',J("[P.forma,P.st,P.hp]")); J("PASSA(3)"); s(); print(J("[P.forma,P.st,!!P.fan]"))
        else:
            J("P.st='idle';[P.x,P.y]=P0;P.mp=mmax();P.cd.fill(0);"+lon+"pausa=false;golpe(6);PASSA(1.6)"); s(); J("P.mx=1;PASSA(.5)"); s(); J("P.mx=0;"+per+"PASSA(1)"); s(); J(per+"PASSA(.4)"); s(); J("P.cd.fill(0);pausa=false;golpe(2);PASSA(.6)"); s(); J("PASSA(3);"+per+"P.d=2;P.cd.fill(0);P.mp=mmax();pausa=false;golpe(4);PASSA(.55)"); s(); J("PASSA(1);"+lon+"pausa=false;monta();pausa=true"); W(1500); J("PASSA(.5)"); s()
    print('erros',er); b.close()
finally: sv.kill()
n=len(A); W=Image.new('RGB',(6*300,-(-n//6)*230)); [W.paste(Image.open(x).convert('RGB').resize((300,230),Image.LANCZOS),(i%6*300,i//6*230)) for i,x in enumerate(A)]; W.save('/tmp/FS.png')
