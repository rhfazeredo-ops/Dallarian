# foto do mapa inteiro como o jogo monta (peças somadas, gente) com a colisão em vermelho. python3 mapa.py <mapa> <saida>
import subprocess,time,sys,base64
from playwright.sync_api import sync_playwright
m,OUT=sys.argv[1:3]; PT=8910+hash(m)%60
sv=subprocess.Popen(['python3','-m','http.server',str(PT),'-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':844,'height':390}).new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300]))
    pg.goto(f'http://localhost:{PT}/index.html'); pg.evaluate(f"localStorage.pa40_save=JSON.stringify({{lv:30,mapa:'{m}',q:{{}}}})"); pg.reload(); pg.wait_for_timeout(800); pg.click('#jg'); pg.wait_for_timeout(7000); f=pg.frames[-1]
    d=f.evaluate("""()=>{const c=document.createElement('canvas');c.width=M.w;c.height=M.h;const h=c.getContext('2d');h.drawImage(I[id+'_fundo'],0,0);const L=[...M.pecas.map(p=>[p[6],0,p]),...NP.map(n=>[n.y,1,n])].sort((a,b)=>a[0]-b[0]);for(const[,t,p]of L){if(t){const s=CELULA(p.sp);h.drawImage(I[p.sp],p.bicho&&p.sp.startsWith('mt_')?8*s[0]:0,p.d*s[0],s[0],s[0],p.x-s[0]/2,p.y-s[2],s[0],s[0])}else h.drawImage(I[p[8]||id+'_frente'],p[0],p[1],p[4],p[5],p[2],p[3],p[4],p[5])}
     h.fillStyle='#ff000066';for(let i=0;i<M.mask.length;i++)if(M.mask[i]!=='1')h.fillRect(i%M.gw*M.g,(i/M.gw|0)*M.g,M.g,M.g);return c.toDataURL('image/png')}"""); open(OUT,'wb').write(base64.b64decode(d.split(',')[1])); print(er); b.close()
finally: sv.kill()
