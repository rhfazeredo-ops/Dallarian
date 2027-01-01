# Copia o mundo 2.5D para o jogo (aventura/jogo/mundo40) e as fontes para aventura40/cenarios
set -eo pipefail
O=/home/claude/mundo40; J=/home/claude/dallarian/aventura/jogo/mundo40; F=/home/claude/dallarian/aventura40/cenarios
cd $O; python3 cores.py
python3 - <<'P'
import json,os,re,shutil
from PIL import Image
O='/home/claude/mundo40/';J='/home/claude/dallarian/aventura/jogo/mundo40/'
s=open(O+'base.js').read(); B=json.loads(s[len('const B='):-1]); L=[]
for m in list(B['mapa'])+['i_casa','i_taverna','i_capela','i_loja','i_botica','i_ferraria','i_catedral']: L+=[m+'_fundo.png',m+'_frente.png',m+'.json']
u=set()
for q in B['mob'].values(): u|={q['f'],q['f']+'_h'} if q['f'].startswith('ch_') else {q['f']+('_g' if q.get('g') else '')}
for q in B['npc'].values(): u.add(q['b'])
u|={x+'_i' for x in list(u)+['raposa','cervo','coelho'] if os.path.exists(O+x+'_i.png')}
u|=set('palh palh_hab palh_sela palx palx_hab palx_sela kazh kazh_hab kazh_sela lunh lunh_hab lunh_sela thrh thrh_hab thrh_sela elah elah_hab elah_sela lyah lyah_hab lyah_sela lyaz lyaz_hab lyaz_sela vaeh vaeh_hab vaeh_sela auh auh_hab auh_sela aum aum_hab aum_sela ignh ignh_hab ignh_sela sylh sylh_hab sylh_sela fenh fenh_hab fenh_sela bruh bruh_hab bruh_sela fenlh fenlh_hab fenlh_sela fen_tigre_luar fen_urso_luar palr palr_hab palr_sela palv palv_hab palv_sela kazl kazl_hab kazl_sela thrl thrl_hab thrl_sela lyas lyas_hab lyas_sela lyax lyax_hab lyax_sela vaez vaez_hab vaez_sela vaed vaed_hab vaed_sela aui aui_hab aui_sela aub aub_hab aub_sela auk auk_hab auk_sela ignr ignr_hab ignr_sela ignv ignv_hab ignv_sela sylo sylo_hab sylo_sela fene fene_hab fene_sela fenp fenp_hab fenp_sela fenx fenx_hab fenx_sela brul brul_hab brul_sela fenls fenls_hab fenls_sela fenlp fenlp_hab fenlp_sela fenlx fenlx_hab fenlx_sela fen_tigre_estr fen_tigre_pant fen_tigre_gelo fen_urso_estr fen_urso_pant fen_urso_gelo zeca dama odilon elisa dimas rosalva juvencio nobre elfa elfo orc orca guarda guardaelfo guardaorc dragao_sombra grifo hipogrifo manticora grifo_v hipogrifo_v manticora_v coelho raposa cervo soltos estabulos templos bancas estatuas placas tesouro pistas decor pisos moveis paladino paladino_sela paladino_hab pal0 pal0_sela pal0_hab lp_leao lp_martelo lp_asas_sol lp_asas_fenix lp_fenix lp_escudo kaz0 kaz0_sela kaz0_hab kaz kaz_sela kaz_hab lun0 lun0_sela lun0_hab lun lun_sela lun_hab thr0 thr0_sela thr0_hab ela0 ela0_sela ela0_hab ela ela_sela ela_hab lya0 lya0_sela lya0_hab lya lya_sela lya_hab vae0 vae0_sela vae0_hab vae vae_sela vae_hab aur0 aur0_sela aur0_hab aur aur_sela aur_hab aus aus_sela aus_hab auc auc_sela auc_hab ign0 ign0_sela ign0_hab ign ign_sela ign_hab pal2 pal2_sela pal2_hab pal3 pal3_sela pal3_hab pal4 pal4_sela pal4_hab lyae lyae_sela lyae_hab vaer vaer_sela vaer_hab thrc thrc_sela thrc_hab syl0 syl0_sela syl0_hab syl syl_sela syl_hab fen0 fen0_sela fen0_hab fen fen_sela fen_hab fenl fenl_hab fen_tigre fen_urso sylg sylg_sela sylg_hab sylp sylp_sela sylp_hab sylc sylc_sela sylc_hab fenw fenw_sela fenw_hab fenu fenu_sela fenu_hab elac elac_sela elac_hab elae elae_sela elae_hab elaf elaf_sela elaf_hab elab elab_sela elab_hab fenlw fenlw_hab fenlu fenlu_hab fen_tigre_lobo fen_urso_lobo fen_tigre_mel fen_urso_mel thrf thrf_sela thrf_hab lunl lunl_sela lunl_hab lunb lunb_sela lunb_hab kazr kazr_sela kazr_hab igna igna_sela igna_hab ignc ignc_sela ignc_hab thro thro_sela thro_hab bru0 bru0_sela bru0_hab bru bru_sela bru_hab brun brun_sela brun_hab kazc kazc_sela kazc_hab kaze kaze_sela kaze_hab thrv thrv_sela thrv_hab thre thre_sela thre_hab vaen vaen_sela vaen_hab vaee vaee_sela vaee_hab bruc bruc_sela bruc_hab brue brue_sela brue_hab lune lune_sela lune_hab lyac lyac_sela lyac_hab lyaf lyaf_sela lyaf_hab planta cervo totem lobo fx_pal martelo_luz asas_luz leao_g continente continente_gelo navio'.split())|{'mt_'+k+s for k in json.loads(open(O+'mts.js').read().split('=',1)[1].rstrip(';')) for s in('','_f')}|{m+'_v_f' for m in('grifo','hipogrifo','manticora')}
HDF='templos estatuas bancas estabulos soltos placas tesouro pistas'.split(); u-=set(HDF); PV=[f[3:-5] for f in os.listdir(O) if f.startswith('pv_') and f.endswith('.webp')]; u-=set(PV); FM={x[2:].split('~')[0] for x in PV if x.startswith('m_')}; u={x for x in u if not(x in FM or x[-2:] in('_i','_h','_f') and x[:-2] in FM)}; L+=['pv_'+x+'.webp' for x in PV]+['povo.js','povo_t.js','feras.js','feras_t.js']; L+=[x+'_h.webp' for x in HDF]+['n3_det.webp','n3_det2.webp','n3_ru.webp','chao3.js']; L+=[x+'.png' for x in u]+['base.js','nomes.js','hd.js','lpt.js','lp.js','equil.js','local.js','rola.js','pista.js','saida.js','examinar.js','ambulante.js','decor.js','falas.js','falamiss.js','pedra.js','comidas.js','comidas2.js','pedras.js','psiu.js','segtxt.js','seg.js','brilho.js','vida.js','desfaz.js','cores.js','mts.js','skal.js','mtal.js','haras.js','vilas.js','placas.js','dados.js','ic3.js','sistemas.js','habil.js','frag.js','kazhra.js','lunara.js','thrakar.js','elarion.js','lyandra.js','vaelor.js','aurelia.js','fogo.js','ignara.js','bruxo.js','gelo.js','feral.js','heroart.js','corskin.js','equip.js','perg.js','menu.js','masmorras.js','chefes.js','sons_i.js','sons.js','morgelia.js','raid.js','mapa.js','off.js','motor.js','corre.js','jogo.html','hud2.css','musica.js','esquiva.js','hist.js','hist2.js','din.js','abertura.js','feras_hist.js','her3.js','h3t.js','heroi3d.js','efl.js','feras3.js']; L+=[f for f in os.listdir(O) if f.startswith(('h3_','h3p_'))]
t=0
# mapas: máscara no lugar do recorte e ladrilhos no lugar do chão grande (fatia.py)
import sys; sys.path.insert(0,O); from fatia import fatia
for m in [f[:-5] for f in L if f.endswith('.json') and f!='base.json']:
    a=[m+'_fundo.png',m+'_frente.png']; j0=json.load(open(O+m+'.json')) if os.path.exists(O+m+'.json') else {}
    if j0.get('n3'):   # mapa liso (n3/monta.py): folhas webp e chão desenhado pela placa de vídeo
        L=[f for f in L if f not in a]+[f'n3_{m}_{k}.webp' for k in j0['n3']['fo']]+[f'n3_{m}_d.png',f'n3_{m}_c.webp',f'n3_{m}_s.webp',f'n3_{m}_z.webp']; continue
    if j0.get('tl'):
        N=[f'{m}_f{b}{c}.png' for b in range(j0['tl'][1]) for c in range(j0['tl'][0])]+[f'{m}_m{k}.png' for k in range(len(j0['mk']))]; L=[f for f in L if f not in a]+N; continue
    if j0.get('mk'): L=[f for f in L if f not in a]+[m+'_fundo.png']+[f'{m}_m{k}.png' for k in range(len(j0['mk']))]; continue   # já cortado (mapa pequeno, sem ladrilho)
    if not all(x in L for x in a): continue
    ck=J+m+'.json'
    if os.path.exists(ck) and os.path.getmtime(ck)>max(os.path.getmtime(O+x) for x in a+[m+'.json']) and json.load(open(ck)).get('mk'): jc=json.load(open(ck)); N=([f'{m}_f{b}{c}.png' for b in range(jc['tl'][1]) for c in range(jc['tl'][0])] if jc.get('tl') else [m+'_fundo.png'])+[f'{m}_m{k}.png' for k in range(len(jc['mk']))]
    else:
        r=fatia(m,O,J)
        if not r: print('sem máscara',m); continue
        N,j=r; json.dump(j,open(ck,'w'),separators=(',',':'))
    L=[f for f in L if f not in a+[m+'.json']]; PRONTOS=globals().setdefault('PRONTOS',[]); PRONTOS+=N+[m+'.json']
