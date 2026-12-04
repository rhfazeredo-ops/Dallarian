const { chromium } = require('playwright');
const fs=require('fs'),path=require('path');const T='/home/claude/ferr/node_modules/three/';
const MAP={'/three.min.js':T+'build/three.min.js','/fflate.min.js':T+'examples/js/libs/fflate.min.js','/NURBSUtils.js':T+'examples/js/curves/NURBSUtils.js','/NURBSCurve.js':T+'examples/js/curves/NURBSCurve.js','/FBXLoader.js':T+'examples/js/loaders/FBXLoader.js','/GLTFExporter.js':T+'examples/js/exporters/GLTFExporter.js','/':'/home/claude/ferr/conv/conv.html'};
(async()=>{const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const pg=await br.newPage();
 pg.on('console',m=>{if(m.type()==='error')console.log('console',m.text())});pg.on('pageerror',e=>console.log('ERRO',e.message));
 await pg.route('**/*',r=>{const u=new URL(r.request().url());let f=MAP[u.pathname];if(!f&&u.pathname.startsWith('/in/'))f='/home/claude/ferr'+decodeURIComponent(u.pathname);if(!f||!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,contentType:f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'application/octet-stream',body:fs.readFileSync(f)})});
 await pg.goto('https://conv.local/');const modo=process.argv[2];
 if(modo==='info'){for(const n of process.argv.slice(3))console.log(n,JSON.stringify(await pg.evaluate(n=>info(n),n)))}
 if(modo==='ossos'){for(const n of process.argv.slice(3))console.log(n,await pg.evaluate(n=>ossos(n),n))}
 if(modo==='synty'){fs.mkdirSync('/home/claude/ferr/out2',{recursive:true});
  const b64=await pg.evaluate(()=>modeloGLB('PolygonSyntyCharacter'));fs.writeFileSync('/home/claude/ferr/out2/synty.glb',Buffer.from(b64,'base64'));
  const clips={};for(const n of ['A_Idle_Standing_Masc','A_Walk_F_Masc','A_Run_F_Masc','A_Sprint_F_Masc','A_Walk_BckStrafeB_Masc','A_Run_BckStrafeB_Masc'])clips[n]=JSON.parse(await pg.evaluate(n=>clipJSON(n,20),n));
  for(const n of ['Standing_Idle_HipAimed_DH','Stand_Shoot_HipAimed_DH','Standing_Reload_DH','Impact_Standing_HipAimed_DH','Standing_Death_01','Grenade_Toss_Standing','Walk_Forward_HipAimed_DH','Run_Forward_DH'])clips[n]=JSON.parse(await pg.evaluate(n=>retarget('Human_Sample_2.0_','T-Pose','PolygonSyntyCharacter','A_TPose_Neut',n,20),n));
  fs.writeFileSync('/home/claude/ferr/out2/anims.json',JSON.stringify(clips));}
 if(modo==='conv'){fs.mkdirSync('/home/claude/ferr/out',{recursive:true});
  const b64=await pg.evaluate(()=>modeloGLB('Human_Sample_2.0_'));fs.writeFileSync('/home/claude/ferr/out/boneco.glb',Buffer.from(b64,'base64'));
  const wb=await pg.evaluate(async()=>{const o=await carregar('Temp_Weapons_Template');const a=o.getObjectByName('DummyAuto');a.parent.remove(a);a.position.set(0,0,0);a.rotation.set(0,0,0);const g=new THREE.Group();g.add(a);return await new Promise(ok=>new THREE.GLTFExporter().parse(g,r=>{const u=new Uint8Array(r);let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode.apply(null,u.subarray(i,i+8192));ok(btoa(s))},{binary:true}))});fs.writeFileSync('/home/claude/ferr/out/rifle.glb',Buffer.from(wb,'base64'));
  const clips={};for(const n of process.argv.slice(3)){clips[n]=JSON.parse(await pg.evaluate(n=>clipJSON(n,20),n))}
  fs.writeFileSync('/home/claude/ferr/out/anims.json',JSON.stringify(clips));}
 await br.close()})();
