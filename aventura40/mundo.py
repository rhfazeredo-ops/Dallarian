"""Mundo da versão 2.5D (40°): níveis, ligações e referências. `python3 mundo.py` confere as regras e refaz mundo.json e mundo.png.
Regras do dono (22/dez/2026): toda raça chega a pé à cidade grande farmando, sem mapa de nível alto encostado em vila inicial e sem morte instantânea."""
import json,os,collections
A=os.path.dirname(os.path.abspath(__file__))+'/'; J=A+'../aventura/jogo/data/world.json'
W=json.load(open(J)); R=W['regions']; G={v:tuple(map(int,k.split(','))) for k,v in W['continents']['aldren']['grid'].items()}
INI={'aldeia':'humanos','lunaria':'elfos noturnos','folhaurea':'elfos do sol','rakkgor':'orcs'}; CID='vila'
NV=dict(campos=(1,3),riacho=(2,4),lago=(3,5),trigais=(4,6),desfiladeiro=(6,9), clareira_lua=(1,3),vagalumes=(3,5),cervos=(5,7),floresta=(6,9),
 bosque_dourado=(1,3),valsanthar=(3,6),salteadores=(4,7),savana=(6,9),pradaria=(7,10), outono=(1,3),vigia_lunar=(3,5),cemiterio=(3,5),garganta=(4,6),planicie=(5,7),oasis=(3,5),
 pantano=(10,13),costa=(10,13),ruinas=(12,15),bosque=(12,15),praia=(13,16),charco=(15,18),mata=(16,19),geleira=(18,21),caldeira=(19,22),picos=(21,24),cume=(23,26),passo_brasas=(24,27),cinzas=(26,29),
 orla_esmeralda=(27,30),vidro=(29,32),selva=(30,33),recife=(33,36),mangue=(36,39),fungos=(39,42),cristal=(43,46),abismo=(46,49),ossos=(49,52),partidas=(52,55),trono=(56,60))
NOVOS=dict(garganta=((9,3),'Garganta dos Saqueadores'),planicie=((8,3),'Planície Rubra'),oasis=((7,3),'Oásis do Cânion'))   # estrada a pé dos orcs até Folháurea
FECHA=[('lunaria','orla_esmeralda'),('floresta','picos'),('pantano','picos'),('bosque','cinzas'),('savana','cinzas'),('praia','salteadores'),('caldeira','vidro'),('ossos','vidro'),('ossos','recife'),
 ('outono','partidas'),('cemiterio','trono'),('cristal','vigia_lunar'),('cristal','partidas'),('abismo','trono')]
ABRE=[('cemiterio','garganta'),('garganta','planicie'),('planicie','oasis'),('oasis','folhaurea')]
DG=dict(minas=('trigais',5,8),tecela=('desfiladeiro',8,11),templo=('pantano',12,15),abadia=('bosque',15,18),forja=('caldeira',21,24),inverno=('picos',24,27),tumba=('vidro',31,34),coral=('recife',35,38),
 colmeia=('fungos',41,44),santuario=('cristal',45,48),necropole=('ossos',51,54),cidadela=('trono',58,60))
REF=dict(rakkgor=['vila_orc_tendas'],garganta=['garganta_saqueadores','garganta_passarelas'],planicie=['planicie_rubra','canion_curvo'],oasis=['oasis_canion'],passo_brasas=['canion_vermelho'],caldeira=['lava'],
 savana=['piramide_savana','savana_rio'],desfiladeiro=['ravina_ponte'],riacho=['clareira_lagoa'],costa=['costa_penhascos'],ruinas=['vale_pedras_claras'],ossos=['caveira_dragao'],vidro=['escavacao','tumba_canion'])
GOLPE_MAX=.30   # mundo aberto: um golpe comum nunca tira mais que 30% da vida; golpe de chefe marcado no chão, no máximo 60%
nome={k:R[k]['name'] for k in G}; pos=dict(G)
for k,(p,n) in NOVOS.items(): pos[k]=p; nome[k]=n
fz={frozenset(x) for x in FECHA}; E={frozenset((a,e['to'])) for a in G for e in R[a]['exits'] if e['to'] in G}
assert fz<=E,('não existe',fz-E); E=(E-fz)|{frozenset(x) for x in ABRE}; V=collections.defaultdict(set)
for a,b in map(tuple,E): V[a].add(b); V[b].add(a)
def confere():
    er=[]
    for a in pos:
        if a not in NV and not R.get(a,{}).get('safe'): er.append(f'{a} sem nível')
    for a,b in map(tuple,E):
        (x,y),(u,v)=pos[a],pos[b]
        if abs(x-u)+abs(y-v)!=1: er.append(f'{a}-{b} não são vizinhos')
        if a in NV and b in NV:
            l,h=sorted((NV[a],NV[b])); 
            if h[0]-l[1]>4: er.append(f'salto {a}{NV[a]} -> {b}{NV[b]}')
    for v in INI:
        for b in V[v]:
            if b in NV and NV[b][0]>3: er.append(f'{b}{NV[b]} encostado em {v}')
    for n in range(1,61):
        if not any(a<=n<=b for a,b in NV.values()): er.append(f'nível {n} sem mapa')
    for d,(m,a,b) in DG.items():
        if not(NV[m][0]<=a<=NV[m][1]+1): er.append(f'dungeon {d} fora do nível de {m}')
    rotas={}
    for v in INI:   # farmando: só entra num mapa se o nível mínimo dele já foi alcançado nos anteriores
        q=collections.deque([(v,1,(v,))]); vis={(v,1)}
        while q:
            a,n,c=q.popleft()
            if a==CID: rotas[v]=c; break
            for b in V[a]:
                if b in NV and NV[b][0]>n+1: continue
                m=max(n,NV[b][1]) if b in NV else n
                if (b,m) not in vis: vis.add((b,m)); q.append((b,m,c+(b,)))
        if v not in rotas: er.append(f'{v} não chega à cidade')
        elif max(NV[b][1] for b in rotas[v] if b in NV)>10: er.append(f'{v} passa por nível alto')
    vi={CID}; q=[CID]
    while q:
        for b in V[q.pop()]:
            if b not in vi: vi.add(b); q.append(b)
    if set(pos)-vi: er.append(f'isolados {set(pos)-vi}')
    return er,rotas
