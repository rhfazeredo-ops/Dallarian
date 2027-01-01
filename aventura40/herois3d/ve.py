"""Provas no motor do jogo (sem Blender). ve.folha(sp,po,linhas,saida): linhas=[[dict(cl,f,g,el,k,tam)...]...]"""
import json,base64,os
from playwright.sync_api import sync_playwright
def folha(sps,po,linhas,saida,tam=360,fundo='#7a966b'):
    b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
    with sync_playwright() as p:
        n=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=n.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:er.append(m.text) if m.type=='error' else None); pg.set_content('<canvas id=c></canvas>'); pg.add_script_tag(content=open('/home/claude/her6/her3.js').read()+'\nwindow.H3=H3')
        for s in sps: pg.evaluate("([n,b])=>{H3.malha(n,Uint8Array.from(atob(b),c=>c.charCodeAt(0)).buffer)}",[s,b(sps[s])])
        pg.evaluate("b=>{H3.poses('p',Uint8Array.from(atob(b),c=>c.charCodeAt(0)).buffer)}",b(po))
        u=pg.evaluate("""([L,T,F])=>{const c=document.getElementById('c'),N=Math.max(...L.map(l=>l.length));c.width=N*T;c.height=L.length*T;const g=c.getContext('2d');g.fillStyle=F;g.fillRect(0,0,c.width,c.height);L.forEach((l,i)=>l.forEach((o,j)=>{const q=H3.desenha({po:'p',cl:'parado',f:0,g:0,k:T*.42,tam:T*2,ax:.5,ay:.86,el:40,...o,k:(o.k||T*.42)*2});if(q)g.drawImage(q,j*T,i*T,T,T)}));return c.toDataURL()}""",[linhas,tam,fundo])
        open(saida,'wb').write(base64.b64decode(u.split(',')[1])); n.close(); 
        if er: print('ERROS',er[:3])
