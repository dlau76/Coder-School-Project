import random

ROWS = 6
COLS = 7
EMPTY = "."

def make_board():
    return [[EMPTY for _ in range(COLS)] for _ in range (ROWS)]

def print_board(board):
    print("\n "+" ".join(str(i + 1) for i in range (COLS)))

    for row in board:
        print(" " + " ".join(row))

    print()

def drop_piece(board, col, piece):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == EMPTY:
            board[r][col] = piece
            return True

    return False

def check_winner(board, piece):
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][ c+ i] == piece for i in range(4)):
                return True

    for r in range(ROWS - 3):
        for c in range(COLS):
            if all(board[r + i][c] == piece for i in range(4)):
                return True
        
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r + i][c + i] == piece for i in range(4)):
                return True

    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r - i][c + i] == piece for i in range(4)):
                return True

    return False

def board_full(board):
    return all(board[0][c] != EMPTY for c in range(COLS))

def get_column_input(player_name):
    while True:
        choice = input(f"{player_name}, pick a column (1-{COLS}): ").strip()

        if not choice.isdigit():
            print("Please type a number.")
            continue

        col = int(choice) - 1

        if col < 0 or col >= COLS:
            print(f"Pick a number from 1 to {COLS}.")
            continue

        return col 

def main():
    board = make_board()

    players = [("Players 1 (X)", "X"), ("Player 2 (O)", "O")]
    turn = 0

    while True:
        print_board(board)

        name, piece = players[turn % 2]

        col = get_column_input(name)

        if not drop_piece(board, col, piece):
            print("That column is full. Try a different one.")
            continue

        if check_winner(board, piece):
            print_board(board)
            print(f"{name} wins!")
            break

        if board_full(board):
            print_board(board)
            print("It's a tie!")
            break

        turn += 1

main()
