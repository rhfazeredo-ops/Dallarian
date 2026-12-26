# mede e fotografa cada habilidade do chefe: python3 ch1.py <dg> <chefe> [n]
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
D,K=sys.argv[1:3]; PT=8800+hash(K)%90; sv=subprocess.Popen(['python3','-m','http.server',str(PT),'-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=1.5,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); W=lambda t:pg.wait_for_timeout(t)
    pg.goto(f'http://localhost:{PT}/index.html'); pg.evaluate("localStorage.pa40_save_orc=JSON.stringify({lv:55,mapa:'campos',q:{}});localStorage.pa40_ultimo='\"orc\"'"); pg.reload(); pg.tap('#go'); W(400); pg.tap('#jg'); W(6000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    J("for(const k in MOBS){const f=MOBS[k].f;if(/^ch_/.test(f)&&!CEL[f])CEL[f]=CEL.ch_grosk,CEL[f+'_h']=CEL.ch_grosk_h}"); J(f"vai('{D}')"); W(5000); J(f"(()=>{{const m=MB.find(m=>m.k==='{K}');window.CH=m;const o=MB.find(z=>!z.B.ch);o.guarda=1;o.x=o.ox=P.x;o.y=o.oy=P.y;o.hp=1e9;MB=[m,o];P.x=m.x+10;P.y=m.y+120;[P.x,P.y]=perto(P.x,P.y);m.pz=99;m.st='caca';apanha=()=>{{window.HI=(window.HI||0)+1}}}})()"); W(300)
    n=J(f"MAG['{K}'].length"); L=[]
    # laço manual: passos fixos para fotos exatas
    J("document.querySelectorAll('.bt,#hab,#botoes,#joy').forEach(e=>e.style.opacity=.25)"); J("window.pausa_=1;pausa=true"); J("window.PASSA=(s)=>{for(let i=0;i<Math.round(s*60);i++){P.hp=vmax();upd(1/60)}des()}")
    for i in range(n):
        J("CH.hp=CH.mhp*.45;CH.x=CH.ox;CH.y=CH.oy;CH.st='caca';CH.H=null;chLimpa();[P.x,P.y]=perto(CH.x+(%d%%2?120:20),CH.y+(%d%%2?40:110));CH.ns=%d;HI=0;MB=MB.filter(m=>m===CH||m.guarda);chLanca(CH)"%(i,i,i-1)); d=J("CH.H.d"); print(K,J("CH.H.s.n"),end=' '); t=0
        for q in(.55,1.02,1.18,1.7): J(f"PASSA({d*q-t})"); t=d*q; fn=f'/tmp/h_{K}_{len(L)}.png'; pg.screenshot(path=fn); L.append(fn)
        J("PASSA(3)"); print('acertos',J("HI"),end=' | ')
    print(er); b.close()
finally: sv.kill()
S=[Image.open(x).convert('RGB') for x in L]; w,h=S[0].size; w//=2;h//=2; M=Image.new('RGB',(w*4,h*(len(S)//4)))
for i,a in enumerate(S): M.paste(a.resize((w,h),Image.LANCZOS),(i%4*w,i//4*h))
M.save(f'/tmp/H_{K}.png')
