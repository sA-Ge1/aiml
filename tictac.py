import random

board = [" " for _ in range(9)]

def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

def check_win(player):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    return any(board[a] == board[b] == board[c] == player for a,b,c in wins)

def is_draw():
    return " " not in board

def player_move():
    while True:
        move = input("Your move (1-9): ")
        if move.isdigit() and 1 <= int(move) <= 9:
            idx = int(move) - 1
            if board[idx] == " ":
                board[idx] = "X"
                break
        print("Invalid move. Try again.")

def computer_move():
    # 1. Try to win
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            if check_win("O"):
                return
            board[i] = " "

    # 2. Try to block player
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if check_win("X"):
                board[i] = "O"
                return
            board[i] = " "

    # 3. Random move
    empty = [i for i in range(9) if board[i] == " "]
    board[random.choice(empty)] = "O"

def play_game():
    print("Tic Tac Toe: You (X) vs Computer (O)")

    while True:
        print_board()
        player_move()

        if check_win("X"):
            print_board()
            print("🎉 You win!")
            break
        if is_draw():
            print_board()
            print("It's a draw!")
            break

        computer_move()

        if check_win("O"):
            print_board()
            print("💻 Computer wins!")
            break
        if is_draw():
            print_board()
            print("It's a draw!")
            break

play_game()
