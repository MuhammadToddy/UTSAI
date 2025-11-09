# tic_tac_toe_minimax_ab.py
# Tic-Tac-Toe: Human (X) vs Computer (O)
# Computer uses Minimax with Alpha-Beta pruning.

from math import inf

# Board is a list of 9 cells: 'X', 'O', or ' ' (space) for empty.
# Indexing layout (user input 1..9):
# 1 | 2 | 3
# 4 | 5 | 6
# 7 | 8 | 9

def print_board(board):
    def cell(i):
        return board[i] if board[i] != ' ' else str(i+1)
    print()
    print(f" {cell(0)} | {cell(1)} | {cell(2)} ")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)} ")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)} ")
    print()

def is_winner(board, player):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),  # rows
        (0,3,6),(1,4,7),(2,5,8),  # cols
        (0,4,8),(2,4,6)           # diags
    ]
    return any(all(board[i] == player for i in triplet) for triplet in wins)

def is_draw(board):
    return all(cell != ' ' for cell in board)

def available_moves(board):
    return [i for i, cell in enumerate(board) if cell == ' ']

# Minimax with Alpha-Beta pruning.
# We treat computer (O) as maximizing player and human (X) as minimizing player.
# Scores:
#   +10 - depth  => computer win (prefer faster wins)
#   -10 + depth  => human win (prefer to delay losing)
#    0           => draw
def minimax(board, depth, is_maximizing, alpha, beta):
    # Terminal checks
    if is_winner(board, 'O'):
        return 10 - depth
    if is_winner(board, 'X'):
        return depth - 10
    if is_draw(board):
        return 0

    if is_maximizing:
        max_eval = -inf
        for move in available_moves(board):
            board[move] = 'O'
            eval_score = minimax(board, depth + 1, False, alpha, beta)
            board[move] = ' '
            max_eval = max(max_eval, eval_score)
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                # prune remaining moves
                break
        return max_eval
    else:
        min_eval = inf
        for move in available_moves(board):
            board[move] = 'X'
            eval_score = minimax(board, depth + 1, True, alpha, beta)
            board[move] = ' '
            min_eval = min(min_eval, eval_score)
            beta = min(beta, eval_score)
            if beta <= alpha:
                # prune remaining moves
                break
        return min_eval

def compute_best_move(board):
    best_score = -inf
    best_move = None
    for move in available_moves(board):
        board[move] = 'O'
        score = minimax(board, 0, False, -inf, inf)
        board[move] = ' '
        # prefer the move with higher score; tie-breaker: first encountered
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

def human_move(board):
    moves = available_moves(board)
    while True:
        try:
            choice = input("Pilih kotak (1-9) untuk X: ").strip()
            if choice.lower() in ('q','quit','exit'):
                print("Permainan dihentikan. Terima kasih sudah bermain.")
                exit()
            pos = int(choice) - 1
            if pos not in moves:
                print("Pilihan tidak valid atau sudah terisi. Coba lagi.")
                continue
            board[pos] = 'X'
            break
        except ValueError:
            print("Masukkan angka 1 sampai 9 (atau ketik 'q' untuk keluar).")

def play_game():
    print("Tic-Tac-Toe: Kamu = X, Komputer = O")
    print("Ketik angka 1-9 untuk memilih kotak sesuai petunjuk.")
    board = [' '] * 9
    current_player = 'X'  # manusia selalu mulai (sesuai permintaan)
    print_board(board)

    while True:
        if current_player == 'X':
            human_move(board)
        else:
            print("Komputer sedang berpikir...")
            move = compute_best_move(board)
            # If compute_best_move returns None (shouldn't happen unless board full), pick first available
            if move is None:
                moves = available_moves(board)
                if not moves:
                    move = None
                else:
                    move = moves[0]
            if move is not None:
                board[move] = 'O'
                print(f"Komputer memilih kotak {move+1}.")

        print_board(board)

        # Check end conditions
        if is_winner(board, 'X'):
            print("Selamat! Kamu (X) menang 🎉")
            break
        if is_winner(board, 'O'):
            print("Komputer (O) menang. Coba lagi ya!")
            break
        if is_draw(board):
            print("Permainan seri (draw).")
            break

        # Switch turn
        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    play_game()
