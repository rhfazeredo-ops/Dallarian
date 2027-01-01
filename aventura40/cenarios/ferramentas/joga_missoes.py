import sys,json,time; sys.path.insert(0,'/home/claude/t')
from base import T
# camp.py classe porta ids,separados [lv]
cl=sys.argv[1]; por=int(sys.argv[2]); ids=sys.argv[3].split(','); lv=int(sys.argv[4]) if len(sys.argv)>4 else 3; vel=6
t=T(cl,'campos',dict(q={k:dict(s='d') for k in (sys.argv[5].split(',') if len(sys.argv)>5 else [])},lv=lv,ou=50,teste=0,ab=1,hv=1,x=2790,y=1850,inv=[['pocao',20],['mana1',5],['pao',9]],eq=['escama_quente',None,None,None,None,None]),por)
t.J(open('/home/claude/t/robo.js').read()); t.J("ROB.vel=%d;ROB.rol=.5"%vel)
t.J("""window.IR=async(k)=>{const w=ONDE[k];if(!w)throw 'sem lugar '+k;while(indo)await new Promise(r=>setTimeout(r,100));if(w[1]){const PO=B.mapa[w[0]].portas[w[1]];S.volta={m:w[0],x:2160,y:1560,q:PO[1]};await vai(PO[0])}else if(id!==w[0])await vai(w[0]);await new Promise(r=>setTimeout(r,700));const n=NP.find(n=>n.k===k);if(!n)throw 'nao achei '+k+' em '+id+' '+NP.map(n=>n.k);[P.x,P.y]=perto(n.x+24,n.y+22);des();return n};
window.CLQ=async re=>{for(let i=0;i<30;i++){await new Promise(r=>setTimeout(r,120));if(!conv)continue;const L=[...document.querySelectorAll('#fala button')],b=L.find(b=>re.test(b.textContent));if(b){b.click();return b.textContent}}return null};
window.PEGA=async i=>{const q=mis(i);if(est(q))return 'ja';if(!livreQ(q))return 'BLOQ '+JSON.stringify(q.rq)+' lv'+q.lv;const n=await IR(q.de);conversa(n);await new Promise(r=>setTimeout(r,150));const L=[...document.querySelectorAll('#fala button')].find(b=>b.textContent==='Missão: '+q.t);if(L)L.click();let r=await CLQ(/^Aceitar/);S.foco=i;await new Promise(r=>setTimeout(r,200));if(conv)fecha();return r};
window.ENTR=async i=>{const q=mis(i),n=await IR(q.para);ROB.log.push('dia '+conv);conversa(n);for(let k=0;k<14&&!(S.q[i].s==='d');k++){await new Promise(r=>setTimeout(r,250));const L=[...document.querySelectorAll('#fala button')];const b=L.find(b=>b.textContent==='Entregar: '+q.t)||L.find(b=>/^(Concluir|Continuar)/.test(b.textContent))||L[0];if(conv&&b){ROB.log.push(document.querySelector('#fala p').textContent.slice(0,80)+' ['+b.textContent+']');b.click()}}await new Promise(r=>setTimeout(r,500));if(conv)fecha();return S.q[i].s};0""")
for q in ids:
    try:
        r=t.J("PEGA('%s').catch(e=>'ERRO '+(e.stack||e))"%q)
        if r is None or 'ERRO' in str(r) or 'BLOQ' in str(r): print(q,'pegar:',r); 
        if 'BLOQ' in str(r): continue
        t.J("(async()=>{const q=mis('%s');ROB.T0=ROB.t;ROB.id=q.id;ROB.dano=0;ROB.quedas=0;ROB.log=[];if(q.o.k==='talk'&&!q.o.cil)return;if(q.o.k==='fale'){return}if(id!==q.o.m){if(/^i_/.test(q.o.m))S.volta={m:'ribeira',x:2400,y:1250,q:['rosalva']};while(indo)await new Promise(r=>setTimeout(r,100));await vai(q.o.m)}ROB.on=1})().catch(e=>ROB.log.push('ERRO '+e))"%q)
        k=t.J("mis('%s').o.k"%q)
        if k=='fale':
            for i in range(t.J("mis('%s').o.n"%q)):
                t.J("(async()=>{const q=mis('%s'),k=q.o.ps[est(q).n||0][0];const n=await IR(k);conversa(n);for(let i=0;i<5;i++){await new Promise(r=>setTimeout(r,200));const b=document.querySelector('#fala button');if(conv&&b){ROB.log.push(document.querySelector('#fala p').textContent.slice(0,70));b.click()}}})()"%q)
        foto=0
        for i in range(60):
            t.W(1000)
            if t.J("S.q['"+q+"'].s==='d'||pronta(mis('%s'))&&(mis('%s').o.k!=='talk'||ROB.t-ROB.T0>12||!mis('%s').o.cil)"%(q,q,q)): break
            if i in(3,9): t.foto('/tmp/cp_%s_%d.png'%(q,i))
        st=t.J("JSON.stringify([ROB.on?+(ROB.t-ROB.T0).toFixed(0):0,S.q['%s'],'dano '+ROB.dano,'quedas '+ROB.quedas,S.lv,id,Math.round(P.x),Math.round(P.y)])"%q); t.J("ROB.on=0;ROB.id=null;P.mx=P.my=0"); 
        al=t.J("ALI.map(a=>a.k+':'+a.modo+':'+a.sp).join(' ')")
        r=t.J("ENTR('%s').catch(e=>'ERRO '+(e.stack||e))"%q)
        print(q,st,al,'->',r,'| lv',t.J("S.lv+' xp'+Math.round(S.xp/nec()*100)+' ou'+S.ou+' '+(SEQ.n||'')")); 
        if r!='d' or '-v' in sys.argv: print('   ','\n    '.join(t.J("ROB.log"))[-900:])
    except Exception as e: print(q,'EXC',str(e)[:300])
print(t.J("JSON.stringify(S.inv.map(s=>s[0]+'x'+s[1]))"),t.J("JSON.stringify([S.falta,S.tit,S.voo,S.broto,S.esc])")); t.fim()
