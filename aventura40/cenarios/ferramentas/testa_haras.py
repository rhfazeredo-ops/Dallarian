# missões dos vendedores escondidos de ponta a ponta, compra, reputação e conquistas
import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8853','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('response',lambda r:r.status>399 and er.append(r.url[-60:])); W=pg.wait_for_timeout
    pg.goto('http://localhost:8853/index.html'); pg.evaluate("localStorage.pa40_save=JSON.stringify({lv:55,mapa:'cidade',ou:9999999,q:{}})"); pg.reload(); W(900); pg.tap('#jg'); W(8000); f=pg.frames[-1]
    for k,m in(('leao','savana'),('aranha','bosque'),('vassoura','charco'),('urso','cume'),('raptor','selva'),('morto','ossos')):
      f.evaluate("m=>vai(m,{})",m); W(1300); r=[]
      for i in(1,2):
        r.append(f.evaluate("""([k,i])=>{const q=mis('hr_'+k+i),n=NP.find(n=>n.k===q.de);P.inv=999;const t=[!!n,livreQ(q),MISS.find(z=>z.de===n.k&&livreQ(z))===q,povoQ(q)];S.q[q.id]={s:'a',n:0};for(let j=0;j<60&&!pronta(q);j++)anda(q.o.k,q.o.b);t.push(pronta(q),S.q[q.id].n);entrega(q,n);return JSON.stringify(t)}""",[k,i])); W(300); f.locator('#fala button').first.tap(); W(2600 if i==2 else 700); f.evaluate("fecha&&conv&&fecha()")
      r.append(f.evaluate("""([k])=>{const v=NP.find(n=>n.k==='hr_'+k);if(!v)return'SEM VENDEDOR';const L=B.loj['hr_'+k];return[id,comoMont(L[0][0]),L.map(z=>B.it[z[0]].n+' '+z[1])].join(' | ')}""",[k])); print(k,r)
      f.evaluate("k=>{abreLoja('hr_'+k)}",k); W(300); f.locator('.li').nth(1).tap(); W(200); f.locator('.bd button').first.tap(); W(300); print('  comprou',f.evaluate("S.mts.slice(-1)[0]")); f.evaluate("fechaJan()")
    print(f.evaluate("JSON.stringify(S.rep)"))
    f.evaluate("abreLoja('kharn')"); W(300); f.locator('.li').nth(4).tap(); W(200); print('gor sem reputação:',f.locator('.li').nth(4).inner_text().replace('\n',' / ')); f.locator('.bd button').first.tap(); print(f.evaluate("S.mts.includes('redea_gor_negro')")); f.evaluate("fechaJan();for(const p in POVOS)ganhaRep(p,10000);DG0.forEach(d=>{(S.st.dgh=S.st.dgh||{})[d]=1});MUNDIAIS.forEach(k=>S.st.ch[k]=1);MISS.filter(q=>!q.p&&!/^(hs_|dg)/.test(q.id)).slice(0,160).forEach(q=>S.q[q.id]={s:'d'});vejaConq();vejaConq()"); W(3500); print(f.evaluate("JSON.stringify([S.mts,Object.keys(S.conq)])"))
    f.evaluate("abreLoja('kharn')"); W(300); f.locator('.li').nth(7).tap(); W(200); f.locator('.bd button').first.tap(); W(200); print('gor herói:',f.evaluate("S.mts.includes('redea_gor_claro')"),f.locator('.li').nth(7).inner_text().replace('\n',' / ')); f.evaluate("fechaJan()")
    f.evaluate("vai('campos',{})"); W(1500); f.evaluate("S.mt='redea_vassoura_asa';montado=null;monta()"); W(600); print('montado',f.evaluate("JSON.stringify(montado)")); f.evaluate("P.st='run';P.mx=1;0"); W(500); pg.screenshot(path='/tmp/m.png'); print(er); b.close()
finally: sv.kill()
