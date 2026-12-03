# Tic Tac Toe - Two Player Python Game

board = [" "] * 9

def display_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_winner():
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] != " ":
            return True
    return False

current_player = "X"

while True:
    display_board()
    print("Player", current_player, "'s turn")

    try:
        position = int(input("Choose a position (1-9): "))
    except ValueError:
        print("Please enter a number from 1 to 9.")
        continue

    if position < 1 or position > 9:
        print("Invalid position. Choose a number from 1 to 9.")
        continue

    if board[position - 1] != " ":
        print("That position is already occupied. Try again.")
        continue

    board[position - 1] = current_player

    if check_winner():
        display_board()
        print("Player", current_player, "wins!")
        break

    if " " not in board:
        display_board()
        print("It's a draw!")
        break

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

print("Game over!")
