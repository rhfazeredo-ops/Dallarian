// gera serv.json: {mapa:{porta desenhada: serviço}} para o gerador de cenários pintar cada casa de um jeito
const fs=require('fs'),vm=require('vm');const c={B:0};vm.createContext(c);const le=f=>fs.readFileSync(f,'utf8').replace(/^const /gm,'var ');
vm.runInContext(fs.readFileSync('base.js','utf8').replace(/^const B=/,'B=')+';'+le('cores.js')+';'+le('vilas.js')+';GENTE={};for(const k in B.npc)GENTE[k]=B.npc[k];M={};'+le('placas.js').replace(/^var servDe/m,'servDe'),c);
const O={};for(const m in c.B.mapa){const V=c.B.mapa[m];if(!V.vila)continue;O[m]={};const T=c.TEMPLO[m];for(const p in V.portas){const x=p.match(/^(\D+)(\d+)$/);let i=+x[2];if(T&&T[2]===x[1]&&x[1]!=='novo'&&x[1]!=='catedral'&&i>=T[3])i++;const L=V.portas[p][1].map(c.servDe).filter(Boolean);O[m][x[1]+i]=L[0]||(V.portas[p][0]==='i_taverna'?'taverna':'')}}
O.ribeira.ferraria0='ferreiro';fs.writeFileSync('serv.json',JSON.stringify(O,null,1));console.log(JSON.stringify(O));
