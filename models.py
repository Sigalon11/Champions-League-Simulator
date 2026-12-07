class Team:
    def __init__(self, name , pot , country,Players=0, rating=0, opponents=None , pots_count=None , points=0 , games=0 , wins=0 , losses=0 , draw=0,  goals=0 , goals_up=0 , goal_difference=0 , scorers=None , assisters=None):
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
        self.assisters ={Players.gk : 0 , Players.defe : 0 , Players.mid : 0  , Players.att :0 , Players.cap : 0 , 'No Assister' : 0}

class Players:
    def __init__(self, gk , defe, mid , att , cap ):
        self.gk = gk
        self.defe = defe
        self.mid = mid
        self.att = att
        self.cap = cap
