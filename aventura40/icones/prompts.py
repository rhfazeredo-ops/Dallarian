import json,re
from PIL import Image
P=json.load(open('p0.json')); O='/home/claude/icones/out/'
N='hud_talentos hud_historia hud_colecao hud_conquistas hud_reputacao hud_missoes hud_dungeons hud_mapa hud_bolsa hud_menu hud_correr hud_montar brasao_humano brasao_gor brasao_lua brasao_sol cadeado seta moeda_ouro moeda_prata hab2_19 hab2_23 i_engr i_grupo'.split()
W=Image.new('RGB',(1536,1024),(0,255,0)); S=238; gx=(1536-6*S)/7; gy=(1024-4*S)/5
for j,n in enumerate(N):
    a=Image.open(O+n+'.png').convert('RGBA'); a=a.crop(a.getbbox()); e=S*.86/max(a.size); a=a.resize((round(a.width*e),round(a.height*e)),Image.LANCZOS); q=Image.new('RGBA',(S,S),(20,24,52,255)); q.alpha_composite(a,((S-a.width)//2,(S-a.height)//2)); W.paste(q.convert('RGB'),(round(gx+j%6*(S+gx)),round(gy+j//6*(S+gy))))
W.save('pg/ref/guia_estilo.jpg',quality=94,subsampling=0)
V=re.search(r'ESTILO: .*?existentes\.',P[0]['p'],re.S)[0]; V2=V.replace('ícone de MMORPG','MMORPG')
E='ESTILO: arte de MMORPG 3D low poly estilizado, na linha de Albion Online, igual à imagem-guia. Formas grossas e simples, com chanfros largos e facetas planas bem visíveis. Cores vivas e chapadas, sem textura desenhada por cima. Ouro amarelo e prata clara com brilho forte nas quinas, couro alaranjado, madeira quente, cristais que brilham por dentro. Luz quente vinda de cima à esquerda, sombra azulada suave, fio de luz azul na borda direita, contorno fino escuro. Parece uma peça 3D fotografada, não uma pintura. Sem pixel art, sem desfoque, sem textura realista, sem traço de desenho. Desenho original, sem logos nem símbolos de jogos existentes.'
g='o mesmo da imagem-guia do começo desta conversa'
for p in P[1:]:
    t=p['p']; assert V in t or V2 in t; t=t.replace(V,E).replace(V2,E); assert 'o mesmo da primeira folha desta conversa' in t; p['p']=t.replace('o mesmo da primeira folha desta conversa',g)
lista=['estrela de cristal roxa com aro de ouro; livro aberto com fita vermelha; baú aberto com moedas e joias; troféu de ouro com estrela vermelha; estandarte azul com louros; pergaminho com selo vermelho','portal de pedra com energia roxa; mapa dobrado com marcador vermelho; mochila de couro com cobertor azul; grimório azul com joia; bota com asa; cabeça de cavalo com rédea vermelha','escudo azul com flor-de-lis; escudo vermelho com dois machados cruzados; escudo roxo com lua e estrela; escudo vermelho com sol; cadeado de ouro; seta de ouro para a esquerda','moeda de ouro com coroa; moeda de prata com lua; poção vermelha com aro de ouro; poção azul grande com joia; engrenagem de ouro; três soldados de elmo']
fmt=re.search(r'FORMATO: .*?\n\nREGRAS: .*?\n',P[0]['p'],re.S)[0].strip()
guia=dict(id='f01',g='Comece aqui',h='Guia de estilo',t='Mande esta primeiro. Não gera imagem, então não gasta crédito de imagem. São os ícones novos que já estão no jogo.',r='guia_estilo.jpg',n=1,p='''A imagem anexada é o GUIA DE ESTILO do meu jogo, um RPG de fantasia de celular. Não gere nenhuma imagem agora.

Nas próximas mensagens vou mandar folhas com desenhos antigos, e você vai redesenhar cada uma exatamente neste estilo: mesmo material, mesma luz, mesmo tipo de faceta, mesma força de cor e mesmo acabamento.

'''+E+'''

Responda só "Entendi o estilo" e espere a próxima folha.''')
op=dict(id='f36',g='Opcional',h='Folha 36',t='HUD, menu, brasões, moedas e poções. Estes já estão prontos no jogo: gere só se quiser outra versão',r='guia_estilo.jpg',n=24,p='Redesenhe todos os ícones da imagem anexada com mais detalhe e acabamento, no mesmo estilo. Mantenha o mesmo objeto, as mesmas cores, a mesma ordem e a mesma posição de cada um. Não junte, não repita e não pule nenhum.\n\n'+E+'\n\n'+fmt+'\n\nO QUE É CADA UM, da esquerda para a direita:\n'+'\n'.join(f'Linha {i+1}: {x}.' for i,x in enumerate(lista)))
P=[guia]+P[1:]+[op]
json.dump(P,open('pg/p.json','w'),ensure_ascii=False,indent=0)
s=open('i0.html').read()
def tr(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
tr(s[s.index('<ol>'):s.index('</ol>')+5],'<ol><li>Abra <b>uma conversa nova</b> no ChatGPT e mande o <b>guia de estilo</b> com o prompt dele. Essa mensagem não gera imagem.</li><li><b>Na mesma conversa</b>, mande uma folha por vez: anexe a referência e cole o prompt.</li><li>Mande cada imagem pronta para o Claude, dizendo o número da folha.</li><li>Se o ChatGPT começar a fugir do estilo, abra outra conversa e mande o guia de novo.</li></ol>')
tr("mk('h3','','Folha '+(i+1))","mk('h3','',p.h||'Folha '+(i+1))")
tr("im.alt='Referência da folha '+(i+1)","im.alt='Referência: '+(p.h||'folha '+(i+1))")
i=s.index('content="Lista de 35'); j=s.index('"',i+9); s=s[:i]+'content="Prompts para refazer no ChatGPT os ícones e imagens do jogo Pequena Aventura em 3D low poly estilizado. Começa por um guia de estilo; cada folha tem a imagem de referência para baixar, um botão para copiar o prompt e uma marca de pronto.'+s[j:]
open('pg/index.html','w').write(s); print(len(P),max(len(p['p']) for p in P)); print(P[9]['p'][:1500])
