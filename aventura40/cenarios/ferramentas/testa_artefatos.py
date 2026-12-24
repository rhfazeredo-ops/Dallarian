# artefatos de herói: python3 ha.py [classes]. Compara sem x com cada artefato e tira foto do efeito.
import subprocess,time,sys
from playwright.sync_api import sync_playwright
from PIL import Image
T={ # classe: (épico: habilidade, passos), (lendário)
'paladino':((5,1.2),(3,2.2)),'xama':((1,1.2),(2,4)),'druida':((2,4),(3,3.4)),'orc':((2,.8),(3,2)),'arqueiro':((0,3.6),(1,1.8)),'paladina':((3,3),(2,9.5)),'arcano':((2,2),(3,5)),'sacerdotisa':((2,.8),(3,6)),'maga':((0,3.6),(1,2.6)),'bruxo':((2,3.5),(2,3)),'gelo':((1,2.6),(4,2)),'feral':((3,1),(1,.5))}
CL=sys.argv[1:] or list(T); er=[];A=[]
sv=subprocess.Popen(['python3','-m','http.server','8806','-d','/home/claude/dallarian/aventura/jogo'],stdout=-3,stderr=-3); time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for cl in CL:
      c=b.new_context(viewport={'width':844,'height':390},device_scale_factor=1,has_touch=True,is_mobile=True); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(cl+' '+str(e)[:300])); pg.goto('http://localhost:8806/index.html')
      pg.evaluate("localStorage['pa40_save%s']=JSON.stringify({lv:22,mapa:'pradaria',q:{},teste:1,roupa:1});localStorage.pa40_ultimo=JSON.stringify('%s')"%('' if cl=='paladino' else '_'+cl,cl)); pg.reload(); pg.tap('#go'); pg.wait_for_timeout(700); pg.tap('#jg'); pg.wait_for_timeout(8000); f=pg.frames[-1]; J=lambda x:f.evaluate(x)
      J("""(()=>{pausa=true;MB=MB.slice(0,4);[P.x,P.y]=perto(M.w/2-40,M.h/2);window.P0=[P.x,P.y];Math.random0=Math.random;
        window.TST=(eq,b,s,mata,foto)=>{S.eq=[eq,null,null,null,null,null];recalc();limpaHab();if(typeof TSA!=='undefined')TSA=null;if(typeof TOT!=='undefined')TOT=null;P.esc=P.esr=null;P.av=0;P.st='idle';P.fan=0;P.nat=0;[P.x,P.y]=P0;P.d=2;P.mx=P.my=0;P.cd.fill(0);P.mp=mmax();P.hp=vmax()*.3;P.inv=99;S.st.k=0;P.haf=0;P.tri=0;
          MB.forEach((o,i)=>{Object.assign(o,{hp:mata&&i===0?1:99999,mhp:99999,dm:0,at:0,fr:0,gel:0,vx:0,vy:0,qm:0,co:0,mj:0,sg:0,st:'caca',x:P0[0]+70+i*34,y:P0[1]-14+i*16,mo:99});o.ox=o.x;o.oy=o.y});
          const h0=P.hp;let n=0,mx=0;pausa=false;const q=Math.round(s*60),R=[];if(CLASSE==='feral'&&b===3)golpe(1);for(let i=0;i<q;i++){if(i===6||b===0&&P.st!=='atk')golpe(b);P.inv=99;for(const o of MB)if(o.gel>0)n++;upd(1/60);if(foto&&i===Math.round(q*foto)){des();pausa=true;return 0}}des();pausa=true;
          return{dano:Math.round(MB.reduce((a,o)=>a+(o.mhp-o.hp),0)-(mata?99998:0)),cura:Math.round(P.hp-h0),gelado:n,cd:P.cd.map(x=>+x.toFixed(1)).join(' '),almas:typeof ALM!=='undefined'?ALM.length:0,plantas:typeof PLA!=='undefined'?PLA.length:0}}})()""")
      for i,(hb,s) in enumerate(T[cl]):
        k='hr_%s_%s'%(cl,'el'[i]); mata='true' if (cl=='feral' and i==0) or (cl=='bruxo' and i==1) else 'false'
        r=[J(f"TST({x},{hb},{s},{mata})") for x in('null',f"'{k}'")]; pg.wait_for_timeout(900); print(cl,'el'[i],J(f"B.it['{k}'].n"),'\n   sem',r[0],'\n   com',r[1],flush=True)
        for q in(.55,.85): J(f"TST('{k}',{hb},{s},{mata},{q})"); pg.wait_for_timeout(60); fn=f'/tmp/ha_{len(A)}.png'; pg.screenshot(path=fn,clip={'x':232,'y':50,'width':380,'height':250}); A.append(fn)
      J("fechaJan();abreColecao(2)"); pg.wait_for_timeout(300)
      if cl in('feral','paladino'): pg.screenshot(path=f'/tmp/hac_{cl}.png')
      c.close()
    print('erros',er); b.close()
finally: sv.kill()
n=len(A); W=Image.new('RGB',(4*380,-(-n//4)*250)); [W.paste(Image.open(x).convert('RGB'),(i%4*380,i//4*250)) for i,x in enumerate(A)]; W.save('/tmp/HA.png')
