# O CONTINENTE: zonas, niveis, vilas e costa. Tudo em mil unidades (1 = 1000 px do jogo). Fonte unica do mapa novo.
W,H=70,58; K=70/50   # K: o desenho foi feito em 50x41,4
Z=dict( # zona: (nome, x, y, nivel min, max, bioma)
 clareira=('Clareira da Lua Nova',6,9,1,5,'lua'), vagalumes=('Bosque dos Vagalumes',8,15.2,5,9,'lua'), cervos=('Bosque dos Cervos',12.6,20,9,13,'bosque'),
 planicie=('Planície Rubra',45,7.5,1,5,'rubro'), garganta=('Garganta dos Saqueadores',44.3,13.6,5,9,'canion'), outono=('Bosque do Outono Eterno',38.8,17.4,9,13,'outono'),
 campos=('Campos do Moinho',6.5,31.5,1,5,'campo'), lago=('Lago Espelhado',9.5,25.6,5,9,'campo'), trigais=('Trigais da Encruzilhada',13.6,31,9,13,'trigo'),
 dourado=('Bosque Dourado',45,29,1,5,'dourado'), valsanthar=('Floresta de Valsanthar',43.6,22.6,5,9,'dourado'), savana=('Savana Dourada',38,27.2,9,13,'savana'),
 aldren=('Floresta de Aldren',18.2,23.4,12,16,'floresta'), pradaria=('Pradaria dos Lobos',30.6,23.2,13,17,'pradaria'), seco=('Desfiladeiro Seco',32.2,18,16,20,'canion'),
 velmor=('Ruínas de Velmor',17.8,28.6,15,19,'floresta'), costa=('Costa dos Naufrágios',18.6,33.8,18,22,'costa'), lodosos=('Pântano dos Lodosos',31,28.8,19,23,'pantano'),
 mata=('Mata Sombria',19.2,17.2,20,24,'sombria'), brumas=('Charco das Brumas',26.4,16.2,23,27,'pantano'),
 selva=('Selva Esmeralda',29.6,37.4,26,31,'selva'), mangue=('Mangue Assombrado',37.6,37.6,30,35,'mangue'),
 vidro=('Deserto de Vidro',30.6,12.6,27,32,'deserto'), fungos=('Vale dos Fungos Gigantes',25.6,11.6,31,36,'fungos'),
 picos=('Picos Gelados',18.6,11.2,35,40,'neve'), geleira=('Geleira Funda',12.4,9.2,39,44,'neve'), cristal=('Floresta de Cristal',19.2,5.8,43,47,'cristal'),
 abismo=('Abismo Arcano',25,6.2,46,50,'arcano'), ossos=('Vale dos Ossos',29.6,8.2,49,53,'ossos'),
 cinzas=('Cumes de Cinza',34.6,7.2,52,56,'cinza'), trono=('Trono da Tempestade',36.4,4.2,56,60,'cinza'))
V=dict( # vila: (nome, x, y, tipo, raca)
 capital=('Cidade Real de Aldren',24.6,21.6,'capital','humanos'), porto=('Porto de Brumamar',24.3,27.6,'porto','humanos'),
 ribeira=('Ribeira',5.2,32.6,'inicial','humanos'), lunaria=('Lunária',4.6,8.0,'inicial','elfos lunares'), folhaurea=('Folháurea',46.4,30.2,'inicial','elfos do sol'), rakkgor=("Rakk'Gor",46.6,6.2,'inicial','orcs'),
 moinho=('Encruzilhada do Trigo',13.4,29.4,'vila','humanos'), orvalho=('Refúgio do Orvalho',11.4,17.9,'vila','elfos lunares'), solar=('Vau do Sol',39.9,24.9,'vila','elfos do sol'), brasa=('Forte Machado Rubro',41.4,15.9,'vila','orcs'),
 lenha=('Vila da Lenha',20.6,23.6,'vila','humanos'), farol=('Farol Quebrado',20.6,35.0,'vila','humanos'), palafita=('Palafita',28.6,30.6,'vila','humanos'),
 vigia=('Posto da Bruma',24.4,17.4,'vila','todas'), sahrim=('Oásis de Sahrim',30.9,14.4,'vila','todas'), amanhecer=('Porto do Amanhecer',31.4,36.0,'vila','todas'),
 pedrafria=('Pedrafria',21.4,12.6,'vila','todas'), vidraca=('Última Lanterna',22.4,7.6,'vila','todas'), cinzeiro=('Cais das Cinzas',34.1,8.3,'vila','todas'))
