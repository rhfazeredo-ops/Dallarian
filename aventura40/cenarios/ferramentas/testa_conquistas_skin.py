# Raid vencida libera a skin Carmesim do herói; todas as dungeons, a Estelar
import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8803','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1); er=[]; A=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    def abre(cl):
        c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); K='pa40_save'+('' if cl=='paladino' else '_'+cl)
        pg.goto('http://localhost:8803/index.html'); pg.evaluate("([k,c])=>{localStorage[k]=JSON.stringify({lv:60,mapa:'pradaria',q:{}});localStorage.pa40_ultimo=JSON.stringify(c)}",[K,cl]); pg.goto('http://localhost:8803/mundo40/jogo.html'); pg.wait_for_timeout(7000); return pg
    def s(pg): f=f'/tmp/rd{len(A)}.png'; pg.screenshot(path=f); A.append(f)
    def ve(pg,q,J):
        s(pg); J("abreColecao()"); pg.wait_for_timeout(700); s(pg); J("abreConq()"); pg.wait_for_timeout(300); pg.locator('.cq',has_text=q).click(); pg.wait_for_timeout(300); s(pg)
    for cl in('paladino','sacerdotisa'):
        pg=abre(cl); J=pg.evaluate; a=J("[1,2,3].map(podeSkin)"); J("abreColecao()"); pg.wait_for_timeout(700); s(pg); J("fechaJan();vai('dg_covil')"); pg.wait_for_timeout(6000); print(cl,'antes',a,J("id"))
        for k in J("MB.filter(m=>m.B.ch).map(m=>m.k)"): J("k=>{const m=MB.find(m=>m.k===k);m.hp=1;fere(m,1,0,0)}",k); pg.wait_for_timeout(700); print('  ',k,J("[1,2,3].map(podeSkin)"),J("S.conq.raid||0"))
        pg.wait_for_timeout(4000); print('  aviso',J("$('log').innerText")); ve(pg,'Vitória Carmesim',J); J("salva()"); pg.reload(); pg.wait_for_timeout(6000); print('  recarregou',J("[1,2,3].map(podeSkin)"))
    pg=abre('paladina'); J=pg.evaluate; J("Object.keys(B.dg).filter(d=>!ehRaid(d)).slice(0,11).forEach(d=>S.st.dg[d]=1);vejaConq()"); print('11 dungeons',J("podeSkin(2)")); J("vai('dg_cidadela')"); pg.wait_for_timeout(6000)
    J("(()=>{const m=MB.find(m=>m.k==='dgb_cidadela');m.hp=1;fere(m,1,0,0)})()"); pg.wait_for_timeout(4500); print('12 dungeons',J("podeSkin(2)"),J("$('log').innerText"),'raid',J("S.conq.raid||0")); ve(pg,'Céu Estelar',J); b.close()
finally: sv.kill(); print('erros',er)
W=Image.new('RGB',(4*633,3*292)); [W.paste(Image.open(f).convert('RGB').resize((633,292)),(i%4*633,i//4*292)) for i,f in enumerate(A)]; W.save('/tmp/rd.png')
