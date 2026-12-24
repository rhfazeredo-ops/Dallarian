import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8788','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; A=[]
L=sys.argv[1:] or 'ribeira cidade porto lunaria folhaurea rakkgor amanhecer sahrim'.split()
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto('http://localhost:8788/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:22,mapa:'folhaurea',q:{},teste:1});localStorage.pa40_ultimo='\"paladino\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(7000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    J("window.PASSA=(s)=>{pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des()}")
    for m in L:
        J(f"vai('{m}')"); W(4500)
        r=J("(()=>{const t=TEMPLO[id],r=BARRACA[id],d=M.portas.find(p=>p[2]==='templo'||p[2]==='catedral'),v=NP.find(n=>n.k==='art_'+id);const L=[];const p0=[P.x,P.y];const ok=(x,y)=>livre(x,y);return{m:id,porta:d,portaLivre:ok(d[0],d[1]+10),vend:v&&[v.x,v.y,ok(v.x,v.y+20),!escondido(v.x,v.y)],portas:B.mapa[id].portas,anjo:ANJO&&[ANJO.x,ANJO.y],livreAnjo:ok(ANJO.x,ANJO.y+30),esc:NP.filter(n=>escondido(n.x,n.y)).map(nomeNpc),desl:B.loj['art_'+id].length}})()"); print(r)
        for a in('d','v','a'):
            J("(()=>{const d=M.portas.find(p=>p[2]==='templo'||p[2]==='catedral'),v=NP.find(n=>n.k==='art_'+id);const q={d:[d[0]+30,d[1]+40],v:[v.x+30,v.y+44],a:[ANJO.x+60,ANJO.y+40]}['%s'];[P.x,P.y]=perto(q[0],q[1]);cx=P.x-VW/2;cy=P.y-VH/2;PASSA(.6)})()"%a); W(200); fn=f'/tmp/vl_{m}_{a}.png'; pg.screenshot(path=fn); A.append(fn)
    J("vai('campos')"); W(4000); print('erros',er); b.close()
finally: sv.kill()
n=len(L); X=Image.new('RGB',(3*700,n*315))
for i,a in enumerate(A): X.paste(Image.open(a).convert('RGB').resize((700,315),Image.LANCZOS),(i%3*700,i//3*315))
X.save('/tmp/VL.png')
