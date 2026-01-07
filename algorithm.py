import math
from evaluation import evaluate_position


def integrate_aspiration_window_with_alpha_beta_pruning(board, depth, alpha, beta, maximizing_player, aspiration_window=50):
    """
    Integrates alpha-beta pruning with aspiration windows for a more efficient search.

    Parameters:
    - board: The current chess board state.
    - depth: The depth to search in the game tree.
    - alpha: The alpha value for pruning (best value for the maximizer so far).
    - beta: The beta value for pruning (best value for the minimizer so far).
    - maximizing_player: True if it's the maximizer's turn, False otherwise.
    - aspiration_window: A fixed range around the expected value for narrowing the search window.

    Returns:
    - The evaluation score of the board at the given depth.
    - The best move determined at this level of the tree.
    """
    if depth == 0 or board.is_game_over():
        return evaluate_position(board), None

    # Narrow the alpha-beta window using the aspiration window
    window_min = alpha - aspiration_window
    window_max = beta + aspiration_window

    best_move = None

    if maximizing_player:
        max_eval = -math.inf
        for move in board.legal_moves:  # Iterate through all legal moves
            board.push(move)
            # Recursively evaluate the resulting board position for the minimizing(black) player
            eval, _ = integrate_aspiration_window_with_alpha_beta_pruning(board, depth - 1, window_min, window_max, False, aspiration_window)
            board.pop()  # Undo the move
            if eval > max_eval:
                max_eval = eval
                best_move = move
            alpha = max(alpha, eval)
            if alpha >= beta:  # Prune the branch
                break  # Beta cutoff: stop exploring further
        return max_eval, best_move
    else:
        min_eval = math.inf
        for move in board.legal_moves:
            board.push(move)
            eval, _ = integrate_aspiration_window_with_alpha_beta_pruning(board, depth - 1, window_min, window_max, True, aspiration_window)
            board.pop()
            if eval < min_eval:
                min_eval = eval
                best_move = move
            beta = min(beta, eval)
            if beta <= alpha:  # Prune the branch
                break
        return min_eval, best_move
