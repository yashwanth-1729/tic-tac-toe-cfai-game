"""
=====================================================================
        TIC-TAC-TOE (XO-XO)  with an AI opponent
=====================================================================
A console-based Tic-Tac-Toe game where you play against a computer
that uses the MINIMAX algorithm (with Alpha-Beta pruning) to choose
its moves.

Key Data Structures & Algorithm concepts demonstrated:
  * Board represented as a 1-D list of 9 cells (indices 0..8).
  * Recursion + Backtracking  -> the minimax search tree.
  * Game-tree search          -> minimax decision rule.
  * Alpha-Beta pruning        -> optimisation that skips branches
                                 that cannot influence the result.

Difficulty levels:
  1. EASY    -> AI plays random moves.
  2. MEDIUM  -> AI looks only a few moves ahead (depth-limited minimax).
  3. HARD    -> Full minimax: the AI is mathematically UNBEATABLE.
=====================================================================
"""

import random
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
def minimax(board, depth, is_maximizing, alpha, beta, max_depth=math.inf):
    """
    Minimax recursively explores every possible continuation of the
    game and returns a score for the current board position.

        * The AI ('O') is the MAXIMIZING player  -> wants a high score.
        * The human ('X') is the MINIMIZING player -> wants a low score.

    Scoring (depth is included so the AI prefers FASTER wins and
    SLOWER losses, which makes it play in a more "human-smart" way):

        AI wins      -> +10 - depth
        Human wins   -> -10 + depth
        Draw         ->  0

    Alpha-Beta pruning:
        alpha = best score the maximizer can already guarantee.
        beta  = best score the minimizer can already guarantee.
        When alpha >= beta further exploration cannot change the
        outcome, so we stop (prune) that branch.
    """
    win = winner(board)
    if win == AI:
        return 10 - depth
    if win == HUMAN:
        return depth - 10
    if is_full(board) or depth >= max_depth:
        return 0  # draw, or we hit the depth limit (medium difficulty)

    if is_maximizing:
        best = -math.inf
        for move in available_moves(board):
            board[move] = AI
            score = minimax(board, depth + 1, False, alpha, beta, max_depth)
            board[move] = EMPTY          # backtrack
            best = max(best, score)
            alpha = max(alpha, best)
            if beta <= alpha:
                break                    # prune remaining moves
        return best
    else:
        best = math.inf
        for move in available_moves(board):
            board[move] = HUMAN
            score = minimax(board, depth + 1, True, alpha, beta, max_depth)
            board[move] = EMPTY          # backtrack
            best = min(best, score)
            beta = min(beta, best)
            if beta <= alpha:
                break                    # prune remaining moves
        return best


def best_move(board, max_depth=math.inf):
    """
    Use minimax to find the AI's optimal move.  Returns the board
    index where the AI should play.
    """
    best_score = -math.inf
    chosen = None
    for move in available_moves(board):
        board[move] = AI
        score = minimax(board, 0, False, -math.inf, math.inf, max_depth)
        board[move] = EMPTY
        if score > best_score:
            best_score = score
            chosen = move
    return chosen


def ai_move(board, difficulty):
    """Pick the AI's move according to the chosen difficulty level."""
    if difficulty == "easy":
        # Plays purely at random.
        return random.choice(available_moves(board))
    elif difficulty == "medium":
        # Depth-limited minimax -> beatable but reasonably tough.
        return best_move(board, max_depth=2)
    else:  # "hard"
        # Full minimax -> unbeatable.
        return best_move(board)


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


def choose_difficulty():
    """Ask the player which difficulty they want."""
    print("Choose difficulty:")
    print("  1. Easy   (random AI)")
    print("  2. Medium (looks a few moves ahead)")
    print("  3. Hard   (unbeatable minimax AI)")
    mapping = {"1": "easy", "2": "medium", "3": "hard"}
    while True:
        choice = input("Enter 1, 2 or 3: ").strip()
        if choice in mapping:
            return mapping[choice]
        print("  -> Invalid choice, try again.")


# ---------------------------------------------------------------------
#  Main game loop
# ---------------------------------------------------------------------
def play_game():
    print("=" * 45)
    print("        TIC-TAC-TOE  -  You (X) vs AI (O)")
    print("=" * 45)

    difficulty = choose_difficulty()
    board = new_board()

    # Let the human decide who starts.
    first = input("Do you want to go first? (y/n): ").strip().lower()
    human_turn = first != "n"

    print_board(board)

    while not game_over(board):
        if human_turn:
            move = human_move(board)
            board[move] = HUMAN
        else:
            print("AI is thinking...")
            move = ai_move(board, difficulty)
            board[move] = AI
            print(f"AI plays position {move + 1}.")
        print_board(board)
        human_turn = not human_turn

    # Announce the result.
    win = winner(board)
    if win == HUMAN:
        print("Congratulations - YOU WIN!  (impressive against minimax!)")
    elif win == AI:
        print("The AI wins. Better luck next time!")
    else:
        print("It's a DRAW.")


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
