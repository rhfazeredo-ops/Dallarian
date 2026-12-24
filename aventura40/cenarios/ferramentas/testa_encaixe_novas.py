# monta cada bicho nas 8 direções e fotografa correndo; depois voa nos três
import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8790','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url))
    R=['redea_varano_areia','redea_varano_folha','redea_varano_rubro','redea_varano_safira','redea_cervo_musgo','redea_cervo_aurora','redea_cervo_brasa','redea_cervo_lua']
    pg.goto('http://localhost:8790/index.html'); pg.evaluate("R=>{localStorage.pa40_save_druida=JSON.stringify({lv:33,mapa:'campos',ou:999999,mts:R,mt:R[0],voo:['ribeira','trigais','lunaria','rakkgor','cidade']});localStorage.pa40_ultimo='\"druida\"'}",R); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(400); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]; f.evaluate("JOGO.MB.length=0"); W=Image.new('RGB',(8*230,8*230))
    f.evaluate("""()=>{const a=document.createElement('canvas');a.width=8*230;a.height=8*230;a.id='prova';document.body.append(a);window.PR_=a.getContext('2d');PR_.imageSmoothingEnabled=false;PR_.fillStyle='#608248';PR_.fillRect(0,0,1840,1840)}""")
    for i,r in enumerate(R):
        f.evaluate("""async([i,r])=>{let k,b;if(i<9){const[a,c]=MTIDX[B.it[r].mt];b=a;k=await folha(a,MONT[a][c]);await folha(a+'_f',MONT[a][c])}else{b=r+'_v';k=await folha(b);await folha(b+'_f')}const c=CEL[k.split('|')[0]]; for(let d=0;d<8;d++){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,230,230);g.fillStyle='#608248';g.fillRect(0,0,230,230);g.imageSmoothingEnabled=false;cavaleiro(k,c,c[2],[1,4,2,5][d%4],d,115,170,0,b);PR_.drawImage(g.canvas,0,0,230,230,d*230,i*230,230,230)}}""",[i,r])
    d=f.evaluate("document.getElementById('prova').toDataURL('image/png')"); import base64; open('/tmp/V2.png','wb').write(base64.b64decode(d.split(',')[1])); print('erros',er); b.close()
finally: sv.kill()