for f in list(globals().get('PRONTOS',[])): t+=os.path.getsize(J+f)
for f in L:
    if f.endswith('.png'):
        a=Image.open(O+f)
        if not(os.path.exists(J+f) and os.path.getmtime(J+f)>os.path.getmtime(O+f)):
            if a.mode=='RGBA' and f.endswith('_fundo.png'): a=a.convert('RGB')
            n=a.getcolors(256)
            if n:   # até 256 cores: paleta exata, sem perda
                import numpy as np
                b=np.array(a.convert('RGBA')); u32=b.view(np.uint32)[...,0]; c,i=np.unique(u32,return_inverse=True); p=c.view(np.uint8).reshape(-1,4); q=Image.fromarray(i.reshape(u32.shape).astype(np.uint8),'P'); q.putpalette(p[:,:3].tobytes()); 
                if (p[:,3]<255).any(): q.info['transparency']=bytes(p[:,3]); q.save(J+f,transparency=bytes(p[:,3]),optimize=True)
                else: q.save(J+f,optimize=True)
            else: a.save(J+f,optimize=True)
    else: shutil.copy(O+f,J+f)
    t+=os.path.getsize(J+f)
L+=globals().get('PRONTOS',[])
for f in os.listdir(J):
    if f not in L: os.remove(J+f); print('saiu',f)
