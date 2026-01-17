board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def print_board(board):
    for row in board:
        print("|".join(row))
        print("-" * 5)

def check_winner(board):
    for row in board:
        if row[0] == row[1] == row[2] != " ":
            return row[0]
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != " ":
            return board[0][col]
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    return None

def player_move(board, player):
    while True:
        move = input(f"Enter your move (row and column 0-2) for {player}: ")
        try:
            row, col = map(int, move.strip().split())
            if row not in [0,1,2] or col not in [0,1,2]:
                print("Row and column must be 0, 1, or 2.")
                continue
            if board[row][col] == " ":
                board[row][col] = player
                break
            else:
                print("Cell already taken, try again.")
        except:
            print("Invalid input. Enter row and column numbers separated by a space.")

def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif all(cell != " " for row in board for cell in row):
        return 0
    if is_maximizing:
        best_score = -float("inf")
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i][j] = " "
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i][j] = " "
                    best_score = min(score, best_score)
        return best_score

def ai_move(board):
    best_score = -float("inf")
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, 0, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)
    if move:
        board[move[0]][move[1]] = "O"

def main():
    print("Tic-Tac-Toe Game: You (X) vs AI (O)")
    while True:
        print_board(board)
        player_move(board, "X")
        if check_winner(board):
            print_board(board)
            print(f"{check_winner(board)} wins!")
            break
        elif all(cell != " " for row in board for cell in row):
            print_board(board)
            print("It's a tie!")
            break
        ai_move(board)
        if check_winner(board):
            print_board(board)
            print(f"{check_winner(board)} wins!")
            break

if __name__ == "__main__":
    main()
