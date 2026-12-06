club = "Manchester United"
coach = "Michael Carrick"
competition = ["MPL", "UEFA", "Carabao"]
games_played = [7,3, 1]

total_games = 11
games_won = 2
goal_conceded = 19

def analyze_performance():
    print("MANCHESTER UNITED SEASON")
    print(f"Club: {club}")
    print(f"Coach: {coach}")

    for i in range(len(competition)):
        print(f"{competition[i]}: {games_played[i]} games")

    listed_games = 0
    for games in games_played:
        listed_games += games
    print(f"\nTotal games recorded: {total_games}")
    print(f"Games accounted for in list: {listed_games}")

    win_percentage = (games_won/ total_games) * 100
    print(f"Win percentage: {win_percentage:.2f}%")
    print(f"Goals conceded: {goal_conceded}")

    if goal_conceded <= 5:
        print("Team status: ABOVE AVERAGE TEAM")
    elif goal_conceded<=11:
        print("Team status: AVERAGE TEAM")
    else:
        print("Team Status: HAPA MWENDO TUMEUMALIZA")

    if games_won <= 3:
        print("Results: Poor winning record")
    else:
        print("Results: More than 3 wins")

    average_conceded = goal_conceded / total_games
    print(f"Average goals conceded per game: {average_conceded:.2f}")


analyze_performance()