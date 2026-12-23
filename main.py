from scoreboard import Scoreboard

board = Scoreboard()
board.add_points("Ali", 120)
board.add_points("Dana", 250)
board.add_points("Arman", -30)
board.add_points("Aruzhan", 180)
board.add_points("Timur", 250)

for place, (name, score) in enumerate(board.top_players(5), start=1):
    print(f"{place}. {name}: {score}")
