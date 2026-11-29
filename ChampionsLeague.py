import random
import numpy as np
import math

class Team:
    def __init__(self, name , pot , country,Players=0, rating=0, opponents=None , pots_count=None , points=0 , games=0 , wins=0 , losses=0 , draw=0,  goals=0 , goals_up=0 , goal_difference=0 , scorers=None , assisters=None ):
        self.name = name
        self.pot = pot
        self.country = country
        self.Players = Players
        self.rating = rating
        self.opponents = []
        self.pots_count = {1:0 , 2:0 , 3:0 , 4:0}
        self.points = points
        self.games = games
        self.wins = wins
        self.losses = losses
        self.draw = draw
        self.goals = goals
        self.goals_up = goals_up
        self.goal_difference = goal_difference
        self.scorers = {Players.gk : 0 , Players.defe : 0 , Players.mid : 0  , Players.att :0 , Players.cap : 0 , 'Own Goal(By Opponent)' : 0}
        self.assisters = {Players.gk : 0 , Players.defe : 0 , Players.mid : 0  , Players.att :0 , Players.cap : 0 , 'No Assister' : 0}


class Players:
    def __init__(self, gk , defe, mid , att , cap ):
        self.gk = gk
        self.defe = defe
        self.mid = mid
        self.att = att
        self.cap = cap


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

def draw_teams():

    while True:
        for team in all_teams:
            team.opponents = []
            team.pots_count = {1:{'home': 0 ,'away' : 0 , 'total' : 0} ,
                               2:{'home' : 0 , 'away' : 0 , 'total' : 0} ,
                               3:{'home' : 0 , 'away' : 0 , 'total' : 0} ,
                               4:{'home' : 0 , 'away' : 0 , 'total' : 0 }}
        stuck =False

        for chosen in all_teams:
            attempts=0
            while len(chosen.opponents) < 8:
                attempts += 1
                if attempts > 500:
                    stuck = True
                    break
                rival = random.choice(all_teams)
                HA = random.choice(['home' , 'away'])
                rival_HA = 'home' if HA == 'away' else 'away'
                if any(opp == rival for opp, _ in chosen.opponents):
                    continue
                elif rival == chosen:
                    continue
                elif chosen.country == rival.country:
                    continue
                elif chosen.pots_count[rival.pot]['total'] == 2 or rival.pots_count[chosen.pot]['total'] ==2:
                    continue
                elif chosen.pots_count[rival.pot][HA] == 1 or  rival.pots_count[chosen.pot][rival_HA] ==1:
                    continue
                else:
                    chosen.pots_count[rival.pot]['total'] += 1
                    rival.pots_count[chosen.pot]['total'] += 1
                    chosen.pots_count[rival.pot][HA] += 1
                    rival.pots_count[chosen.pot][rival_HA] += 1
                    chosen.opponents.append((rival , HA))
                    rival.opponents.append((chosen , rival_HA))
            if stuck:
                break
        if not stuck:
            break
draw_teams()
for team in all_teams:
    opponents_names = [f"{opp.name}({ha})" for opp,ha in team.opponents]
    print(f"{team.name} Playing: {', '.join(opponents_names)}")

def simulate_game(home_team, away_team):
    base_goals = 1.3
    peak = base_goals + (home_team.rating - away_team.rating )/10 + 0.5
    a_peak = base_goals + (away_team.rating - home_team.rating )/10
    home_team_goals = np.random.normal(loc=peak , scale=1)
    away_team_goals = np.random.normal(loc=a_peak, scale=1)
    home_floor = math.floor(home_team_goals)
    away_floor = math.floor(away_team_goals)
    if away_floor < 0:
        away_floor = 0
    if home_floor < 0:
        home_floor = 0
    print(f"The score is {home_floor} to {home_team.name}, {away_floor} to {away_team.name}")
    home_team.games += 1
    away_team.games += 1
    home_team.goals += home_floor
    away_team.goals += away_floor
    home_team.goals_up += away_floor
    away_team.goals_up += home_floor
    home_team.goal_difference += home_floor - away_floor
    away_team.goal_difference += away_floor - home_floor
    if home_floor > away_floor:
        home_team.wins += 1
        away_team.losses += 1
        home_team.points += 3
    if away_floor > home_floor:
        away_team.wins += 1
        home_team.losses += 1
        away_team.points += 3
    if home_floor == away_floor:
        home_team.draw += 1
        away_team.draw += 1
        home_team.points += 1
        away_team.points += 1

def simulate_league_phase():
    for team in all_teams:
        for opponent, ha in team.opponents:
            if ha == 'home':
                simulate_game(team, opponent)
simulate_league_phase()

def standings():
    sorted_teams = sorted(all_teams, key=lambda t: (t.points , t.goal_difference , t.goals) , reverse=True)
    print(f"{'POS':<4} {'TEAM':<20} {'P':<3} {'W':<3} {'D':<3} {'L':<3} {'GF':<3} {'GA':<3} {'GD':<3} {'PTS':<3}")
    print('-' * 57)
    for pos , t in enumerate(sorted_teams , start=1):
        print(f"{pos:<4} {t.name:<20} {t.games:<3} {t.wins:<3} {t.draw:<3} {t.losses:<3} {t.goals:<3} {t.goals_up:<3} {t.goal_difference:<3} {t.points:<3}")
        if pos == 8:
            print("-" * 18 + " Top 8: Round of 16 " + "-" * 18)
        elif pos == 24:
            print("-" * 15 + " 9-24: Knockout Play-Offs " + "-" * 15)
    return sorted_teams
standings()

def team_scorersassiters(team , goal_count):
    pot_scorer = [team.Players.gk, team.Players.defe, team.Players.mid, team.Players.att, team.Players.cap, 'Own Goal(By Opponent)']
    pot_assister = [team.Players.gk, team.Players.defe, team.Players.mid, team.Players.att, team.Players.cap, 'No Assister']

    for _ in range(goal_count):
        scorer = random.choices(pot_scorer , [0.001, 5, 20, 35 , 10 , 0.3] )[0]
        assister = random.choices(pot_assister , [0.1, 3, 25, 20 , 10 , 10] )[0]

        if scorer == 'Own Goal(By Opponent)':
            assister = 'No Assister'

        if assister == scorer:
            while True:
                assister = random.choices(pot_assister, [0.1, 3, 25, 20, 10, 10])[0]
                if assister != scorer:
                    break

        team.assisters[assister] = team.assisters.get(assister, 0) + 1
        team.scorers[scorer] = team.scorers.get(scorer, 0) + 1

def simulate_scorersassisters():
    for team in all_teams:
        team_scorersassiters(team, team.goals)

simulate_scorersassisters()
#To do: fix home/away floor to be a bit more realistic and fair e.g 0.9 != 0, 0.9 would be == 1