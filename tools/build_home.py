#!/usr/bin/env python3
"""Gera a página principal da G2G em 6 idiomas.

   /index.html            inglês (padrão); na 1ª visita manda para o idioma do sistema
   /pt/ /es/ /fr/ /de/ /it/  as outras línguas
Uso: python3 tools/build_home.py   (na raiz do repositório ge2gether)
Quem escolhe um idioma no seletor fica nele (localStorage 'g2g-lang').
Os textos ficam em T abaixo; a pasta /winterlight/ é do tools/build-site.py do repositório Winterlight.
"""
import os

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DOMINIO = 'https://ge2gether.app'
LANGS = ['en', 'pt', 'es', 'fr', 'de', 'it']
NOMES = {'en': 'English', 'pt': 'Português', 'es': 'Español', 'fr': 'Français', 'de': 'Deutsch', 'it': 'Italiano'}
HTML_LANG = {'en': 'en', 'pt': 'pt-BR', 'es': 'es', 'fr': 'fr', 'de': 'de', 'it': 'it'}
OG_LOCALE = {'en': 'en_US', 'pt': 'pt_BR', 'es': 'es_ES', 'fr': 'fr_FR', 'de': 'de_DE', 'it': 'it_IT'}
APP_STORE_ALT = {'en': 'Download on the App Store', 'pt': 'Baixar na App Store', 'es': 'Descargar en el App Store',
                 'fr': "Télécharger dans l'App Store", 'de': 'Laden im App Store', 'it': "Scarica su App Store"}
PLAY_ALT = {'en': 'Get it on Google Play', 'pt': 'Disponível no Google Play', 'es': 'Disponible en Google Play',
            'fr': 'Disponible sur Google Play', 'de': 'Jetzt bei Google Play', 'it': 'Disponibile su Google Play'}

