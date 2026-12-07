from models import Team, Players

#Players to their teams
Arsenal_Players = Players('David Raya' , 'William Saliba' , 'Declan Rice' ,'Bukayo Saka' , 'Martin Ødegaard')
PSG_Players = Players('Matvey Safonov' , 'Achraf Hakimi' , 'Vitinha' , 'Ousmane Dembélé' , 'Marquinhos')
RealMadrid_Players = Players('Thibaut Courtois' , 'Éder Militão' , 'Jude Bellingham' , 'Kylian Mbappé' , 'Federico Valverde')
Como_Players = Players( 'Jean Butez' , 'Jacobo Ramón' , 'Nico Paz' , 'Tasos Douvikas' ,  'Lucas Da Cunha')
Barcelona_Players = Players( 'Joan García' , 'Pau Cubarsí' , 'Pedri' , 'Lamine Yamal' , 'Raphinha')
AstonVila_Players = Players('Zion Suzuki' , 'Victor Lindelöf' , 'Boubacar Kamara' , 'Nicolas Jackson' , 'John McGinn')
ManCity_Players = Players('Gianluigi Donnarumma' , 'Joško Gvardiol' , 'Phil Foden' , 'Erling Haaland' , 'Rúben Dias')
Liverpool_Players = Players( 'Alisson Becker' , 'Ibrahima Konaté' , 'Florian Wirtz' , 'Alexander Isak' , 'Virgil van Dijk')
ClubBrugge_Players = Players('Yann Sommer' , 'Joel Ordóñez' , 'Hugo Vetlesen' , 'Nicolò Tresoldi' , 'Hans Vanaken')
SportingCP_Players = Players('Rui Silva' , 'Eduardo Quaresma' , 'Issa Doumbia' , 'Luis Suárez' , 'Gonçalo Inácio')
RealBetis_Players = Players('Álvaro Vallés' , 'Natan' , 'Pablo Fornals' , 'Antony' , 'Isco')
BorussiaDortmund_Players = Players('Gregor Kobel' , 'Nico Schlotterbeck' , 'Felix Nmecha' , 'Serhou Guirassy' , 'Emre Can')
BayernMunich_Players = Players('Manuel Neuer' , 'Dayot Upamecano' , 'Jamal Musiala' , 'Harry Kane' , 'Joshua Kimmich')
VfBStuttgart_Players = Players('Dennis Seimen' , 'Finn Jeltsch' , 'Angelo Stiller' , 'Ermedin Demirovic' , 'Deniz Undav' )
InterMilan_Players = Players('Josep Martínez' , 'Alessandro Bastoni' , 'Nicolò Barella' , 'Marcus Thuram' ,'Lautaro Martínez')
LASK_Players = Players('Lukas Jungwirth' , 'Andrés Andrade' , 'Robert Ljubičić' , 'Samuel Adeniran' , 'Sascha Horvath')
ManUnited_Players = Players('Senne Lammens' , 'Lisandro Martínez' , 'Kobbie Mainoo' , 'Bryan Mbeumo' , 'Bruno Fernandes')
Galatasaray_Players = Players('Uğurcan Çakır' , 'Davinson Sánchez' , 'Gabriel Sara' , 'Victor Osimhen' , 'Abdülkerim Bardakcı')
Fenerbahce_Players = Players('Ederson' , 'Nathan Aké' , "N'Golo Kanté" , 'Mason Greenwood' , 'Mert Hakan Yandaş')
ASRoma_Players = Players('Mile Svilar' , 'Evan Ndicka' , 'Manu Koné' , 'Donyell Malen' , 'Bryan Cristante')
Shakhtar_Players = Players('Dmytro Riznyk' , 'Valeriy Bondar' , 'Marlon Gomes' , 'Kauã Elias' ,'Mykola Matviyenko')
VikingFK_Players = Players('Arild Østbø' , 'Henrik Falchener' , 'Joe Bell' , 'Erik Botheim' , 'Zlatko Tripić')
AtleticoMadrid_Players = Players('Jan Oblak' , 'Marc Pubil' , 'Pablo Barrios' , 'Julián Álvarez' , 'koke')
PSV_Players = Players('Matěj Kovář' , 'Lutsharel Geertruida' , 'Paul Wanner' , 'Ricardo Pepi' , 'Ivan Perišić')
Bodo_Players = Players('Nikita Haikin' , 'Fredrik Bjørkan' , 'Sondre Brunstad Fet' , 'Jens Petter Hauge' , 'Patrick Berg')
Porto_Players = Players('Diogo Costa' , 'Jakub Kiwior' , 'Alan Varela' , 'Samu Aghehowa' , 'Jan Bednarek') #Diogo Costa is porto's captain but because he's the goalkeeper Jan bedanrek replaced him as he's a sub captain.
Napoli_Players = Players('Vanja Milinković-Savić' , 'Alessandro Buongiorno' , 'Scott McTominay' , 'Rasmus Højlund' , 'Giovanni Di Lorenzo')
Villarreal_Players = Players('Luiz Júnior' , 'Renato Veiga' , 'Pape Gueye' , 'Georges Mikautadze' , 'Gerard Moreno')
AEKAthens_Players = Players('Thomas Strakosha' , 'Harold Moukoudi' , 'Lovro Majer' , 'Luka Jović' , 'Petros Mantalos')
RBLeipzig_Players = Players('Maarten Vandevoordt' , 'Castello Lukeba' , 'Christoph Baumgartner' , 'Antonio Nusa' , 'David Raum')
SabahFK_Players = Players('Stas Pokatilov' , 'Tymoteusz Puchacz' , 'Umarali Rakhmonaliev' ,'Veljko Simic' , 'Rahman Dashdamirov') #Same as Porto, goalkeeper is the main captain so the role moved to Rahman Dashdamirov, the sub captain.
Feyenoord_Players = Players('Tjark Ernst' , 'Givairo Read' , 'Oussama Targhalline' , 'Anis Hadj Moussa' , 'Luciano Valente')
RCLens_Players = Players('Robin Risser' , 'Samson Baidoo' , 'Yacine Titraoui' , 'Odsonne Édouard' , 'Florian Thauvin')
SlaviaPrague_Players = Players('Jakub Markovic' , 'Stepan Chaloupek' , 'David Moses' , 'Danijel Sturm' , 'Lukas Provod')
Lille_Players = Players('Berke Özer' , 'Alexsandro' , 'Nabil Bentaleb' , 'Olivier Giroud' , 'Benjamin André')
SlovanBratislava_Players = Players('Dominik Takáč' , 'Kenan Bajric' , 'Rahim Ibrahim' , 'Suleiman Camara' , 'Andraž Šporar')

