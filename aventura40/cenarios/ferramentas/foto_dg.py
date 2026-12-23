# foto provisória de cada masmorra: sala do chefe com o chefe, 640x360
import subprocess,time,base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageEnhance
O='/home/claude/dallarian/aventura/jogo/img/dg/'; os.makedirs(O,exist_ok=True)
sv=subprocess.Popen(['python3','-m','http.server','8794','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':640,'height':360},device_scale_factor=1,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:200]))
    pg.goto('http://localhost:8794/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:60,mapa:'campos'})"); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(400); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]; f.evaluate("window.PULA=1")
    for d in f.evaluate("Object.keys(B.dg)"):
        f.evaluate(f"JOGO.vai('{d}')"); pg.wait_for_timeout(3500); f.evaluate("(()=>{const s=M.salas[5],m=MB.find(m=>m.fim),L=MB.filter(m=>m!==m.fim&&!m.fim).slice(0,4);P.x=s[0];P.y=s[1]+12;P.fan=0;m.x=m.ox=s[0];m.y=m.oy=s[1]+20;m.d=0;m.lv=1;L.forEach((q,i)=>{q.x=q.ox=s[0]+[-120,120,-190,190][i];q.y=q.oy=s[1]+[46,46,4,4][i];q.d=[1,7,1,7][i]});MB=[m,...L];MB.forEach(m=>{m.st='para';m.nome=''});P.inv=1e9;window.txt0=txt;pausa=true})()")
        r=f.evaluate("""()=>{const c=document.createElement('canvas');c.width=640;c.height=360;const h=c.getContext('2d');h.imageSmoothingEnabled=false;const z=1.5,x0=P.x-640/z/2,y0=P.y-28-360/z/2,L=[...M.pecas.map(p=>[p[6],0,p]),...MB.map(m=>[m.y,1,m])].sort((a,b)=>a[0]-b[0]);h.fillStyle=M.cor||'#0b0810';h.fillRect(0,0,640,360);h.setTransform(z,0,0,z,-x0*z,-y0*z);h.drawImage(I[id+'_fundo'],0,0);for(const[,t,o]of L){if(!t)h.drawImage(I[id+'_frente'],o[0],o[1],o[4],o[5],o[2],o[3],o[4],o[5]);else{const c=CELULA(o.sp),s=c[0];h.fillStyle='#0005';h.beginPath();h.ellipse(o.x,o.y,s*.13,s*.07,0,0,7);h.fill();h.drawImage(I[o.sp],0,o.d*s,s,s,o.x-s/2,o.y-c[2],s,s)}}return c.toDataURL('image/png')}""")
        a=Image.open(io.BytesIO(base64.b64decode(r.split(',')[1]))).convert('RGB'); v=Image.radial_gradient('L').resize((900,620)).crop((130,130,770,490)); a=Image.composite(Image.new('RGB',a.size,(12,8,20)),a,v.point(lambda q:int(max(0,q-70)*1.1))); a.save(O+d+'.jpg',quality=88)
    print('erros',er); b.close()
finally: sv.kill()
W=Image.new('RGB',(1290,1100))
for i,n in enumerate(sorted(os.listdir(O))): W.paste(Image.open(O+n).resize((320,180)),(i%4*323,i//4*183))
W.crop((0,0,1290,732)).save('/tmp/DG.png')