T = {
'en': dict(
    more='Learn more', country='Brazil',
    flu_name='Fluency',
    title='G2G · Get 2 Gether – Apps for kids',
    desc='Apps for kids by G2G · Get 2 Gether: Winterlight, All About the Dollhouse, Scenes to Draw, Fluency and Play by Ear. No ads.',
    h1='Apps to play and learn',
    lead='Games and stories for children, with no ads and no rush. To play alone or together with a grown-up.',
    out='Out now', out_sub='On iPhone, iPad and Android, on phones and tablets.',
    wl_age='Ages 3 to 8', wl_txt='A Christmas treasure hunt: 32 big hand-drawn scenes, each with 12 hidden treasures to find.',
    bo_name='All About the Dollhouse', bo_age='Ages 5 to 8',
    bo_txt='A dollhouse with ten games: pack the suitcase, care for the baby, hair salon, kitchen, fashion show, slime and a party. Five friends to choose from.',
    no_ads='No ads', no_acc='No accounts', six='In 6 languages', narr='Narrated in 6 languages', offline='Works offline',
    soon='Coming soon', soon_sub='The next apps we are working on.', badge='Soon',
    flu_txt='For early readers: the story is silent and covered in mist, and comes to life when the child reads it aloud.',
    ouv_name='Play by Ear',
    ouv_txt='The phone gets things started and the fun happens away from the screen: hunts around the house and calm bedtime stories.',
    how='How we make them', p1='No ads', p2='No data collected from children', p3='Made for each age', p4='In several languages', p5='iPhone, iPad and Android phones and tablets',
    lang_label='Language'),
'pt': dict(
    more='Saiba mais', country='Brasil',
    flu_name='Fluência',
    title='G2G · Get 2 Gether – Apps para crianças',
    desc='Apps para crianças feitos pela G2G · Get 2 Gether: Winterlight, A Casa de Boneca dos Sonhos!, Cenários para Desenhar, Fluência e Brincar de Ouvir. Sem anúncios.',
    h1='Apps para brincar e aprender',
    lead='Jogos e histórias para crianças, sem anúncios e sem pressa. Para brincar sozinho ou junto com quem cuida.',
    out='Já nas lojas', out_sub='No iPhone, no iPad e no Android, em celulares e tablets.',
    wl_age='3 a 8 anos', wl_txt='Uma caça ao tesouro de Natal: 32 cenas grandes desenhadas à mão, cada uma com 12 tesouros escondidos para encontrar.',
    bo_name='A Casa de Boneca dos Sonhos!', bo_age='5 a 8 anos',
    bo_txt='Uma casa de bonecas com dez brincadeiras: arrumar a mala, cuidar da bebê, salão de cabelo, cozinha, desfile, slime e festa. Cinco amigas para escolher.',
    no_ads='Sem anúncios', no_acc='Sem cadastro', six='Em 6 idiomas', narr='Narração em 6 idiomas', offline='Funciona sem internet',
    soon='Em construção', soon_sub='Os próximos apps que estamos preparando.', badge='Em breve',
    flu_txt='Para quem está aprendendo a ler: a história está muda e coberta de névoa, e ganha vida quando a criança lê em voz alta.',
    ouv_name='Brincar de Ouvir',
    ouv_txt='O celular dá a partida e a brincadeira acontece fora da tela: procuras pela casa e histórias calmas para a hora de dormir.',
    how='Nosso jeito', p1='Sem anúncios', p2='Sem coleta de dados das crianças', p3='Feitos para cada idade', p4='Em vários idiomas', p5='iPhone, iPad e Android, em celulares e tablets',
    lang_label='Idioma'),
'es': dict(
    more='Más información', country='Brasil',
    flu_name='Fluidez',
    title='G2G · Get 2 Gether – Apps para niños',
    desc='Apps para niños de G2G · Get 2 Gether: Winterlight, Todo sobre Muñecas, Escenarios para Dibujar, Fluidez y Jugar a Escuchar. Sin anuncios.',
    h1='Apps para jugar y aprender',
    lead='Juegos e historias para niños, sin anuncios y sin prisa. Para jugar solos o junto a un adulto.',
    out='Ya disponibles', out_sub='En iPhone, iPad y Android, en móviles y tabletas.',
    wl_age='De 3 a 8 años', wl_txt='Una búsqueda del tesoro navideña: 32 grandes escenas dibujadas a mano, cada una con 12 tesoros escondidos.',
    bo_name='Todo sobre Muñecas', bo_age='De 5 a 8 años',
    bo_txt='Una casa de muñecas con diez juegos: hacer la maleta, cuidar al bebé, peluquería, cocina, desfile, slime y una fiesta. Cinco amigas para elegir.',
    no_ads='Sin anuncios', no_acc='Sin registro', six='En 6 idiomas', narr='Narrado en 6 idiomas', offline='Funciona sin internet',
    soon='En construcción', soon_sub='Las próximas apps que estamos preparando.', badge='Pronto',
    flu_txt='Para quienes empiezan a leer: la historia está muda y cubierta de niebla, y cobra vida cuando el niño la lee en voz alta.',
    ouv_name='Jugar a Escuchar',
    ouv_txt='El móvil da la salida y la diversión ocurre fuera de la pantalla: búsquedas por la casa e historias tranquilas para dormir.',
    how='Nuestra forma de hacerlas', p1='Sin anuncios', p2='Sin recoger datos de los niños', p3='Pensadas para cada edad', p4='En varios idiomas', p5='iPhone, iPad y Android, en móviles y tabletas',
    lang_label='Idioma'),
'fr': dict(
    more='En savoir plus', country='Brésil',
    flu_name='Fluence',
    title='G2G · Get 2 Gether – Applis pour enfants',
    desc='Applis pour enfants par G2G · Get 2 Gether : Winterlight, Tout sur les Poupées, Décors à Dessiner, Fluence et Jouer à Écouter. Sans publicité.',
    h1='Des applis pour jouer et apprendre',
    lead='Des jeux et des histoires pour enfants, sans publicité et sans se presser. Pour jouer seul ou avec un adulte.',
    out='Déjà disponibles', out_sub="Sur iPhone, iPad et Android, téléphones et tablettes.",
    wl_age='De 3 à 8 ans', wl_txt='Une chasse au trésor de Noël : 32 grandes scènes dessinées à la main, chacune avec 12 trésors cachés à trouver.',
    bo_name='Tout sur les Poupées', bo_age='De 5 à 8 ans',
    bo_txt='Une maison de poupées avec dix jeux : faire la valise, soigner le bébé, salon de coiffure, cuisine, défilé, slime et une fête. Cinq amies au choix.',
    no_ads='Sans publicité', no_acc='Sans compte', six='En 6 langues', narr='Narration en 6 langues', offline='Fonctionne hors ligne',
    soon='En préparation', soon_sub='Les prochaines applis sur lesquelles nous travaillons.', badge='Bientôt',
    flu_txt="Pour les jeunes lecteurs : l'histoire est muette et couverte de brume, et elle prend vie quand l'enfant la lit à voix haute.",
    ouv_name='Jouer à Écouter',
    ouv_txt="Le téléphone donne le départ et le jeu se passe loin de l'écran : chasses dans la maison et histoires calmes pour le coucher.",
    how='Notre façon de faire', p1='Sans publicité', p2='Aucune donnée collectée sur les enfants', p3='Pensées pour chaque âge', p4='En plusieurs langues', p5='iPhone, iPad et Android, téléphones et tablettes',
    lang_label='Langue'),
'de': dict(
    more='Mehr erfahren', country='Brasilien',
    flu_name='Lesefluss',
    title='G2G · Get 2 Gether – Apps für Kinder',
    desc='Apps für Kinder von G2G · Get 2 Gether: Winterlight, Alles über Puppen, Landschaften zum Malen, Lesefluss und Spielen mit den Ohren. Ohne Werbung.',
    h1='Apps zum Spielen und Lernen',
    lead='Spiele und Geschichten für Kinder, ohne Werbung und ohne Zeitdruck. Allein oder zusammen mit einem Erwachsenen.',
    out='Jetzt erhältlich', out_sub='Für iPhone, iPad und Android, auf Handy und Tablet.',
    wl_age='3 bis 8 Jahre', wl_txt='Eine weihnachtliche Schatzsuche: 32 große, handgezeichnete Szenen mit je 12 versteckten Schätzen.',
    bo_name='Alles über Puppen', bo_age='5 bis 8 Jahre',
    bo_txt='Ein Puppenhaus mit zehn Spielen: Koffer packen, Baby pflegen, Friseursalon, Küche, Modenschau, Schleim und eine Party. Fünf Freundinnen zur Auswahl.',
    no_ads='Ohne Werbung', no_acc='Ohne Konto', six='In 6 Sprachen', narr='Erzählt in 6 Sprachen', offline='Funktioniert offline',
    soon='In Arbeit', soon_sub='Die nächsten Apps, an denen wir arbeiten.', badge='Bald',
    flu_txt='Für Leseanfänger: Die Geschichte ist stumm und von Nebel bedeckt und erwacht zum Leben, wenn das Kind sie laut vorliest.',
    ouv_name='Spielen mit den Ohren',
    ouv_txt='Das Handy gibt den Startschuss, und der Spaß passiert abseits des Bildschirms: Suchspiele im Haus und ruhige Gutenachtgeschichten.',
    how='So machen wir sie', p1='Ohne Werbung', p2='Keine Daten von Kindern', p3='Für jedes Alter gemacht', p4='In mehreren Sprachen', p5='iPhone, iPad und Android, auf Handy und Tablet',
    lang_label='Sprache'),
'it': dict(
    more='Scopri di più', country='Brasile',
    flu_name='Fluidità',
    title='G2G · Get 2 Gether – App per bambini',
    desc='App per bambini di G2G · Get 2 Gether: Winterlight, Tutto sulle Bambole, Scenari da Disegnare, Fluidità e Giocare ad Ascoltare. Senza pubblicità.',
    h1='App per giocare e imparare',
    lead='Giochi e storie per bambini, senza pubblicità e senza fretta. Da giocare da soli o insieme a un adulto.',
    out='Già disponibili', out_sub='Su iPhone, iPad e Android, su smartphone e tablet.',
    wl_age='Dai 3 agli 8 anni', wl_txt='Una caccia al tesoro di Natale: 32 grandi scene disegnate a mano, ognuna con 12 tesori nascosti da trovare.',
    bo_name='Tutto sulle Bambole', bo_age='Dai 5 agli 8 anni',
    bo_txt='Una casa delle bambole con dieci giochi: fare la valigia, curare la bebè, parrucchiere, cucina, sfilata, slime e una festa. Cinque amiche tra cui scegliere.',
    no_ads='Senza pubblicità', no_acc='Senza account', six='In 6 lingue', narr='Narrato in 6 lingue', offline='Funziona offline',
    soon='In arrivo', soon_sub='Le prossime app a cui stiamo lavorando.', badge='Presto',
    flu_txt="Per chi impara a leggere: la storia è muta e coperta di nebbia, e prende vita quando il bambino la legge ad alta voce.",
    ouv_name='Giocare ad Ascoltare',
    ouv_txt='Il telefono dà il via e il gioco avviene lontano dallo schermo: cacce in casa e storie tranquille per la nanna.',
    how='Il nostro modo di farle', p1='Senza pubblicità', p2='Nessun dato raccolto sui bambini', p3='Pensate per ogni età', p4='In più lingue', p5='iPhone, iPad e Android, su smartphone e tablet',
    lang_label='Lingua'),
}

