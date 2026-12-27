"""Comidas e bebidas típicas (uma de cada por taverna). Itens tip_* em base.js e ícones img/comidas.png (arte do dono, 26/dez). Rodar depois de historias.py, quantas vezes quiser."""
import json,os,sys
F='base.js'; B=json.loads(open(F).read()[len('const B='):].rstrip().rstrip(';'))
# taverneiros, preço, (comida, efeito, texto), (bebida, efeito, texto)
T=[(['rosalva'],60,('Ensopado do Salgueiro',{'vida':.10},'Receita da mãe da Rosalva. O segredo é não apressar a cenoura.'),('Cidra do Moinho',{'mana':.05,'rmana':.01},'Feita com as maçãs que o Tomé não usou na torta.')),
(['hilda'],150,('Torta Real de Carne',{'dano':.06},'A mesma que o rei come escondido na cozinha.'),('Hidromel da Coroa',{'xp':.10},'Dizem que dá sabedoria. Dá, pelo menos, vontade de contar histórias.')),
(['bento'],120,('Caldeirada de Brumamar',{'regen':.006},'Tudo o que o mar deu hoje, e um pouco do que ele deu ontem.'),('Rum do Capitão',{'crit':.05},'Faz a mão tremer. Na direção certa.')),
(['maeva'],260,('Espetinho do Amanhecer',{'vel':.07},'Camarão com tâmara. Parece errado até a primeira mordida.'),('Chá de Hibisco',{'rec':.06},'Azedinho e gelado. A cabeça clareia na hora.')),
(['jamal'],320,('Cuscuz das Dunas',{'def':.06},'Pesa pouco na mochila e muito no estômago.'),('Leite com Canela de Sahrim',{'cura':.12},'O camelo se chama Doçura. O leite também devia.')),
(['grok'],200,('Costela na Brasa Gor',{'dano':.05,'vida':.04},'Come-se com a mão. Quem pede garfo dorme lá fora.'),('Cerveja de Cacto',{'sangue':.03},'Verde, forte e com um espinho no fundo, para dar sorte.')),
(['elowen','lorien'],200,('Pão-Folha com Mel',{'mana':.12},'Cada nervura é marcada à mão. Leva uma tarde inteira.'),('Néctar do Sol',{'cura':.08,'regen':.003},'Brilha no copo. E um pouco em quem bebe.')),
(['lirien'],200,('Sopa de Cogumelo Lunar',{'crit':.04,'mana':.04},'Os cogumelos param de brilhar quando ficam prontos. Estes ainda não pararam.'),('Chá da Lua Nova',{'vel':.05,'rmana':.008},'O vapor sempre sobe em forma de lua. Ninguém sabe por quê.')),
(['mgn_oddvar'],700,('Caldo de Osso da Halla',{'def':.05,'vida':.05},'Está no fogo há onze anos. Só se completa a água.'),('Quentão da Última Chama',{'dano':.04,'crit':.03},'A chaminha em cima é da fogueira da vila. Não assopre.')),
(['mgn_hilda'],900,('Pernil de Mamute',{'vida':.12},'Porção de gigante. Porção pequena de gigante.'),('Leite de Rena dos Skarn',{'def':.04,'regen':.004},'Vem com gelo, com nata e com um pouco de rena.'))]
K=lambda i:'tip_%d'%i
B['it']={k:v for k,v in B['it'].items() if not k.startswith('tip_')}; B['ic'].update({K(i):['comidas',i,20] for i in range(20)}); B['loj']={k:[a for a in v if not a[0].startswith('tip_')] for k,v in B['loj'].items()}; n=0
for i,(q,p,c,b) in enumerate(T):
    for j,(nm,ef,tx) in enumerate((c,b)): B['it'][K(n)]=dict(n=nm,ic=K(n),ty='food' if j==0 else 'drink',q='u',rq=1,tp=ef,d=tx); [B['loj'][k].insert(j,[K(n),p if j==0 else round(p*.8)]) for k in q]; n+=1
open(F,'w').write('const B='+json.dumps(B,ensure_ascii=False,separators=(',',':'))+';'); print(n,'comidas típicas')
if 'arte' in sys.argv:
    from PIL import Image
    a=Image.open('/mnt/user-data/uploads/4341fb72-image.png').convert('RGB'); X=[(11,257),(262,503),(507,749),(754,995),(999,1243)]; Y=[(154,386),(392,625),(631,855),(860,1096)]; W=Image.new('RGB',(20*128,128)); print(a.size)
    for i in range(20): (x0,x1),(y0,y1)=X[i%5],Y[i//5]; W.paste(a.crop((x0,y0,x1,y1)).resize((128,128),Image.LANCZOS),(i*128,0))
    W.save('/home/claude/dallarian/aventura/jogo/img/comidas.png'); W.crop((0,0,1280,128)).save('/tmp/z.png')
