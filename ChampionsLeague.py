import random
import numpy as np
import math
import time
from teams_data import all_teams
from utils import header_printer, pause


def draw_teams():
    while True:
        for team in all_teams:
            team.opponents = []
            team.pots_count = {1: {'home': 0, 'away': 0, 'total': 0},
                               2: {'home': 0, 'away': 0, 'total': 0},
                               3: {'home': 0, 'away': 0, 'total': 0},
                               4: {'home': 0, 'away': 0, 'total': 0}}
        stuck = False

        for chosen in all_teams:
            attempts = 0
            while len(chosen.opponents) < 8:
                attempts += 1
                if attempts > 500:
                    stuck = True
                    break
                rival = random.choice(all_teams)
                HA = random.choice(['home', 'away'])
                rival_HA = 'home' if HA == 'away' else 'away'
                if any(opp == rival for opp, _ in chosen.opponents):
                    continue
                elif rival == chosen:
                    continue
                elif chosen.country == rival.country:
                    continue
                elif chosen.pots_count[rival.pot]['total'] == 2 or rival.pots_count[chosen.pot]['total'] == 2:
                    continue
                elif chosen.pots_count[rival.pot][HA] == 1 or rival.pots_count[chosen.pot][rival_HA] == 1:
                    continue
                else:
                    chosen.pots_count[rival.pot]['total'] += 1
                    rival.pots_count[chosen.pot]['total'] += 1
                    chosen.pots_count[rival.pot][HA] += 1
                    rival.pots_count[chosen.pot][rival_HA] += 1
                    chosen.opponents.append((rival, HA))
                    rival.opponents.append((chosen, rival_HA))
            if stuck:
                break
        if not stuck:
            break


def simulate_game(home_team, away_team):
    base_goals = 1.3
    peak = base_goals + (home_team.rating - away_team.rating) / 10 + 0.5
    a_peak = base_goals + (away_team.rating - home_team.rating) / 10
    home_team_goals = np.random.normal(loc=peak, scale=1)
    away_team_goals = np.random.normal(loc=a_peak, scale=1)
    home_floor = math.floor(home_team_goals)
    away_floor = math.floor(away_team_goals)
    if away_floor < 0:
        away_floor = 0
    if home_floor < 0:
        home_floor = 0
    print(f"The score is {home_floor} to {home_team.name}, {away_floor} to {away_team.name}")
    time.sleep(0.25)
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
    elif away_floor > home_floor:
        away_team.wins += 1
        home_team.losses += 1
        away_team.points += 3
    else:
        home_team.draw += 1
        away_team.draw += 1
        home_team.points += 1
        away_team.points += 1


def simulate_league_phase():
    for team in all_teams:
        for opponent, ha in team.opponents:
            if ha == 'home':
                simulate_game(team, opponent)


def standings():
    sorted_teams = sorted(all_teams, key=lambda t: (t.points, t.goal_difference, t.goals), reverse=True)
    print(f"{'POS':<4} {'TEAM':<20} {'P':<3} {'W':<3} {'D':<3} {'L':<3} {'GF':<3} {'GA':<3} {'GD':<3} {'PTS':<3}")
    print('-' * 57)
    for pos, t in enumerate(sorted_teams, start=1):
        print(
            f"{pos:<4} {t.name:<20} {t.games:<3} {t.wins:<3} {t.draw:<3} {t.losses:<3} {t.goals:<3} {t.goals_up:<3} {t.goal_difference:<3} {t.points:<3}")
        if pos == 8:
            print("-" * 18 + " Top 8: Round of 16 " + "-" * 18)
        elif pos == 24:
            print("-" * 15 + " 9-24: Knockout Play-Offs " + "-" * 15)
    return sorted_teams