# oferta de lançamento da Casa de Boneca e textos do carrossel
EXTRA = {
'en': dict(promo_tag='Launch offer', promo_h='50% off All About the Dollhouse',
  promo_txt='Your first subscription costs half: the first 3 months of the monthly plan, or the whole first year of the annual plan.',
  promo_small='Until February 28, 2027, for each account’s first subscription. The store shows the price for your country.',
  prev='Previous', next='Next', shot='Screenshot'),
'pt': dict(promo_tag='Oferta de lançamento', promo_h='50% de desconto na Casa de Boneca dos Sonhos!',
  promo_txt='A primeira assinatura sai pela metade do preço: os 3 primeiros meses no plano mensal ou o primeiro ano inteiro no plano anual.',
  promo_small='Até 28 de fevereiro de 2027, só na primeira assinatura de cada conta. Preços no Brasil; em outros países, a loja mostra o valor local.',
  prev='Anterior', next='Próxima', shot='Tela'),
'es': dict(promo_tag='Oferta de lanzamiento', promo_h='50% de descuento en Todo sobre Muñecas',
  promo_txt='La primera suscripción cuesta la mitad: los 3 primeros meses del plan mensual o todo el primer año del plan anual.',
  promo_small='Hasta el 28 de febrero de 2027, solo en la primera suscripción de cada cuenta. La tienda muestra el precio de tu país.',
  prev='Anterior', next='Siguiente', shot='Captura'),
'fr': dict(promo_tag='Offre de lancement', promo_h='-50 % sur Tout sur les Poupées',
  promo_txt='Le premier abonnement est à moitié prix : les 3 premiers mois de la formule mensuelle, ou toute la première année de la formule annuelle.',
  promo_small='Jusqu’au 28 février 2027, pour le premier abonnement de chaque compte. La boutique affiche le prix de votre pays.',
  prev='Précédent', next='Suivant', shot='Capture d’écran'),
'de': dict(promo_tag='Einführungsangebot', promo_h='50 % Rabatt auf Alles über Puppen',
  promo_txt='Das erste Abo kostet die Hälfte: die ersten 3 Monate im Monatsabo oder das ganze erste Jahr im Jahresabo.',
  promo_small='Bis 28. Februar 2027, nur für das erste Abo jedes Kontos. Der Store zeigt den Preis für dein Land.',
  prev='Zurück', next='Weiter', shot='Bildschirmfoto'),
'it': dict(promo_tag='Offerta di lancio', promo_h='Sconto del 50% su Tutto sulle Bambole',
  promo_txt='Il primo abbonamento costa la metà: i primi 3 mesi del piano mensile o tutto il primo anno del piano annuale.',
  promo_small='Fino al 28 febbraio 2027, solo per il primo abbonamento di ogni account. Lo store mostra il prezzo del tuo paese.',
  prev='Precedente', next='Successiva', shot='Schermata'),
}
for _l in T:
    T[_l].update(EXTRA[_l])

