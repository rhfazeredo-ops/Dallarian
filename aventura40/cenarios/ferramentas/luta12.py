# 12 heróis: anda atacando, esquiva (distância, invulnerável, recarga), cada habilidade em movimento, formas do Fenric, montado
import sys; sys.path.insert(0,'/home/claude/t')
from base import *
CL='paladino xama druida orc arqueiro paladina arcano sacerdotisa maga gelo feral bruxo'.split(); F=[]; ruim=0
for i,cl in enumerate(sys.argv[1].split(',') if len(sys.argv)>1 else CL):
    t=T(cl,'campos',extra=dict(lv=80,ou=999),porta=8840+i%3)
    r=json.loads(t.J("""(()=>{const R={er:[]};try{pausa=false;const run=(n,f)=>{for(let i=0;i<n;i++){upd(1/60);f&&f(i)}};
    // campo aberto
    let b=null;for(let i=0;i<9000&&!b;i++){const a=i*2.4,r=9*Math.sqrt(i),x=P.x+Math.cos(a)*r,y=P.y+Math.sin(a)*r;let ok=1;for(let u=-220;u<=220&&ok;u+=20)for(const v of[-60,0,60])if(!livre(x+u,y+v)){ok=0;break}if(ok)b=[x,y]}if(b){P.x=b[0];P.y=b[1]}
    MB.length=0;P.inv=0;P.hp=vmax();const lim_=()=>{P.mp=mmax();P.cd.fill(0);P.hp=vmax();P.st='idle';P.t=0;P.esq=0;ESQ.cd=0;ESQ.f=0;ESQ.gb=null;P.mx=P.my=0};
    lim_();let x=P.x;P.mx=1;golpe(0);const s0=P.st;run(24);R.basico=[s0,Math.round(P.x-x)];P.mx=0;run(60);R.volta=P.st;
    R.hab={};for(let h=1;h<=6;h++){lim_();P.x=b[0];P.y=b[1];if(!sabe(h)){R.hab[h]='-';continue}x=P.x;P.mx=1;golpe(h);const s=P.st;let n=0;run(20);const dx=Math.round(P.x-x);P.mx=0;while(P.st==='atk'&&n++<400)run(1);R.hab[h]=s+' '+dx+' '+n+(P.st==='atk'?' PRESO':'')}
    // esquiva: 4 direções
    if(P.forma)P.forma=0;run(90);R.esq=[];for(const[a,c]of[[1,0],[-1,0],[0,1],[0,-1],[0,0]]){lim_();P.x=b[0];P.y=b[1];P.mx=a;P.my=c;const m=MB[0];esquiva();const e=P.esq>0;P.mx=P.my=0;const hp=P.hp,mm={dm:50,B:{ch:0},k:'x',hp:10};let i=0,inv=0;run(30,j=>{if(P.esqI>0){apanha(mm);inv++}});R.esq.push([e,Math.round(P.x-b[0]),Math.round(P.y-b[1]),inv,P.hp>=hp,P.st])}
    // recarga, esquiva no meio do golpe e na habilidade, golpe pedido durante a esquiva
    R.cd=+ESQ.cd.toFixed(2);esquiva();R.semCD=!(P.esq>0);lim_();golpe(0);run(5);esquiva();R.cancela=P.esq>0;golpe(0);run(29);R.fila=P.st;run(60);
    lim_();apanha({dm:50,B:{ch:0},k:'x',hp:10,x:P.x,y:P.y});R.dano=P.hp<vmax()||!!P.esc;R.bt=!!document.getElementById('R');
    lim_();P.mx=1;P.my=0;P.x=b[0];P.y=b[1];esquiva();run(11);
    }catch(e){R.er.push(e.stack.slice(0,300))}pausa=true;return JSON.stringify(R)})()"""))
    t.J("des()"); t.foto(f'/tmp/lt_{cl}_a.png'); t.J("(()=>{pausa=false;for(let i=0;i<60;i++)upd(1/60);P.mx=.7;P.my=.7;P.cd.fill(0);golpe(0);for(let i=0;i<20;i++)upd(1/60);pausa=true;des();P.mx=P.my=0})()"); t.foto(f'/tmp/lt_{cl}_b.png')
    e=t.er; print(cl,json.dumps(r,ensure_ascii=False),e[:3],flush=True); F.append(cl); t.b.close(); t.p.stop(); t.sv.kill()
W=Image.new('RGB',(4*420,((len(F)+1)//2)*300))
for i,cl in enumerate(F):
    for j,s in enumerate('ab'): im=Image.open(f'/tmp/lt_{cl}_{s}.png').convert('RGB'); im=im.crop((634,150,1054,450)); W.paste(im,((i%2*2+j)*420,i//2*300))
W.save('/tmp/m1.png')