CONT=[(3,6),(5.5,3.8),(9,4.2),(11,6.2),(13.5,5.2),(15.5,3.4),(19,2.4),(23,3.0),(26.5,2.8),(28.6,4.6),(30.4,5.4),(31.3,7.4),(31.6,9.6),(33.2,11.6),(36,12.6),(38.6,11.6),(40,8.6),(41,5.2),(43,3),(46.6,3.2),(48.6,5.6),(48.4,9),(46.6,12),(47.4,15.4),(45.6,18.4),(46.8,21.5),(46.2,24.5),(48.3,27.5),(48,31.5),(45,33.6),(41.6,32.6),(39,30.4),(35.6,31.8),(32.4,33.4),(29.4,32.8),(27.6,30.6),(26.4,28.4),(24.2,27.9),(22.6,29.6),(22.9,32.6),(22,35.6),(18.6,36.6),(15.2,35.2),(12.4,36.6),(9,35.4),(5.6,36.4),(2.8,34),(3.6,30.4),(5.2,27.6),(3.8,24.4),(5.6,21.6),(4.2,18.6),(2.2,15.4),(3.8,12),(2,9)]
ILHAS=[[(25,36.2),(28,35.1),(32,35.5),(35.6,34.9),(39.6,35.6),(42.4,37.6),(40.6,39.7),(36.4,39.4),(33.4,40.4),(29,40),(25.8,39.2),(24.2,37.8)],
 [(33,8.6),(33.2,6.2),(34.2,3.6),(36.4,2.3),(38.4,3.4),(38.8,5.8),(37.4,8.2),(35.2,9.6)],
 [(1.0,20),(2.0,19.3),(2.7,20.4),(1.8,21.5)],[(12.2,39.2),(14,38.6),(15.4,39.4),(13.8,40.2)],[(17.4,38.8),(18.6,38.4),(19.2,39.3),(18,39.8)],[(47.2,36),(48.7,35.5),(49,37),(47.9,37.6)],[(45,37.6),(46,37.3),(46.2,38.3),(45.2,38.5)],[(27.2,30.9+3.2),(27.9,33.9),(27.8,34.5)]]
LAGOS=[('Lago da Coroa',22.4,19.9,1.7,1.25),('Lago Espelhado',9.6,24.3,1.9,1.35),('Oásis',31.6,14.1,.45,.32),('Espelho da Lua',7.3,10.9,.75,.6),('Lago do Trono',36.5,4.4,.5,.42),("Olho-d'Água",17.75,22.75,.30,.21)]
RIOS=[[(18.4,8.6),(19.4,11.5),(17.6,14.2),(19.2,16),(21.2,17.6),(22.4,19.9)],[(22.4,19.9),(23.2,22.6),(22.2,25),(23.6,27),(24.3,28.6)],[(14.4,15.2),(12.2,17),(11,20.6),(9.6,24.3)],[(9.6,24.3),(8,27.2),(9.8,30.4),(8.6,33),(9,36)],[(36.4,15),(38,20),(36.6,23.4),(38.8,26),(37.2,29),(37.4,31.8)],[(44.6,18.6),(42.2,20.4),(43.4,24.6),(46.8,26)],[(29.2,24.8),(30,27),(29.4,30),(30.6,33.6)],[(29,35),(30.8,37.4),(29.6,40.2)],[(17.0,21.4),(17.55,22.2),(17.8,22.8),(18.5,23.6),(18.75,24.5),(19.5,25.3),(21,25.7),(22.25,25.2)]]
# travessias de barco ou ponte
PONTES=[((30.7,32.9),(30.9,35.7)),((31.0,8.7),(34.1,8.4))]
CAM=[('ribeira','moinho'),('moinho','lenha'),('lenha','capital'),('capital','porto'),('lunaria','orvalho'),('orvalho','lenha'),('orvalho','moinho'),('rakkgor','brasa'),('brasa','solar'),('folhaurea','solar'),('solar','capital'),('brasa','capital'),('moinho','farol'),('porto','palafita'),('porto','lenha'),('palafita','solar'),('palafita','amanhecer'),('capital','vigia'),('vigia','sahrim'),('sahrim','pedrafria'),('pedrafria','vidraca'),('vidraca','cinzeiro')]