# próximo lançamento: Cenários para Desenhar (antes Desenhar com Arte); o nome muda com o idioma (nx_nome)
PROXIMO = {
'en': dict(nx_nome='Scenes to Draw', nx_h='Next launches', nx_sub='Almost ready: we are testing them now.', nx_age='Ages 3 and up',
  nx_txt='Ready-made scenes, your child draws the rest: 35 places in 3D with plenty of empty space, 22 drawing tools and 254 stickers. The tools change with the child’s age. Every scene also comes as a coloring page to print on A4 or Letter.',
  nx_cta='Coming soon to the App Store and Google Play', nx_dev='For iPhone, iPad and Android', nx_alt='A tablet and a phone showing a 3D farm, with crayons and balloons'),
'pt': dict(nx_nome='Cenários para Desenhar', nx_h='Próximos lançamentos', nx_sub='Quase prontos: já estamos testando.', nx_age='A partir de 3 anos',
  nx_txt='Cenários prontos, a criança desenha o resto: 35 lugares em 3D com bastante espaço livre, 22 ferramentas de desenho e 254 adesivos. As ferramentas mudam com a idade da criança. Cada cenário também vira página para colorir, para imprimir em A4 ou Carta.',
  nx_cta='Em breve na App Store e no Google Play', nx_dev='Para iPhone, iPad e Android', nx_alt='Tablet e celular mostrando uma fazenda em 3D, com gizes de cera e balões'),
'es': dict(nx_nome='Escenarios para Dibujar', nx_h='Próximos lanzamientos', nx_sub='Casi listas: ya las estamos probando.', nx_age='Desde 3 años',
  nx_txt='Escenarios listos, el niño dibuja el resto: 35 lugares en 3D con mucho espacio libre, 22 herramientas de dibujo y 254 pegatinas. Las herramientas cambian según la edad del niño. Cada escenario es también una página para colorear que se imprime en A4 o Carta.',
  nx_cta='Próximamente en la App Store y Google Play', nx_dev='Para iPhone, iPad y Android', nx_alt='Tableta y móvil con una granja en 3D, crayones y globos'),
'fr': dict(nx_nome='Décors à Dessiner', nx_h='Prochains lancements', nx_sub='Presque prêtes : nous les testons en ce moment.', nx_age='Dès 3 ans',
  nx_txt="Des décors prêts, l’enfant dessine le reste : 35 lieux en 3D avec beaucoup d’espace libre, 22 outils de dessin et 254 autocollants. Les outils s’adaptent à l’âge de l’enfant. Chaque décor existe aussi en coloriage à imprimer, en A4 ou Lettre.",
  nx_cta="Bientôt sur l’App Store et Google Play", nx_dev='Pour iPhone, iPad et Android', nx_alt='Tablette et téléphone montrant une ferme en 3D, avec des craies et des ballons'),
'de': dict(nx_nome='Landschaften zum Malen', nx_h='Als Nächstes', nx_sub='Fast fertig: Wir testen sie gerade.', nx_age='Ab 3 Jahren',
  nx_txt='Fertige Landschaften, dein Kind malt den Rest: 35 Orte in 3D mit viel freiem Platz, 22 Malwerkzeuge und 254 Sticker. Die Werkzeuge passen sich dem Alter des Kindes an. Jede Landschaft gibt es auch als Ausmalbild zum Ausdrucken, in A4 oder Letter.',
  nx_cta='Bald im App Store und bei Google Play', nx_dev='Für iPhone, iPad und Android', nx_alt='Tablet und Handy mit einem Bauernhof in 3D, Wachsmalstiften und Luftballons'),
'it': dict(nx_nome='Scenari da Disegnare', nx_h='Prossimi lanci', nx_sub='Quasi pronte: le stiamo già provando.', nx_age='Dai 3 anni',
  nx_txt="Scenari pronti, il bambino disegna il resto: 35 posti in 3D con tanto spazio libero, 22 strumenti da disegno e 254 adesivi. Gli strumenti cambiano con l’età del bambino. Ogni scenario è anche una pagina da colorare da stampare, in A4 o Lettera.",
  nx_cta='Presto su App Store e Google Play', nx_dev='Per iPhone, iPad e Android', nx_alt='Tablet e telefono con una fattoria in 3D, pastelli e palloncini'),
}
for _l in T:
    T[_l].update(PROXIMO[_l])