# Pot 1
PSG = Team("PSG", 1, "France", PSG_Players, 95)
BayernMunich = Team("Bayern Munich", 1, "Germany", BayernMunich_Players, 94)
ManCity = Team("Manchester City", 1, "England", ManCity_Players, 93)
Arsenal = Team("Arsenal", 1, "England", Arsenal_Players, 92)
Liverpool = Team("Liverpool", 1, "England", Liverpool_Players, 92)
RealMadrid = Team("Real Madrid", 1, "Spain", RealMadrid_Players, 91)
Barcelona = Team("Barcelona", 1, "Spain", Barcelona_Players, 90)
InterMilan = Team("Inter Milan", 1, "Italy", InterMilan_Players, 90)
AtleticoMadrid = Team("Atlético de Madrid", 1, "Spain", AtleticoMadrid_Players, 88)

# Pot 2
BorussiaDortmund = Team("Borussia Dortmund", 2, "Germany", BorussiaDortmund_Players, 86)
ManUnited = Team("Manchester United", 2, "England", ManUnited_Players, 85)
AstonVila = Team("Aston Vila", 2, "England", AstonVila_Players, 84)
ASRoma = Team("AS Roma", 2, "Italy", ASRoma_Players, 84)
SportingCP = Team("Sporting CP", 2, "Portugal", SportingCP_Players, 84)
Porto = Team("Porto", 2, "Portugal", Porto_Players, 83)
PSV = Team("PSV Eindhoven", 2, "Netherlands", PSV_Players, 83)
RealBetis = Team("Real Betis", 2, "Spain", RealBetis_Players, 82)
ClubBrugge = Team("Club Brugge", 2, "Belgium", ClubBrugge_Players, 81)

# Pot 3
napoli = Team("SSC Napoli", 3, "Italy", Napoli_Players, 84)
RBLeipzig = Team("RB Leipzig", 3, "Germany", RBLeipzig_Players, 83)
Villarreal = Team("Villarreal", 3, "Spain", Villarreal_Players, 82)
Galatasaray = Team("Galatasaray", 3, "Turkey", Galatasaray_Players, 81)
Fenerbahce = Team("Fenerbahçe", 3, "Turkey", Fenerbahce_Players, 81)
Lille = Team("LOSC Lille", 3, "France", Lille_Players, 80)
Feyenoord = Team("Feyenoord Rotterdam", 3, "Netherlands", Feyenoord_Players, 80)
Shakhtar = Team("Shakhtar Donetsk", 3, "Ukraine", Shakhtar_Players, 78)
Bodo = Team("Bodø/Glimt", 3, "Norway", Bodo_Players, 77)

# Pot 4
VfBStuttgart = Team("VfB Stuttgart", 4, "Germany", VfBStuttgart_Players, 80)
RCLens = Team("RC Lens", 4, "France", RCLens_Players, 78)
Como = Team("Como", 4, "Italy", Como_Players, 76)
SlaviaPrague = Team("SK Slavia Prague", 4, "Czechia", SlaviaPrague_Players,76)
AEKAthens = Team("AEK Athens", 4, "Greece", AEKAthens_Players, 75)
LASK = Team("LASK", 4, "Austria", LASK_Players, 74)
SlovanBratislava = Team("Slovan Bratislava", 4, "Slovakia", SlovanBratislava_Players, 73)
VikingFK = Team("Viking FK", 4, "Norway", VikingFK_Players, 72)
SabahFK = Team("Sabah FK", 4, "Azerbaijan", SabahFK_Players, 70)

all_teams = [
    Arsenal, PSG, RealMadrid, Como, Barcelona, AstonVila, ManCity, Liverpool,
    ClubBrugge, SportingCP, RealBetis, BorussiaDortmund, BayernMunich, VfBStuttgart,
    InterMilan, LASK, ManUnited, Galatasaray, Fenerbahce, ASRoma, Shakhtar,
    VikingFK, AtleticoMadrid, PSV, Bodo, Porto, napoli, Villarreal, AEKAthens,
    RBLeipzig, SabahFK, Feyenoord, RCLens, SlaviaPrague, Lille, SlovanBratislava
]