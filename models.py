class Team:
    def __init__(self, name, pot, country, Players, rating=0):
        self.name = name
        self.pot = pot
        self.country = country
        self.Players = Players
        self.rating = rating
        self.opponents = []
        self.pots_count = {1: 0, 2: 0, 3: 0, 4: 0}
        self.scorers = {Players.gk: 0, Players.defe: 0, Players.mid: 0, Players.att: 0, Players.cap: 0, 'Own Goal(By Opponent)': 0}
        self.assisters = {Players.gk: 0, Players.defe: 0, Players.mid: 0, Players.att: 0, Players.cap: 0, 'No Assister': 0}
        self.points = 0
        self.games = 0
        self.wins = 0
        self.losses = 0
        self.draw = 0
        self.goals = 0
        self.goals_up = 0
        self.goal_difference = 0



class Players:
    def __init__(self, gk, defe, mid, att, cap):
        self.gk = gk
        self.defe = defe
        self.mid = mid
        self.att = att
        self.cap = cap
