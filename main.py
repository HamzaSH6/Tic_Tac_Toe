print("XOX Tic Tac Toe Game XOX\n")

# Constants
player_one = ""
player_two = ""

# Main Loop Default
game_on = True

# XO Table Positions and Values
positions_dict = {
    1: " ", 2: " ", 3: " ",
    4: " ", 5: " ", 6: " ",
    7: " ", 8: " ", 9: " "
}

# All Wins Opportunities
wins = [
    (1, 2, 3), (4, 5, 6), (7, 8, 9),
    (1, 4, 7), (2, 5, 8), (3, 6, 9),
    (1, 5, 9), (3, 5, 7)
]


# Positioning Function
def positions(place):
    if position == place:
        if current_player == "Player One":
            positions_dict[place] = player_one
            return player_one
        elif current_player == "Player Two":
            positions_dict[place] = player_two
            return player_two
    else:
        return positions_dict[place]


# Play Again Function
def play_again():
    global game_on, positions_dict
    choice = str(input("\nPlay Again or Exit (y/n): ")).lower()
    if choice in ["y", "yes"]:
        game_on = True
        positions_dict = {i: " " for i in positions_dict}
    elif choice in ["n", "no"]:
        game_on = False
    else:
        print("Invalid Enter 'y'/'yes' to play again or 'n'/'no' to exit")
        return play_again()
    return game_on


# Winner Function
def winner():
    global game_on, positions_dict
    for p_a, p_b, p_c in wins:
        if positions_dict[p_a] == "x" and positions_dict[p_b] == "x" and positions_dict[p_c] == "x":
            if player_one == "x":
                current_player = "Player One"
            elif player_two == "x":
                current_player = "Player Two"
            print(f"{current_player} 'X' won the Game!")
            restart = play_again()
            return restart
        elif positions_dict[p_a] == "o" and positions_dict[p_b] == "o" and positions_dict[p_c] == "o":
            if player_one == "o":
                current_player = "Player One"
            elif player_two == "o":
                current_player = "Player Two"
            print(f"{current_player} 'O' won the Game!")
            restart = play_again()
            return restart
    if " " not in positions_dict.values():
        print("Game Ended in a Draw!")
        restart = play_again()
        return restart


# Setting PLayer Choice (X or O)
while True:
    first_player = input("Choose to Play with X or O: ").lower()
    if first_player not in ["x", "o"]:
        print("Invalid choice. Choose only X or O\n")
        game_on = False
    else:
        game_on = True
        break

if first_player == "x":
    player_one = "x"
    player_two = "o"
elif first_player == "o":
    player_one = "o"
    player_two = "x"

# Main Game while loop
while game_on:
    # Player 1 Positioning Part
    try:
        current_player = f"Player One"
        position = int(input(f"{current_player} {player_one.capitalize()}\nChoose a Position from 1-9: "))
        if position > 9 or position < 1:
            print("Invalid Position Number. Choose between Position 1-9\n")
            continue

        if positions_dict[position] != " ":
            print(f"Position Already taken has '{positions_dict[position].capitalize()}'\n")
            continue

        print(f" {positions(1)} | {positions(2)} | {positions(3)} \n"
              "-----------\n"
              f" {positions(4)} | {positions(5)} | {positions(6)} \n"
              "-----------\n"
              f" {positions(7)} | {positions(8)} | {positions(9)} \n")
        restart = winner()
        if restart:
            continue
        if not game_on:
            break
    except ValueError:
        print("Invalid Choose Numbers only from 1-9\n")
        continue

    # Player 2 Positioning Part
    while True:
        try:
            current_player = f"Player Two"
            position = int(input(f"{current_player} {player_two.capitalize()}\nChoose a Position from 1-9: "))
            if position > 9 or position < 1:
                print("Invalid Position Number. Choose between Position 1-9\n")

            if positions_dict[position] != " ":
                print(f"Position Already taken has '{positions_dict[position].capitalize()}'\n")
                continue

            print(f" {positions(1)} | {positions(2)} | {positions(3)} \n"
                  "-----------\n"
                  f" {positions(4)} | {positions(5)} | {positions(6)} \n"
                  "-----------\n"
                  f" {positions(7)} | {positions(8)} | {positions(9)} \n")
            restart = winner()
            if restart:
                continue
            if not game_on:
                break
            break
        except ValueError:
            print("Invalid Choose Numbers only from 1-9\n")
