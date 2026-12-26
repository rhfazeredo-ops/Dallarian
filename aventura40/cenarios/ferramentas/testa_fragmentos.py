import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8829','-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); er=[]; O=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for cl,w,a,sv_ in(('arqueiro',915,412,"inv:[['fr_arqueiro_branco',10],['fr_arqueiro_fenix',6],['pocao',3]]"),('orc',740,360,"fr:{orc_carmesim:9,orc_ossos:3}"),('paladino',844,390,"fr:{paladino_tita:12}")):
      K='pa40_save'+('' if cl=='paladino' else '_'+cl)
      c=b.new_context(viewport={'width':w,'height':a},device_scale_factor=2,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda m:m.type=='error' and er.append(m.text[:200])); W=pg.wait_for_timeout
      pg.goto('http://localhost:8829/index.html'); pg.evaluate(f"localStorage.{K}=JSON.stringify({{lv:30,mapa:'campos',q:{{}},{sv_}}});localStorage.pa40_ultimo='\"{cl}\"'"); pg.reload(); W(700); pg.tap('#jg'); W(6500); f=pg.frames[-1]
      print(cl,f.evaluate("JSON.stringify([S.fr,S.skf,S.inv])"))
      if cl=='orc': f.evaluate("ganhaFrag('fr_orc_carmesim');0"); W(400); pg.screenshot(path=f'/tmp/s{len(O)}.png'); O.append(f'/tmp/s{len(O)}.png'); W(5000)
      f.evaluate("abreColecao(0);0"); W(1500); pg.screenshot(path=f'/tmp/s{len(O)}.png'); O.append(f'/tmp/s{len(O)}.png')
      k={'arqueiro':'arqueiro_fenix','orc':'orc_carmesim','paladino':'paladino_tita'}[cl]
      f.locator(f'.pt_ .pb:has(img[src*="{k}_"])').tap(); W(900); pg.screenshot(path=f'/tmp/s{len(O)}.png'); O.append(f'/tmp/s{len(O)}.png')
      if cl=='orc': f.locator('.pn_ button').tap(); W(700); pg.screenshot(path=f'/tmp/s{len(O)}.png'); O.append(f'/tmp/s{len(O)}.png'); print(f.evaluate("JSON.stringify([S.fr,S.skf])"),f.locator('.pn_').inner_text()); f.locator('.pn_ button').tap(); W(1500); print(f.evaluate("HEROI.art[roupa()]"))
      if cl=='arqueiro': f.evaluate("abreColecao(0);fechaJan();abreBolsa();0"); W(500); pg.screenshot(path=f'/tmp/s{len(O)}.png'); O.append(f'/tmp/s{len(O)}.png')
      print(f.evaluate("(()=>{const v={};for(let i=0;i<6000;i++){S.dgr={d:'dg_arena',t:Date.now(),h:0};S.fr={};sorteiaFrag('dg_arena');sorteiaFrag('dg_arena');const k=Object.keys(S.fr);if(k.length>1)v.DOIS=1;k.forEach(x=>v[x]=(v[x]||0)+1)}return JSON.stringify(v)})()"))
      c.close()
    print(er); b.close()
finally: sv.kill()
o=Image.new('RGB',(1860,430*((len(O)+1)//2)))
for i,f in enumerate(O): a=Image.open(f).convert('RGB'); a.thumbnail((920,425),Image.LANCZOS); o.paste(a,(i%2*930,i//2*430))
o.save('/tmp/w.png')
