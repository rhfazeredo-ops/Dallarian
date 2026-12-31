// Música: uma faixa entra enquanto a outra sai (sem corte seco), a do mapa continua de onde parou e lutas comuns também têm a sua.
// MV = volume cheio; MCOMB = luta comum (o final_stand continua só dos chefes, regra do dono). No iPhone o volume do <audio> não muda: lá passa pelo WebAudio.
const MV=.33,MCOMB='bandit_camp_ostinato',MCOMB2='magma_cavern_pulse',MX={};let lutaMob=0,mBaixo=0,mTick=0,mSeg=0,mT0=0;
const mIOS=(()=>{try{const a=new Audio();a.volume=.5;return a.volume!==.5}catch(e){return false}})();
const mMapa=()=>MUS[M&&M.int?S.mapa:id],mVol=(f,v)=>{f.v=v;const x=lim(v*(mBaixo>0?.18:1),0,1);if(f.g)f.g.gain.value=x*MV;else f.a.volume=x*MV};
function mFaixa(n){if(MX[n])return MX[n];const a=new Audio();if(mIOS)a.crossOrigin='anonymous';a.src='../music/'+n+'.mp3'+vq;a.loop=true;a.preload='auto';const f=MX[n]={a,n,v:0,al:0,ve:1};if(mIOS)try{f.g=ac.createGain();ac.createMediaElementSource(a).connect(f.g).connect(ac.destination)}catch(e){f.g=null}mVol(f,0);return f}
function mToca(f){if(f.a.paused)f.a.play().catch(()=>{if(mu===f.a)mq=''})}
musica=function(){const luta=lutaCh>0?'final_stand':lutaMob>0&&!P.fan?(mMapa()===MCOMB?MCOMB2:MCOMB):'',n=luta||mMapa();if(!PAU[0]||!n||!ac||!APP||n===mq)return;
 const ant=mq;mq=n;const f=mFaixa(n);mu=f.a;for(const k in MX){MX[k].al=0;MX[k].ve=luta?.7:ant===MCOMB||ant===MCOMB2||ant==='final_stand'?2.2:1.5}f.al=1;f.ve=luta?.5:1.8;if(luta&&f.a.currentTime>0&&f.v<=0)try{f.a.currentTime=0}catch(e){}
 mToca(f);if(!mTick)mTick=setInterval(mPasso,50)};
function mPasso(){const ag=performance.now(),dt_=Math.min(.25,Math.max(.02,(ag-mT0)/1e3));mT0=ag;let ativo=0;if(mBaixo>0)mBaixo-=dt_;if(!PAU[0]){for(const k in MX)if(!MX[k].a.paused)MX[k].a.pause();clearInterval(mTick);mTick=0;return}
 for(const k in MX){const f=MX[k],d=dt_/f.ve;const v=f.al>f.v?Math.min(f.al,f.v+d):Math.max(f.al,f.v-d);mVol(f,v);if(f.v!==f.al)ativo=1;else if(!f.al&&!f.a.paused)f.a.pause();
  // solta as faixas que não são do lugar nem de luta
  if(!f.al&&!f.v&&f.a.paused&&k!==mMapa()&&k!==mq&&k!==MCOMB&&k!==MCOMB2&&k!=='final_stand'){f.a.removeAttribute('src');f.a.load();delete MX[k]}}
 if(!ativo&&mBaixo<=0){clearInterval(mTick);mTick=0}}
// abaixa a música um instante (vinheta de vitória, sombra do dragão)
const mAbaixa=s=>{mBaixo=s;if(!mTick)mTick=setInterval(mPasso,50)};
document.addEventListener('visibilitychange',()=>{if(document.hidden){for(const k in MX)MX[k].a.pause()}else if(PAU[0]&&mq&&MX[mq]){mToca(MX[mq]);if(!mTick)mTick=setInterval(mPasso,50)}});
// luta comum: só depois de um segundo de briga de verdade, e só acaba uns segundos depois do último inimigo
function lutaUpd(dt){if((mSeg-=dt)>0)return;mSeg=.25;const a=lutaMob>0,b=!P.fan&&P.st!=='cai'&&MB.some(m=>!m.B.ch&&m.hp>0&&(m.st==='caca'||m.st==='bate'||m.st==='zona')&&dist(m,P)<340);
 P.lm=b?(P.lm||0)+.25:0;if(b&&(P.lm>=1||a))lutaMob=5;else if(a)lutaMob=Math.max(0,lutaMob-.25);if(a!==lutaMob>0)musica()}
{const v0=vai;vai=async function(n,op){lutaMob=0;P.lm=0;return v0(n,op)}}
