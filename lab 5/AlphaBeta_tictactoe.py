
board = [' ' for _ in range(9)]

def print_board():
    for i in range(0, 9, 3):
        print('|'.join(board[i:i+3]))
        if i < 6:
            print("-----")

def winner(p):
    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]
    return any(board[a] == board[b] == board[c] == p
               for a,b,c in wins)

def minimax(maxi, alpha, beta):
    if winner('O'):
        return 1
    if winner('X'):
        return -1
    if ' ' not in board:
        return 0

    if maxi:
        best = -float('inf')
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                best = max(best, minimax(False, alpha, beta))
                board[i] = ' '
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best

    else:
        best = float('inf')
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                best = min(best, minimax(True, alpha, beta))
                board[i] = ' '
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best

def best_move():
    best = -float('inf')
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False, -float('inf'), float('inf'))
            board[i] = ' '

            if score > best:
                best = score
                move = i

    return move

print("TIC TAC TOE")
print("You: X | Computer: O")
print("Positions:")
print("0 | 1 | 2")
print("3 | 4 | 5")
print("6 | 7 | 8")

while True:
    print_board()

    pos = int(input("Enter position (0-8): "))

    if pos < 0 or pos > 8 or board[pos] != ' ':
        print("Invalid position!")
        continue

    board[pos] = 'X'

    if winner('X'):
        print_board()
        print("You Win!")
        break

    if ' ' not in board:
        print_board()
        print("Draw!")
        break

    move = best_move()
    board[move] = 'O'
    print("Computer chooses:", move)

    if winner('O'):
        print_board()
        print("Computer Wins!")
        break

    if ' ' not in board:
        print_board()
        print("Draw!")
        break
