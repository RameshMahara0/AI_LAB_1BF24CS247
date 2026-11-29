
def initial_board():
    b = [['.' for _ in range(8)] for _ in range(8)]
    for r in range(3):
        for c in range(8):
            if (r+c)%2:
                b[r][c] = 'Y'
    for r in range(5,8):
        for c in range(8):
            if (r+c)%2:
                b[r][c] = 'R'
    return b


def print_board(b):
    print("  0 1 2 3 4 5 6 7")
    for i in range(8):
        print(i, ' '.join(b[i]))


def moves(b, p):
    result = []
    for r in range(8):
        for c in range(8):
            piece = b[r][c]
            if piece == '.' or piece not in (
                ['R','A'] if p == 'R' else ['Y','B']):
                continue

            dirs = [-1,1] if piece in ['A','B'] else (
                [-1] if p == 'R' else [1])

            for dr in dirs:
                for dc in [-1,1]:
                    nr,nc = r+dr,c+dc
                    er,ec = r+2*dr,c+2*dc

                    if not (0 <= nr < 8 and 0 <= nc < 8):
                        continue

                    if (b[nr][nc] != '.' and
                        b[nr][nc] not in (
                            ['R','A'] if p == 'R' else ['Y','B']) and
                        0 <= er < 8 and 0 <= ec < 8 and
                        b[er][ec] == '.'):

                        nb = [row[:] for row in b]
                        nb[r][c] = '.'
                        nb[nr][nc] = '.'
                        nb[er][ec] = piece

                        if p == 'R' and er == 0:
                            nb[er][ec] = 'A'
                        if p == 'Y' and er == 7:
                            nb[er][ec] = 'B'

                        result.append((nb,[(r,c),(er,ec)]))

                    elif b[nr][nc] == '.':
                        nb = [row[:] for row in b]
                        nb[r][c] = '.'
                        nb[nr][nc] = piece

                        if p == 'R' and nr == 0:
                            nb[nr][nc] = 'A'
                        if p == 'Y' and nr == 7:
                            nb[nr][nc] = 'B'

                        result.append((nb,[(r,c),(nr,nc)]))

    captures = [m for m in result if abs(
        m[1][1][0]-m[1][0][0]) == 2]

    return captures if captures else result


def evaluate(b):
    score = 0
    for row in b:
        for p in row:
            if p == 'Y':
                score += 3
            elif p == 'B':
                score += 5
            elif p == 'R':
                score -= 3
            elif p == 'A':
                score -= 5
    return score


def minimax(b, depth, alpha, beta, player):
    possible = moves(b,player)

    if depth == 0 or not possible:
        if not possible:
            return -1000 if player == 'Y' else 1000
        return evaluate(b)

    if player == 'Y':
        best = -float('inf')
        for nb,path in possible:
            best = max(best,minimax(nb,depth-1,alpha,beta,'R'))
            alpha = max(alpha,best)
            if beta <= alpha:
                break
        return best

    else:
        best = float('inf')
        for nb,path in possible:
            best = min(best,minimax(nb,depth-1,alpha,beta,'Y'))
            beta = min(beta,best)
            if beta <= alpha:
                break
        return best


def best_move(b):
    best = -float('inf')
    choice = None

    for nb,path in moves(b,'Y'):
        score = minimax(nb,3,-float('inf'),float('inf'),'R')
        if score > best:
            best = score
            choice = (nb,path)

    return choice


b = initial_board()

print("CHECKERS GAME")
print("Red (R) = Human | Yellow (Y) = Computer")
print("A = Red King | B = Yellow King")

while True:
    print_board(b)

    possible = moves(b,'R')
    if not possible:
        print("Computer Wins!")
        break

    print("\nAvailable Moves:")
    for i, (nb,path) in enumerate(possible):
        print(i, path)

    try:
        choice = int(input("Enter move number: "))
        if choice < 0 or choice >= len(possible):
            print("Invalid move!")
            continue
    except ValueError:
        print("Enter a valid number!")
        continue

    b = possible[choice][0]

    if not moves(b,'Y'):
        print_board(b)
        print("You Win!")
        break

    result = best_move(b)

    if result is None:
        print("You Win!")
        break

    b,path = result
    print("\nComputer Move:",path)

    if not moves(b,'R'):
        print_board(b)
        print("Computer Wins!")
        break
