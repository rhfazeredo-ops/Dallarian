# 4 dungeons das raças: portal selado, missão, entrada, caminho até o chefe, magias, chefe morto, fragmento, baú
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8804','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; A=[]
Q=[('bastilha','ruinas','dgn_isaura',19),('arena','passo_brasas','dgn_drogha',25),('observatorio','orla_esmeralda','dgn_nyrelle',28),('palacio','mangue','dgn_caerith',39)]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for k,m,n,lv in Q:
        c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(k+str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url)); W=lambda t:pg.wait_for_timeout(t)
        pg.goto('http://localhost:8804/index.html'); pg.evaluate("([m,lv])=>{localStorage.pa40_save_orc=JSON.stringify({lv,mapa:m,q:{}});localStorage.pa40_ultimo='\"orc\"'}",[m,lv]); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(8000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
        def s(): fn=f'/tmp/rc_{len(A)}.png'; pg.screenshot(path=fn); A.append(fn)
        J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=true}")
        J("MB.length=0"); print('==',k,'portais',J("PDG.map(p=>p.d).join()"),'npc',J(f"!!NP.find(n=>n.k==='{n}')"),'marca',J(f"marca('{n}')"))
        J(f"(()=>{{const p=PDG.find(p=>p.d==='dg_{k}');P.x=p.x;P.y=p.y+22;P.mx=P.my=0;portalDG(p)}})()"); W(400); print('selado:',f.locator('#fala').inner_text().replace('\n',' | ')[:230]); J("fecha()")
        J(f"(()=>{{const n=NP.find(n=>n.k==='{n}');P.x=n.x+26;P.y=n.y+30;pausa=false}})()"); W(500); s(); f.locator('#C').tap(); W(500); s(); print('missão:',f.locator('#fala').inner_text().replace('\n',' | ')[:420]); J("fecha()")
        J(f"S.q.dg_{k}={{s:'a',n:0}}"); J(f"entraDG('dg_{k}',{{m:id,x:Math.round(P.x),y:Math.round(P.y)}},0)"); W(5500); print('dentro',J("[id,MB.length,M.w,M.h,M.salas.length,MB.find(m=>m.fim).nome,B.mapa[id].sp.length]"))
        print('caminho',J("""(()=>{const g=M.g,w=M.gw,k=M.mask,s=[Math.floor(P.y/g)*w+Math.floor(P.x/g)],v=new Set(s);while(s.length){const a=s.pop();for(const d of[1,-1,w,-w]){const n=a+d;if(k[n]==='1'&&!v.has(n)){v.add(n);s.push(n)}}}const ok=(x,y)=>{for(let r=0;r<4;r++)for(let i=-r;i<=r;i++)for(let j=-r;j<=r;j++)if(v.has((Math.floor(y/g)+j)*w+Math.floor(x/g)+i))return 1;return 0};return[M.salas.map(q=>ok(q[0],q[1])),MB.filter(m=>!ok(m.x,m.y)).length]})()""")); s()
        J("(()=>{const m=MB.find(m=>m.fim);MB=[m];P.x=m.x+30;P.y=m.y+120;[P.x,P.y]=perto(P.x,P.y);P.d=4;m.st='caca';m.hp=m.mhp*.45;P.hp=vmax();window.H0=vmax;P.inv=1e9;m.pz=0})()")
        for i in range(4):
            J(f"(()=>{{const m=MB.find(m=>m.fim);MB=MB.filter(o=>o.fim);m.ns={i-1};chLimpa();chLanca(m);P.inv=1e9;P.hp=vmax()}})()"); J("PASSA(.95)"); s(); J("PASSA(1.6)")
        J("Math.r0=Math.random;Math.random=()=>.05;(()=>{const m=MB.find(m=>m.fim);chLimpa();P.x=m.x-34;P.y=m.y;P.d=2;P.st='idle';P.cd.fill(0);m.st='caca';m.hp=1;pausa=false;golpe(0)})()"); W(800); J("Math.random=Math.r0"); W(2600); s(); print('morto',J("[S.inv.filter(i=>/^fr_/.test(i[0])).join(),!!BAU,S.dgr&&S.dgr.fr]")); J("abreBau()"); W(600); print('baú',J("[S.st.dg,S.inv.map(i=>i[0]).join()]")); c.close()
    print('erros',er); b.close()
finally: sv.kill()
W=Image.new('RGB',(4*844,-(-len(A)//4)*390)); [W.paste(Image.open(x).convert('RGB').resize((844,390),Image.LANCZOS),(i%4*844,i//4*390)) for i,x in enumerate(A)]; W.resize((W.width*5//8,W.height*5//8),Image.LANCZOS).save('/tmp/RC.png')