def team_scorers_assisters(team, goal_count):
    pot_scorer = [team.Players.gk, team.Players.defe, team.Players.mid, team.Players.att, team.Players.cap, 'Own Goal(By Opponent)']
    pot_assister = [team.Players.gk, team.Players.defe, team.Players.mid, team.Players.att, team.Players.cap, 'No Assister']

    for _ in range(goal_count):
        scorer = random.choices(pot_scorer, [0.001, 5, 20, 35, 10, 0.3])[0]
        assister = random.choices(pot_assister, [0.1, 3, 25, 20, 10, 10])[0]

        if scorer == 'Own Goal(By Opponent)':
            assister = 'No Assister'


        while assister == scorer:
            assister = random.choices(pot_assister, [0.1, 3, 25, 20, 10, 10])[0]

        team.assisters[assister] = team.assisters.get(assister, 0) + 1
        team.scorers[scorer] = team.scorers.get(scorer, 0) + 1


def simulate_scorers_assisters():
    for team in all_teams:
        team_scorers_assisters(team, team.goals)


def playoff_draw(table):
    drawn = []
    for pair in range(8 , 16 ,2):
        s_pair = [table[pair],table[pair+1]]
        us_pair = [table[30-pair] , table[30-pair+1]]
        random.shuffle(s_pair)
        tie_1 = (s_pair[0], us_pair[0])
        tie_2 = (s_pair[1], us_pair[1])
        print(f'{tie_1[0].name} is playing  {tie_1[1].name} in the Play-Off round')
        time.sleep(1)
        print(f'{tie_2[0].name} is playing  {tie_2[1].name} in the Play-Off round')
        time.sleep(1)
        drawn.append(tie_1)
        drawn.append(tie_2)

    return drawn


def simulate_knockout(home_team, away_team):
    base_goals = 1.3
    home_advantage = 0.5
    peak = base_goals + (home_team.rating - away_team.rating) / 10 + home_advantage
    a_peak = base_goals + (away_team.rating - home_team.rating) / 10

    home_team_goals = max(0, math.floor(np.random.normal(loc=peak, scale=1)))
    away_team_goals = max(0, math.floor(np.random.normal(loc=a_peak, scale=1)))

    team_scorers_assisters(home_team, home_team_goals)
    team_scorers_assisters(away_team, away_team_goals)

    return home_team_goals, away_team_goals


def simulate_two_legs(seeded, unseeded):
    leg1_us, leg1_s = simulate_knockout(unseeded, seeded)
    print(f'Leg 1 score is {leg1_us} to {unseeded.name}, {leg1_s} to {seeded.name}')
    time.sleep(1)

    leg2_s, leg2_us = simulate_knockout(seeded, unseeded)
    print(f'Leg 2 score is {leg2_s} to {seeded.name}, {leg2_us} to {unseeded.name}')
    time.sleep(1)

    agg_s = leg1_s + leg2_s
    agg_us = leg1_us + leg2_us

    if agg_s > agg_us:
        print(f'The final score is {agg_s} to {seeded.name}, {agg_us} to {unseeded.name}')
        print(f'{seeded.name} Advanced to the next round !')
        time.sleep(1)
        return seeded
    elif agg_us > agg_s:
        print(f'The final score is {agg_s} to {seeded.name}, {agg_us} to {unseeded.name}')
        print(f'{unseeded.name} Advanced to the next round !')
        time.sleep(1)
        return unseeded
    else:
        et_s = max(0, math.floor(np.random.normal(loc=(seeded.rating - unseeded.rating) / 10, scale=1)))
        et_us = max(0, math.floor(np.random.normal(loc=(unseeded.rating - seeded.rating) / 10, scale=1)))
        team_scorers_assisters(seeded, et_s)
        team_scorers_assisters(unseeded, et_us)
        agg_s += et_s
        agg_us += et_us

        if agg_s > agg_us:
            print(f'After Extra time the final result is {agg_s} to {seeded.name}, {agg_us} to {unseeded.name}')
            print(f'{seeded.name} Advanced to the next round !')
            time.sleep(1)
            return seeded
        elif agg_us > agg_s:
            print(f'After Extra time the final result is {agg_s} to {seeded.name}, {agg_us} to {unseeded.name}')
            print(f'{unseeded.name} Advanced to the next round !')
            time.sleep(1)
            return unseeded
        else:
            winner = random.choice([seeded, unseeded])
            print(f'After penalties {winner.name} Advanced to the next round !')
            time.sleep(1)
            return winner


