# Vida nas vilas, câmera, botões, mapa da área e mapa-múndi com o dedo
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8788','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; A=[]
def cola(L,f,c=2,w=915,h=412): W=Image.new('RGB',(c*w,-(-len(L)//c)*h)); [W.paste(Image.open(x).convert('RGB').resize((w,h),Image.LANCZOS),(i%c*w,i//c*h)) for i,x in enumerate(L)]; W.save(f)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2.625,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8788/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:22,mapa:'folhaurea',q:{},teste:1});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(7000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    def s(): fn=f'/tmp/v_{len(A)}.png'; pg.screenshot(path=fn); A.append(fn)
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des()}")
    print('Z',J('[Z,VW,VH,cv.width,cv.height]')); J('PASSA(9)'); s()
    for m in('lunaria','ribeira','rakkgor','cidade','porto','amanhecer','sahrim','folhaurea'):
        J(f"vai('{m}')"); W(4200); J('PASSA(8)')
        r=J("(()=>{const q=NP.map(n=>[n.x,n.y]);PASSA(20);const C=NP.map((n,i)=>[n,i]).filter(([n])=>!n.bicho);return{m:id,civis:C.length,conversa:C.filter(([n])=>n.pr!==undefined).length,andaram:C.filter(([n,i])=>n.pr===undefined&&Math.hypot(n.x-q[i][0],n.y-q[i][1])>4).length,parados:C.filter(([n,i])=>n.pr===undefined&&Math.hypot(n.x-q[i][0],n.y-q[i][1])<=4).map(([n])=>nomeNpc(n)),nomes:C.slice(0,60).map(([n])=>nomeNpc(n)).slice(-4),baloes:NP.filter(n=>n.bal).length}})()"); print(r); s()
    J("S.volta={m:'ribeira',x:300,y:300,q:['rosalva']};vai('i_taverna')"); W(3500); J('PASSA(6)'); s(); print('taverna',J("NP.map(n=>[nomeNpc(n),n.pr,n.tp])"))
    J("S.volta={m:'folhaurea',x:300,y:300,q:['fol_verion']};vai('i_loja')"); W(3500); J('PASSA(6)'); s(); print('loja',J("NP.map(n=>[nomeNpc(n),n.pr,n.tp])"))
    J("vai('folhaurea')"); W(4000); J("PASSA(3)"); f.locator('#mm').tap(); W(500); s(); J("LC.s*=2.2;LC.x=AW/2-P.x*LC.s;LC.y=AH/2-P.y*LC.s;desLocal()"); W(200); s(); f.locator('#lcx').tap(); W(200)
    J("vai('campos')"); W(4500); f.locator('#mm').tap(); W(500); s(); f.locator('#lcx').tap()
    f.locator('#bn').tap(); W(500); f.locator('.tl',has_text='Mapa').last.tap(); W(500); s()
    q=J('[mx,my,ms,id]'); cd=c.new_cdp_session(pg); T=lambda t,x,y:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y}] if t!='touchEnd' else []})
    T('touchStart',600,220); [T('touchMove',600-i*30,220-i*8) for i in range(1,9)]; T('touchEnd',0,0); W(400); print('arrastou',q,J('[mx,my,ms,id]'),J("$('mapa').style.display")); s()
    print('erros',er); cola(A,'/tmp/V.png'); b.close()
finally: sv.kill()
