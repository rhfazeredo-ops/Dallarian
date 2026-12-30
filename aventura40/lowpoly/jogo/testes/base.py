import subprocess,time,json
from playwright.sync_api import sync_playwright
from PIL import Image
class T:
    """abre o jogo em modo celular com um save pronto; J roda no quadro do jogo"""
    def __init__(s,cl='paladino',mapa='ribeira',extra=None,porta=8811):
        s.sv=subprocess.Popen(['python3','-m','http.server',str(porta),'-d','/tmp/tm'],stdout=-3,stderr=-3); time.sleep(1); s.er=[]; s.A=[]; s.p=sync_playwright().start(); s.b=s.p.chromium.launch(); c=s.b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True); pg=s.pg=c.new_page(); pg.on('pageerror',lambda e:s.er.append(str(e)[:400])); pg.on('console',lambda m:m.type=='error' and s.er.append('console '+m.text[:300])); pg.on('response',lambda r:r.status>399 and s.er.append(r.url))
        S=dict(lv=30,mapa=mapa,q={},teste=1,g=99999); S.update(extra or {}); k='pa40_save'+('' if cl=='paladino' else '_'+cl); pg.goto(f'http://localhost:{porta}/index.html'); pg.evaluate("([k,s,c])=>{localStorage[k]=s;localStorage.pa40_ultimo=JSON.stringify(c)}",[k,json.dumps(S),cl]); pg.reload(); s.W(900); pg.tap('#jg'); s.W(9000); s.f=pg.frames[-1]
        s.J("window.PASSA=(s)=>{const p=pausa;pausa=false;for(let i=0;i<Math.round(s*60);i++)upd(1/60);des();pausa=p}")
    def W(s,t): s.pg.wait_for_timeout(t)
    def J(s,x): return s.f.evaluate(x)
    def foto(s,n=None): fn='/tmp/ft_%02d.png'%len(s.A) if not n else n; s.pg.screenshot(path=fn); s.A.append(fn)
    def folha(s,out='/tmp/FT.png',col=2,k=1): n=len(s.A); L,H=844,390; W=Image.new('RGB',(col*L,-(-n//col)*H)); [W.paste(Image.open(x).convert('RGB').resize((L,H),1),(i%col*L,i//col*H)) for i,x in enumerate(s.A)]; W.resize((int(W.width*k),int(W.height*k)),1).save(out)
    def fim(s): print('ERROS',s.er[:8]); s.b.close(); s.p.stop(); s.sv.kill()
