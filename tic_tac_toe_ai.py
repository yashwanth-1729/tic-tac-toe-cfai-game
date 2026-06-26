"""
=====================================================================
        TIC-TAC-TOE (XO-XO)  with an AI opponent
=====================================================================
A console-based Tic-Tac-Toe game where you (X) play against a computer
(O) that uses the MINIMAX algorithm (with Alpha-Beta pruning).

The AI always plays PERFECTLY, so it is mathematically UNBEATABLE --
the best you can ever do is force a draw.

Move scoring:
  After every move you make, the move is graded by comparing it (with
  minimax) against every other move you could have played:

      Excellent ->  +3   (best move, and it mattered -- a worse choice
                          would have let the AI win)
      Good      ->  +1   (best move in a calm position)
      Bad       ->  -1   (you worsened your outcome, but not the worst)
      Worst     ->  -2   (the single worst move -- hands the AI the win)

Key Data Structures & Algorithm concepts demonstrated:
  * Board represented as a 1-D list of 9 cells (indices 0..8).
  * Recursion + Backtracking  -> the minimax search tree.
  * Game-tree search          -> minimax decision rule.
  * Alpha-Beta pruning        -> skips branches that cannot change the
                                 result.
=====================================================================
"""

import math

# Symbols used on the board.
HUMAN = "X"
AI = "O"
EMPTY = " "

# The 8 winning lines (rows, columns, diagonals) expressed as
# triples of board indices.  Pre-computing them keeps win-checking
# simple and fast.
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]


# ---------------------------------------------------------------------
#  Board helpers
# ---------------------------------------------------------------------
def new_board():
    """Return a fresh empty board (a list of 9 spaces)."""
    return [EMPTY] * 9


def print_board(board):
    """
    Pretty-print the board.  Empty cells show their 1-9 position
    number so the player always knows which key to press.
    """
    def cell(i):
        return board[i] if board[i] != EMPTY else str(i + 1)

    print()
    print(f"   {cell(0)} | {cell(1)} | {cell(2)} ")
    print("  ---+---+---")
    print(f"   {cell(3)} | {cell(4)} | {cell(5)} ")
    print("  ---+---+---")
    print(f"   {cell(6)} | {cell(7)} | {cell(8)} ")
    print()


def available_moves(board):
    """Return the list of indices that are still empty."""
    return [i for i, c in enumerate(board) if c == EMPTY]


def winner(board):
    """
    Return the symbol ('X' or 'O') of the winner, or None if there
    is no winner yet.
    """
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_full(board):
    """True when no empty cells remain (board is completely filled)."""
    return EMPTY not in board


def game_over(board):
    """The game ends when somebody wins or the board fills up (draw)."""
    return winner(board) is not None or is_full(board)


# ---------------------------------------------------------------------
#  The AI brain : MINIMAX with Alpha-Beta pruning
# ---------------------------------------------------------------------
def minimax(board, depth, is_maximizing, alpha, beta):
    """
    Minimax recursively explores every possible continuation of the
    game and returns a score for the current board position.

        * The AI ('O') is the MAXIMIZING player  -> wants a high score.
        * The human ('X') is the MINIMIZING player -> wants a low score.

    Scoring (depth is included so the AI prefers FASTER wins and
    SLOWER losses):

        AI wins      -> +10 - depth
        Human wins   -> -10 + depth
        Draw         ->  0

    Alpha-Beta pruning:
        alpha = best score the maximizer can already guarantee.
        beta  = best score the minimizer can already guarantee.
        When beta <= alpha further exploration cannot change the
        outcome, so we stop (prune) that branch.
    """
    win = winner(board)
    if win == AI:
        return 10 - depth
    if win == HUMAN:
        return depth - 10
    if is_full(board):
        return 0

    if is_maximizing:
        best = -math.inf
        for move in available_moves(board):
            board[move] = AI
            best = max(best, minimax(board, depth + 1, False, alpha, beta))
            board[move] = EMPTY          # backtrack
            alpha = max(alpha, best)
            if beta <= alpha:
                break                    # prune remaining moves
        return best
    else:
        best = math.inf
        for move in available_moves(board):
            board[move] = HUMAN
            best = min(best, minimax(board, depth + 1, True, alpha, beta))
            board[move] = EMPTY          # backtrack
            beta = min(beta, best)
            if beta <= alpha:
                break                    # prune remaining moves
        return best


