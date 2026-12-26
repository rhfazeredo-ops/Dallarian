# os 6 vendedores escondidos: antes e depois da missão
import subprocess,time,json,sys
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8852','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]; O=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':915,'height':412},device_scale_factor=1,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url[-60:])); W=pg.wait_for_timeout
    pg.goto('http://localhost:8852/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:60,mapa:'cidade',ou:9999999,q:{},mts:['redea_castanho'],mt:'redea_castanho'})"); pg.reload(); W(900); pg.tap('#jg'); W(8000); f=pg.frames[-1]
    for k,m in(('leao','savana'),('aranha','bosque'),('vassoura','charco'),('urso','cume'),('raptor','selva'),('morto','ossos')):
      for fase in(0,1):
        f.evaluate("([k,fase])=>{delete S.q['hr_'+k+'1'];delete S.q['hr_'+k+'2'];if(fase){S.q['hr_'+k+'1']={s:'d'};S.q['hr_'+k+'2']={s:'d'}}}",[k,fase]); f.evaluate("m=>vai(m,{})",m); W(1500)
        r=f.evaluate("""([m,k])=>{const E=ESTAB[m][0],q=NP.find(n=>n.k==='hr_q'+k),v=NP.find(n=>n.k==='hr_'+k),b=NP.find(n=>n.bicho);MB.length=0;const p=perto(E[0]-60,E[1]+110);P.x=p[0];P.y=p[1];P.inv=999;
          const G=M.g,L=(i,j)=>i>=0&&j>=0&&i<M.gw&&M.mask[j*M.gw+i]==='1',ini=perto(...M.inicio),v0=new Uint8Array(M.mask.length),F=[[ini[0]/G|0,ini[1]/G|0]];while(F.length){const[i,j]=F.pop();for(const[a,c]of[[1,0],[-1,0],[0,1],[0,-1]])if(L(i+a,j+c)&&!v0[(j+c)*M.gw+i+a]){v0[(j+c)*M.gw+i+a]=1;F.push([i+a,j+c])}}
          const al=n=>n&&(()=>{for(let a=-5;a<6;a++)for(let c=-5;c<6;c++)if(v0[((n.y/G|0)+c)*M.gw+(n.x/G|0)+a])return 1;return 0})();return[q&&[q.x|0,q.y|0,al(q)],v&&[v.x|0,v.y|0,al(v)],b&&b.bicho]}""",[m,k]); print(k,fase,r); W(900)
        pg.screenshot(path=f'/tmp/k_{k}{fase}.png'); O.append(f'/tmp/k_{k}{fase}.png')
    print(er); b.close()
finally: sv.kill()
o=Image.new('RGB',(1840,418*6))
for i,f in enumerate(O): o.paste(Image.open(f).convert('RGB'),(i%2*920,i//2*418))
o.save('/tmp/v.png')