# segundo próximo lançamento: Brincar de Ouvir (o app só fala português; os outros idiomas avisam)
OUVIR = {
'en': dict(ou_age='Ages 4 and up', ou_f1='With a grown-up nearby', ou_f2='In Portuguese',
  ou_txt='The phone gets things started and the fun happens away from the screen: the child hunts for things around the house and invents the story with a grown-up. 9 ready-made adventures, plus a game made up together. At bedtime, 10 calm stories the child chooses lying down, without getting out of bed.',
  ou_cta='Coming soon to the App Store and Google Play', ou_dev='For iPhone, iPad and Android', ou_alt='A sunny living room ready for a treasure hunt and a child’s bedroom at night with a little firefly'),
'pt': dict(ou_age='A partir de 4 anos', ou_f1='Com um adulto por perto', ou_f2='Dormir funciona sem internet',
  ou_txt='O celular dá a partida e a brincadeira acontece fora da tela: a criança procura coisas pela casa e inventa a história junto com o adulto. São 9 aventuras prontas, além da brincadeira inventada juntos. Na hora de dormir, 10 histórias calmas que a criança escolhe deitada, sem sair da cama.',
  ou_cta='Em breve na App Store e no Google Play', ou_dev='Para iPhone, iPad e Android', ou_alt='Uma sala ensolarada pronta para uma caça ao tesouro e o quarto de uma criança à noite, com um vaga-lume'),
'es': dict(ou_age='Desde 4 años', ou_f1='Con un adulto cerca', ou_f2='En portugués',
  ou_txt='El móvil da la salida y la diversión ocurre fuera de la pantalla: el niño busca cosas por la casa e inventa la historia con un adulto. 9 aventuras listas, además del juego inventado juntos. A la hora de dormir, 10 historias tranquilas que el niño elige acostado, sin levantarse de la cama.',
  ou_cta='Próximamente en la App Store y Google Play', ou_dev='Para iPhone, iPad y Android', ou_alt='Una sala soleada lista para una búsqueda del tesoro y el cuarto de un niño de noche, con una luciérnaga'),
'fr': dict(ou_age='Dès 4 ans', ou_f1='Avec un adulte à côté', ou_f2='En portugais',
  ou_txt="Le téléphone donne le départ et le jeu se passe loin de l’écran : l’enfant cherche des choses dans la maison et invente l’histoire avec un adulte. 9 aventures prêtes, plus le jeu inventé ensemble. Au coucher, 10 histoires calmes que l’enfant choisit allongé, sans sortir du lit.",
  ou_cta="Bientôt sur l’App Store et Google Play", ou_dev='Pour iPhone, iPad et Android', ou_alt='Un salon ensoleillé prêt pour une chasse au trésor et une chambre d’enfant la nuit, avec une luciole'),
'de': dict(ou_age='Ab 4 Jahren', ou_f1='Mit einem Erwachsenen in der Nähe', ou_f2='Auf Portugiesisch',
  ou_txt='Das Handy gibt den Startschuss, und der Spaß passiert abseits des Bildschirms: Das Kind sucht Dinge im Haus und erfindet die Geschichte mit einem Erwachsenen. 9 fertige Abenteuer und dazu ein gemeinsam erfundenes Spiel. Zum Schlafengehen 10 ruhige Geschichten, die das Kind im Liegen auswählt, ohne aufzustehen.',
  ou_cta='Bald im App Store und bei Google Play', ou_dev='Für iPhone, iPad und Android', ou_alt='Ein sonniges Wohnzimmer für eine Schatzsuche und ein Kinderzimmer bei Nacht mit einem Glühwürmchen'),
'it': dict(ou_age='Dai 4 anni', ou_f1='Con un adulto vicino', ou_f2='In portoghese',
  ou_txt="Il telefono dà il via e il gioco avviene lontano dallo schermo: il bambino cerca cose in casa e inventa la storia con un adulto. 9 avventure pronte, più il gioco inventato insieme. All’ora della nanna, 10 storie tranquille che il bambino sceglie sdraiato, senza alzarsi dal letto.",
  ou_cta='Presto su App Store e Google Play', ou_dev='Per iPhone, iPad e Android', ou_alt='Un soggiorno soleggiato pronto per una caccia al tesoro e la cameretta di notte, con una lucciola'),
}
for _l in T:
    T[_l].update(OUVIR[_l])

