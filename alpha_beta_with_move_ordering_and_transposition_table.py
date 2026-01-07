import time
from evaluation import evaluate_position


def timed_execution(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        # print(f"{func.__name__} executed in {end_time - start_time:.2f} seconds.")
        return result
    return wrapper


# Transposition table
transposition_table = {}


@timed_execution
def alpha_beta_with_improvements(board, depth, alpha, beta, maximizing_player):
    """
        Alpha-beta pruning with move ordering, and a transposition table.

        Parameters:
        - board: Current chess board state.
        - depth: Depth to search in the game tree.
        - alpha: Alpha value for pruning (best value for the maximizer so far).
        - beta: Beta value for pruning (best value for the minimizer so far).
        - maximizing_player: True if it's the maximizer's turn, False otherwise.

        Returns:
        - The evaluation score of the board at the given depth.
    """
    if board.fen() in transposition_table:
        return transposition_table[board.fen()]

    # Terminal condition: leaf node or game over
    if depth == 0 or board.is_game_over():
        return evaluate_position(board)

    if maximizing_player:
        max_eval = float('-inf')
        # Sort moves to prioritize checks (move ordering optimization)
        for move in sorted(board.legal_moves, key=lambda m: board.gives_check(m), reverse=True):  # Move ordering
            board.push(move)
            eval = alpha_beta_with_improvements(board, depth - 1, alpha, beta, False)
            board.pop()  # Undo the move
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break  # Beta cutoff: stop exploring further
        transposition_table[board.fen()] = max_eval
        return max_eval
    else:
        min_eval = float('inf')
        for move in sorted(board.legal_moves, key=lambda m: board.gives_check(m), reverse=True):
            board.push(move)
            eval = alpha_beta_with_improvements(board, depth - 1, alpha, beta, True)
            board.pop()
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        transposition_table[board.fen()] = min_eval
        return min_eval