def ro16_draw(playoff_advancers):
    drawn = []
    for pair in range(0, 8, 2):
        s_pair = [playoff_advancers[pair], playoff_advancers[pair + 1]]
        us_pair = [playoff_advancers[14 - pair], playoff_advancers[14 - pair + 1]]
        random.shuffle(s_pair)
        tie_1 = (s_pair[0], us_pair[0])
        tie_2 = (s_pair[1], us_pair[1])
        print(f'{tie_1[0].name} is playing  {tie_1[1].name} in the Round Of 16')
        time.sleep(1)
        print(f'{tie_2[0].name} is playing  {tie_2[1].name} in the Round Of 16')
        time.sleep(1)
        drawn.append(tie_1)
        drawn.append(tie_2)
    return drawn


def final(finalist_1, finalist_2):
    base_goals = 1.3
    peak1 = base_goals + (finalist_1.rating - finalist_2.rating) / 10
    peak2 = base_goals + (finalist_2.rating - finalist_1.rating) / 10

    f1_team_goals = max(0, math.floor(np.random.normal(loc=peak1, scale=1)))
    f2_team_goals = max(0, math.floor(np.random.normal(loc=peak2, scale=1)))

    team_scorers_assisters(finalist_1, f1_team_goals)
    team_scorers_assisters(finalist_2, f2_team_goals)

    if f1_team_goals > f2_team_goals:
        print(f"The Final score is {f1_team_goals} to {finalist_1.name}, {f2_team_goals} to {finalist_2.name}")
        time.sleep(3)
        print(f"Congratulations ! {finalist_1.name} is the UEFA Champions League Winner ! 🏆")
        time.sleep(1)
    elif f2_team_goals > f1_team_goals:
        print(f"The Final score is {f1_team_goals} to {finalist_1.name}, {f2_team_goals} to {finalist_2.name}")
        time.sleep(3)
        print(f"Congratulations ! {finalist_2.name} is the UEFA Champions League Winner ! 🏆")
        time.sleep(1)
    else:
        print(f"After 90 minutes the score is {f1_team_goals} to {finalist_1.name}, {f2_team_goals} to {finalist_2.name}")
        time.sleep(3)

        et1 = max(0, math.floor(np.random.normal(loc=(finalist_1.rating - finalist_2.rating) / 10, scale=1)))
        et2 = max(0, math.floor(np.random.normal(loc=(finalist_2.rating - finalist_1.rating) / 10, scale=1)))
        team_scorers_assisters(finalist_1, et1)
        team_scorers_assisters(finalist_2, et2)
        f1_team_goals += et1
        f2_team_goals += et2

        if et1 > et2:
            print(f"After extra time the Final score is {f1_team_goals} to {finalist_1.name}, {f2_team_goals} to {finalist_2.name}")
            time.sleep(3)
            print(f"Congratulations ! {finalist_1.name} is the UEFA Champions League Winner ! 🏆")
            time.sleep(1)
        elif et2 > et1:
            print(f"After extra time the Final score is {f1_team_goals} to {finalist_1.name}, {f2_team_goals} to {finalist_2.name}")
            time.sleep(3)
            print(f"Congratulations ! {finalist_2.name} is the UEFA Champions League Winner ! 🏆")
            time.sleep(1)
        else:
            print(f"After extra time the score is {f1_team_goals} to {finalist_1.name}, {f2_team_goals} to {finalist_2.name}")
            time.sleep(3)

            winner = random.choice([finalist_1, finalist_2])
            print(f"After penalties {winner.name} is the UEFA Champions League Winner ! 🏆")
            time.sleep(1)


# League Phase
header_printer('League Phase Draw  🎰')
draw_teams()
for team in all_teams:
    home_opp = [opp.name for opp, ha in team.opponents if ha == 'home']
    away_opp = [opp.name for opp, ha in team.opponents if ha == 'away']
    print(f"{team.name}:")
    print(f"     Home: {', '.join(home_opp)}")
    print(f"     Away: {', '.join(away_opp)}")
    time.sleep(1)