for f in L:   # toda máscara e todo ladrilho citado nos json tem de estar na lista
    if f.endswith('.json') and f[:-5] in B['mapa']:
        jc=json.load(open(J+f)); n=f[:-5]
        for k in range(len(jc.get('mk') or [])): assert f'{n}_m{k}.png' in L,('FALTA máscara',n,k)
F_=[f for f in L if not os.path.exists(J+f)]; assert not F_,('FALTA',F_)
print(len(L),'arquivos',round(t/1e6,1),'MB')
P
mkdir -p $F/antes_estabulo; cp antes_estabulo/*.png $F/antes_estabulo/; cp *.py *.cjs hist*.txt segredos.txt publica.sh fila3.sh $F/ 2>/dev/null || true; rm -f $F/jogo_v1.html; mkdir -p $F/ferramentas; cp /home/claude/gente/{gente,cena3d,bando,fera,fera_novo,montaria,montarias,variantes,chefes,pix}.py /home/claude/gente/chefes_racas.txt /home/claude/gente/chefes_gelo.txt /home/claude/gente/mobs_gelo.txt /home/claude/gente/filam.sh /home/claude/gente/filamt.sh /home/claude/gente/filac.sh /home/claude/gente/filaf.sh /home/claude/gente/filab.sh /home/claude/gente/fila_parado.txt /home/claude/gente/fila_parado.sh $F/ferramentas/; cp /home/claude/heroi30/{lunara.txt,thrakar.txt,elarion.txt,lyandra.txt,vaelor.txt,aurelia.txt,ignara.txt,bruxo.txt,arte_gor.py,arte_ignara.py,arte_skins.py,arte_fila4.py,arte_aurelia.py,fila.sh} $F/ferramentas/; cp /home/claude/heroi30/{pala41,heroi,folha,totem,sela,hab,luzes,efeitos,icones}.py $F/ferramentas/