# preços só onde a moeda é certa (Brasil, nas duas lojas)
PRECOS = {'pt': '<div class="prices"><div>Mensal<b>R$ 19,90</b>nos 3 primeiros meses · <s>R$ 39,90</s></div>'
                '<div>Anual<b>R$ 119,90</b>no primeiro ano · <s>R$ 239,90</s></div></div>'}
N_SHOTS = {'bonecas': 10, 'winterlight': 5}


def carrossel(app, nome, classe):
    """Capturas da App Store de cada idioma (img/<idioma>/<app>-NN.jpg)."""
    imgs = ''.join('<img src="{R}img/{L}/%s-%02d.jpg" alt="%s · {shot} %d" loading="lazy">' % (app, i, nome, i)
                   for i in range(1, N_SHOTS[app] + 1))
    return ('<div class="car %s"><button class="prev" type="button" aria-label="{prev}">‹</button>'
            '<div class="shots">%s</div><button class="next" type="button" aria-label="{next}">›</button></div>' % (classe, imgs))



def url(l):
    return DOMINIO + '/' if l == 'en' else '%s/%s/' % (DOMINIO, l)


def href(de, para):
    """Link relativo da página do idioma `de` para a do idioma `para`."""
    if de == 'en':
        return './' if para == 'en' else para + '/'
    return '../' if para == 'en' else ('./' if para == de else '../' + para + '/')