def desenha(rotas):
    from PIL import Image,ImageDraw,ImageFont
    F=lambda s,b=1: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
    CW,CH,M,T=214,150,30,110; I=Image.new('RGB',(CW*11+M*2,CH*8+T+M),(24,44,66)); d=ImageDraw.Draw(I)
    cor=lambda n:(88,158,74) if n<=5 else (150,168,62) if n<=10 else (206,158,58) if n<=20 else (204,108,52) if n<=32 else (170,64,66) if n<=46 else (112,58,128)
    c=lambda k:(M+pos[k][0]*CW+CW//2,T+pos[k][1]*CH+CH//2)
    for a,b in map(tuple,E): d.line([c(a),c(b)],fill=(214,196,150),width=10)
    RC={'aldeia':(90,190,255),'lunaria':(208,150,255),'folhaurea':(255,214,90),'rakkgor':(255,110,84)}
    for i,(v,r) in enumerate(rotas.items()):
        for a,b in zip(r,r[1:]):
            (x,y),(u,w)=c(a),c(b); o=(i-1.5)*9; dx,dy=(0,o) if y==w else (o,0); d.line([(x+dx,y+dy),(u+dx,w+dy)],fill=RC[v],width=7)
    for k in pos:
        x,y=c(k); w,h=88,50; n=NV.get(k); f=(238,226,190) if k in INI or not n else cor(n[0]); bd=RC.get(k,(255,240,160) if k==CID else (18,24,30)); d.rounded_rectangle([x-w,y-h,x+w,y+h],14,fill=f,outline=bd,width=7 if k in RC or k==CID else 3)
        tx=(34,26,20) if not n else (255,255,255); ps=nome[k].replace(' de Valsanthar',' Valsanthar').split(); L=['']
        for p in ps:
            if d.textlength((L[-1]+' '+p).strip(),F(17))>164: L.append(p)
            else: L[-1]=(L[-1]+' '+p).strip()
        t=L+[f'{n[0]}–{n[1]}' if n else ('Início: '+INI[k] if k in INI else 'Cidade grande' if k==CID else 'Cidade segura')]; hs=[21]*len(L)+[30 if n else 20]; yy=y-sum(hs)/2
        for s,hh in zip(t,hs): fo=F(24) if s is t[-1] and n else F(14) if s is t[-1] else F(17); d.text((x,yy+hh/2),s,font=fo,fill=tx,anchor='mm'); yy+=hh
        if k in NOVOS: d.rounded_rectangle([x+34,y-h-12,x+w+4,y-h+12],8,fill=(255,255,255)); d.text((x+63,y-h),'NOVO',font=F(14),fill=(190,40,40),anchor='mm')
    d.text((M,28),'Mundo novo: níveis e caminho de cada raça até a Cidade Real',font=F(34),fill=(255,244,214)); x=M
    for v in INI: d.line([(x,88),(x+44,88)],fill=RC[v],width=9); d.text((x+54,88),INI[v].capitalize(),font=F(22),fill=(255,244,214),anchor='lm'); x+=90+int(d.textlength(INI[v],F(22)))+20
    I.save(A+'mundo.png')
if __name__=='__main__':
    er,rotas=confere(); print('\n'.join(er) or 'TUDO CERTO')
    for v,r in rotas.items(): print(INI[v],':',' > '.join(nome[k]+(f' {NV[k][0]}-{NV[k][1]}' if k in NV else '') for k in r))
    json.dump(dict(mapas={k:dict(nome=nome[k],grade=pos[k],nivel=NV.get(k),seguro=k not in NV,vizinhos=sorted(V[k]),ref=REF.get(k,[])) for k in pos},inicio=INI,cidade=CID,dungeons={d:dict(mapa=m,nivel=[a,b]) for d,(m,a,b) in DG.items()},golpe_max=GOLPE_MAX),open(A+'mundo.json','w'),ensure_ascii=False,indent=1); desenha(rotas); assert not er
    fal=[x for l in REF.values() for x in l if not os.path.exists(A+'../aventura/ref/mapas/40graus/'+x+'.jpg')]
    if fal: print('sem a imagem aqui (ficam fora do repositório público):',len(fal))
