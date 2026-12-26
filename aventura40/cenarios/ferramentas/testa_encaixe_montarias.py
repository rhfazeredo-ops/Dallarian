# cada montaria com o herói nas 8 direções (corrida e parado). python3 testa_encaixe_montarias.py <heroi> <saida.png> chave1 chave2 ...
import subprocess,time,sys,base64
from playwright.sync_api import sync_playwright
H,OUT,R=sys.argv[1],sys.argv[2],sys.argv[3:]; PT=8860+hash(OUT)%50
sv=subprocess.Popen(['python3','-m','http.server',str(PT),'-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url))
    K='pa40_save'+('' if H=='paladino' else '_'+H)
    pg.goto(f'http://localhost:{PT}/index.html'); pg.evaluate(f"localStorage.{K}=JSON.stringify({{lv:33,mapa:'ribeira',q:{{}},mts:['redea_castanho'],mt:'redea_castanho'}});localStorage.pa40_ultimo='\"{H}\"'"); pg.reload(); pg.wait_for_timeout(800); pg.tap('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]; f.evaluate("pausa=true"); pg.wait_for_timeout(300)
    f.evaluate("""n=>{const a=document.createElement('canvas');a.width=8*230;a.height=n*200;a.id='prova';document.body.append(a);window.PR_=a.getContext('2d');PR_.fillStyle='#608248';PR_.fillRect(0,0,1840,n*200)}""",len(R))
    for i,r in enumerate(R): f.evaluate("""async([i,r])=>{const k='mt_'+r;await folha(k);await folha(k+'_f');const c=CEL[k];for(let d=0;d<8;d++){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,230,200);g.fillStyle='#608248';g.fillRect(0,0,230,200);g.imageSmoothingEnabled=false;cavaleiro(k,c,c[2],d%2?[1,4,2,6][d>>1]:[8,3,8,6][d>>1],d,115,155,0,k);PR_.drawImage(g.canvas,0,0,230,200,d*230,i*200,230,200)}}""",[i,r])
    d=f.evaluate("document.getElementById('prova').toDataURL('image/png')"); open(OUT,'wb').write(base64.b64decode(d.split(',')[1])); print('erros',er); b.close()
finally: sv.kill()