REDIRECT = '''<script>
/* 1ª visita: manda para o idioma do sistema. Quem escolhe no seletor fica nele. */
(function(){try{var s=localStorage.getItem('g2g-lang'),ok={pt:1,es:1,fr:1,de:1,it:1},t=null;
 if(s){if(ok[s])t=s}else{var L=navigator.languages||[navigator.language||'en'];for(var i=0;i<L.length;i++){var c=String(L[i]).toLowerCase().slice(0,2);if(c==='en')break;if(ok[c]){t=c;break}}}
 if(t)location.replace(t+'/'+location.search+location.hash)}catch(e){}})();
</script>
'''

SAVE = '''<script>
document.querySelectorAll('.lang a').forEach(function(a){a.addEventListener('click',function(){try{localStorage.setItem('g2g-lang',a.dataset.l)}catch(e){}})});
</script>
'''


def render(l):
    t = T[l]
    r = '' if l == 'en' else '../'
    alts = '\n'.join('<link rel="alternate" hreflang="%s" href="%s">' % (HTML_LANG[x], url(x)) for x in LANGS)
    alts += '\n<link rel="alternate" hreflang="x-default" href="%s">' % url('en')
    langs = '\n    '.join('<a href="%s" data-l="%s" lang="%s"%s>%s</a>' % (
        href(l, x), x, HTML_LANG[x], ' aria-current="page"' if x == l else '', x.upper()) for x in LANGS)
    s = TEMPLATE
    s = s.replace('{WL_SHOTS}', carrossel('winterlight', 'Winterlight', 'port'))
    s = s.replace('{BO_SHOTS}', carrossel('bonecas', t['bo_name'], 'land'))
    s = s.replace('{PROMO_PRICES}', PRECOS.get(l, ''))
    s = s.replace('{R}', r).replace('{REDIRECT}', REDIRECT if l == 'en' else '').replace('{SAVE}', SAVE)
    s = s.replace('{HTML_LANG}', HTML_LANG[l]).replace('{URL}', url(l)).replace('{ALTS}', alts)
    s = s.replace('{OG_LOCALE}', OG_LOCALE[l]).replace('{LANGS}', langs)
    s = s.replace('{APPLE_ALT}', APP_STORE_ALT[l]).replace('{PLAY_ALT}', PLAY_ALT[l]).replace('{L}', l)
    for k, v in t.items():
        s = s.replace('{%s}' % k, v)
    return s


TEMPLATE = open(os.path.join(RAIZ, 'tools', 'home_template.html'), encoding='utf-8').read()

for l in LANGS:
    d = RAIZ if l == 'en' else os.path.join(RAIZ, l)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(render(l))
    print('ok', l)