def ai_move(board):
    """Return the AI's optimal (unbeatable) move index using minimax."""
    best_score = -math.inf
    chosen = None
    for move in available_moves(board):
        board[move] = AI
        score = minimax(board, 0, False, -math.inf, math.inf)
        board[move] = EMPTY
        if score > best_score:
            best_score = score
            chosen = move
    return chosen


# ---------------------------------------------------------------------
#  Move grading
# ---------------------------------------------------------------------
def grade_move(board, move):
    """
    Grade the human's chosen move by scoring (via minimax) EVERY move
    they could have made, assuming the AI plays perfectly afterwards.

    The human is the minimiser, so a LOWER minimax score is better for
    the human.  Returns a (label, points) tuple.
    """
    scores = {}
    for m in available_moves(board):
        board[m] = HUMAN
        # After the human plays, it is the AI's (maximiser's) turn.
        scores[m] = minimax(board, 0, True, -math.inf, math.inf)
        board[m] = EMPTY
    values = list(scores.values())
    best = min(values)            # best outcome the human could reach
    worst = max(values)           # worst possible blunder
    played = scores[move]

    # Outcome bucket from the human's view: 0 = human wins, 1 = draw, 2 = loses
    def bucket(s):
        return 0 if s < 0 else (1 if s == 0 else 2)

    best_b, worst_b, played_b = bucket(best), bucket(worst), bucket(played)

    if played == best:
        # Optimal move -- was it critical (a worse choice would have hurt)?
        if worst_b > best_b and best_b <= 1:
            return ("Excellent", 3)
        return ("Good", 1)
    if played_b > best_b:
        # You downgraded the outcome (e.g. a draw was available, now you lose).
        return ("Worst", -2) if played == worst else ("Bad", -1)
    # Same outcome category, just not the exact-best value (rare): not a blunder.
    return ("Good", 1)


# ---------------------------------------------------------------------
#  Human interaction
# ---------------------------------------------------------------------
def human_move(board):
    """Prompt the human player for a valid move (1-9) and return it."""
    while True:
        choice = input("Your move (1-9): ").strip()
        if not choice.isdigit():
            print("  -> Please enter a number from 1 to 9.")
            continue
        pos = int(choice) - 1
        if pos < 0 or pos > 8:
            print("  -> Number must be between 1 and 9.")
            continue
        if board[pos] != EMPTY:
            print("  -> That cell is already taken. Choose another.")
            continue
        return pos


# ---------------------------------------------------------------------
#  Main game loop
# ---------------------------------------------------------------------
def play_game():
    print("=" * 45)
    print("        TIC-TAC-TOE  -  You (X) vs AI (O)")
    print("   The AI plays perfectly -- it is UNBEATABLE.")
    print("=" * 45)

    board = new_board()
    total = 0            # running move-score total
    human_turn = True    # you (X) always go first

    print_board(board)

    while not game_over(board):
        if human_turn:
            move = human_move(board)
            label, pts = grade_move(board, move)     # grade BEFORE placing
            board[move] = HUMAN
            total += pts
            sign = "+" if pts > 0 else ""
            print(f"  -> {label} move ({sign}{pts}).   Total score: {total}")
        else:
            print("AI is thinking...")
            move = ai_move(board)
            board[move] = AI
            print(f"AI plays position {move + 1}.")
        print_board(board)
        human_turn = not human_turn

    # Announce the result.
    win = winner(board)
    if win == HUMAN:
        print("Congratulations - YOU WIN!  (that should be impossible!)")
    elif win == AI:
        print("The AI wins. Better luck next time!")
    else:
        print("It's a DRAW - well played against a perfect opponent!")
    print(f"Final move score: {total}")


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
