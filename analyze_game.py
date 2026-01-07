import math
from algorithm import integrate_aspiration_window_with_alpha_beta_pruning


def analyze_games_with_alpha_beta_pruning_and_aspiration_window(game, depth=3, aspiration_window=50):
    """Analyze a game and get evaluations for each move using Alpha Beta Pruning with Aspiration Window."""
    board = game.board()
    print(f"Game: {game.headers['White']} vs {game.headers['Black']}\n")
    for i, move in enumerate(game.mainline_moves()):
        board.push(move)

        if not board.is_game_over():
            # Evaluate the current position using our algorithm
            eval, best_move = integrate_aspiration_window_with_alpha_beta_pruning(board, depth, -math.inf, math.inf, True, aspiration_window)
            print(f"Move {i + 1}: {move}, Algorithm's Evaluation: {eval:.2f}, Best Move: {best_move}")
        else:
            print(f"Move {i + 1}: {move}, Game Over")
    print("\n" + "=" * 50 + "\n")
