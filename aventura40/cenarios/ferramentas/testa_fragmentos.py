# fragmentos: sorteio, um por entrada, contador, combinar skin e montaria, coleção. python3 fr.py [classe]
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
CL=sys.argv[1] if len(sys.argv)>1 else 'xama'; K='pa40_save'+('' if CL=='paladino' else '_'+CL)
sv=subprocess.Popen(['python3','-m','http.server','8796','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url)); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:300])); W=lambda t:pg.wait_for_timeout(t)
    def s(): f_=f'/tmp/fr_{len(A)}.png'; pg.screenshot(path=f_); A.append(f_)
    pg.goto('http://localhost:8796/index.html'); pg.evaluate(f"localStorage.{K}=JSON.stringify({{lv:28,mapa:'campos'}});localStorage.pa40_ultimo='\"{CL}\"'"); pg.reload(); pg.tap('#go'); W(500); s(); pg.tap('#jg'); W(8000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
    print('chance',J("(()=>{const o={};for(const d of ['dg_minas','dg_arena','dg_observatorio','dg_covil']){let n=0;const v={};const R=recado,S0=salva;for(let i=0;i<4000;i++){S.inv=[];S.dgr={d,t:Date.now(),h:0};sorteiaFrag(d);sorteiaFrag(d);if(S.inv.length>1)v.DOIS=1;for(const[k]of S.inv){n++;v[k]=(v[k]||0)+1}}o[d]=[n/4000,v]}S.inv=[];S.dgr=null;return JSON.stringify(o)})()"))
    J("document.querySelectorAll('#recado').forEach(e=>e.remove());pausa=false"); 
    kf=J("Object.keys(B.it).find(k=>B.it[k].ty==='frag'&&B.it[k].fs)||null"); print('frag de skin',kf)
    J("ganhaFrag('fr_redea_cervo_lua',14);ganhaFrag('fr_redea_varano_rubro',3)"); W(500); s()
    if kf: J(f"ganhaFrag('{kf}',9)")
    J("abreBolsa()"); W(500); f.locator('.gr .sl u',has_text='14/15').first.click(); W(300); s()
    J("fechaJan();ganhaFrag('fr_redea_cervo_lua')"); 
    if kf: J(f"ganhaFrag('{kf}')")
    W(300); s(); J("abreBolsa()"); W(300); f.locator('.sl.pronto').first.click(); W(300); s(); f.locator('button',has_text='Combinar').click(); W(500); s(); print('montaria',J("[S.mts.join(),S.inv.map(i=>i.join('x')).join()]"))
    if kf: f.locator('.sl.pronto').first.click(); W(200); f.locator('button',has_text='Combinar').click(); W(600); s(); print('skin',J("[JSON.stringify(S.skf),HEROI.sp.map((_,i)=>podeSkin(i))]"))
    J("fechaJan();abreColecao(0)"); W(900); s(); J("fechaJan();abreColecao(1)"); W(3500); f.locator('.mo').nth(17).scroll_into_view_if_needed(); f.locator('.mo').nth(19).tap(); W(300); s(); f.locator('.mo').nth(24).scroll_into_view_if_needed(); f.locator('.mo').nth(24).tap(); W(300); s()
    print('erros',er); b.close()
finally: sv.kill()
w=Image.new('RGB',(1688,390*((len(A)+1)//2))); [w.paste(Image.open(x).convert('RGB').resize((844,390),Image.LANCZOS),(i%2*844,i//2*390)) for i,x in enumerate(A)]; w.save('/tmp/FR.png')
