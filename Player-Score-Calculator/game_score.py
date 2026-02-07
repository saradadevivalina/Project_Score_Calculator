player_name = input("Player:")
games_played = int(input("Games Played:"))
total_score = int(input("Total Score:"))

if games_played == 0:
    print("Games played cannot be zero.")
else:
    average_score = total_score / games_played
    print(f"Average Score: {average_score}")