pause()
header_printer('League Phase Games Results !  🗓️')
simulate_league_phase()

pause()
header_printer('League Phase Table  📊')
table = standings()

simulate_scorers_assisters()  # Simulating League Phase scorers and assisters so far

# PlayOffs
pause()
header_printer('Play-Off Draw  🎰')
playoff_games = playoff_draw(table)
playoff_advancers = []
playoff_advancers.extend(table[0:8])

pause()
header_printer('Play-Off Games Results !  🗓️')
for seeded, unseeded in playoff_games:
    winner = simulate_two_legs(seeded, unseeded)
    playoff_advancers.append(winner)

# Round Of 16
pause()
header_printer('Round Of 16 Draw  🎰')
ro16_games = ro16_draw(playoff_advancers)
ro16_advancers = []

pause()
header_printer('Round Of 16 Games Results !  🗓️')
for seeded, unseeded in ro16_games:
    winner = simulate_two_legs(seeded, unseeded)
    ro16_advancers.append(winner)

# Quarters
quarter_advancers = []
pause()
header_printer('Quarter Finals Draw & Results  📃')
for quarter_team in range(0, len(ro16_advancers), 2):
    team_a = ro16_advancers[quarter_team]
    team_b = ro16_advancers[quarter_team + 1]

    if table.index(team_a) > table.index(team_b):
        unseeded, seeded = team_a, team_b
    else:
        seeded, unseeded = team_a, team_b

    print(f"{unseeded.name} Is playing {seeded.name} in the Quarter Finals")
    time.sleep(1)
    winner = simulate_two_legs(seeded, unseeded)
    quarter_advancers.append(winner)
    time.sleep(1)

# Semis
semi_advancers = []
pause()
header_printer('Semi Finals Draw & Results  📃')
for semi_team in range(0, len(quarter_advancers), 2):
    team_a = quarter_advancers[semi_team]
    team_b = quarter_advancers[semi_team + 1]

    if table.index(team_a) > table.index(team_b):
        unseeded, seeded = team_a, team_b
    else:
        seeded, unseeded = team_a, team_b

    print(f"{unseeded.name} Is playing {seeded.name} in the Semi Finals")
    time.sleep(1)
    winner = simulate_two_legs(seeded, unseeded)
    semi_advancers.append(winner)
    time.sleep(1)

# La Finale
pause()
header_printer('UEFA Champions League Final  🏆')
finalist_1 = semi_advancers[0]
finalist_2 = semi_advancers[1]
print(f"The Final: {finalist_1.name} is playing against {finalist_2.name}")
time.sleep(5)
final(finalist_1, finalist_2)

# Awards
pause()
header_printer('End of the season awards: Golden Boot  ⚽️')

all_scorers = []
for team in all_teams:
    for player, goals in team.scorers.items():
        if player != 'Own Goal(By Opponent)':
            all_scorers.append((player, goals, team.name))
top_scorers = sorted(all_scorers, key=lambda t: t[1], reverse=True)[:10]

print(f"{'POS':<4} {'PLAYER':<20} {'GOALS':<10} {'TEAM':<4}")
print('-' * 50)
for pos, (player, goals, team_name) in enumerate(top_scorers, start=1):
    print(f"{pos:<4} {player:<20} {goals:<10} {team_name:<4}")

pause()
header_printer('End of the season awards: Assister Award  🏅')

all_assisters = []
for team in all_teams:
    for player, assists in team.assisters.items():
        if player != 'No Assister':
            all_assisters.append((player, assists, team.name))
top_assisters = sorted(all_assisters, key=lambda t: t[1], reverse=True)[:10]

print(f"{'POS':<4} {'PLAYER':<20} {'ASSISTS':<10} {'TEAM':<4}")
print('-' * 50)
for pos, (player, assists, team_name) in enumerate(top_assisters, start=1):
    print(f"{pos:<4} {player:<20} {assists:<10} {team_name:<4}")
