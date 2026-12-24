import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8807','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[];A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True).new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url)); pg.goto('http://localhost:8807/index.html')
    pg.evaluate("localStorage['pa40_save']=JSON.stringify({lv:22,mapa:'pradaria',ou:123456,q:{},teste:1,roupa:1});localStorage.pa40_ultimo=JSON.stringify('paladino')"); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(700)
    def s(): fn=f'/tmp/mo_{len(A)}.png'; pg.screenshot(path=fn); A.append(fn)
    s(); pg.tap('#jg'); pg.wait_for_timeout(8000); J=pg.frames[-1].evaluate
    J("['dga_inverno_h_1','dga_forja_h_0','dga_tumba_h_0','dga_tecela_3','dga_colmeia_h_3','dga_arena_h_1','bolsa_couro','dga_coral_h_1','dga_abadia_0','dga_cidadela_h_3'].forEach(k=>ganha(k,1,1));daHA(0);daHA(1);abreBolsa()"); pg.wait_for_timeout(400); s()
    J("document.querySelectorAll('.gr:last-of-type .sl')[0]"); J("fechaJan();const k=Object.keys(B.loj).find(k=>B.loj[k].length>4&&GENTE[k]);abreLoja(k)"); pg.wait_for_timeout(300); s(); J("document.querySelector('.li').click()"); pg.wait_for_timeout(200); s()
    J("fechaJan();S.eq=[null,null,null,null,null,null];const m=MB[0];m.x=P.x+40;m.y=P.y;num(P.x+60,P.y-30,'+'+moeda(12345),'#ffd98a');num(P.x-60,P.y-30,'+'+moeda(105),'#ffd98a');diz('+'+moeda(20503),'#ffd98a');des();pausa=true"); s()
    J("pausa=false;abreMenu()"); pg.wait_for_timeout(300); s()
    print(er); b.close()
finally: sv.kill()
W=Image.new('RGB',(2*1000,3*462)); [W.paste(Image.open(x).convert('RGB').resize((1000,462),Image.LANCZOS),(i%2*1000,i//2*462)) for i,x in enumerate(A)]; W.save('/tmp/MO.png')
