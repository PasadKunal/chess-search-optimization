"""
    This comparison is between the traditional Monte-Carlo and Alpha-Beta Pruning with Move ordering and Transposition
    Table. The scenario taken into picture is derived from the default chess module of Python, and the depth has been
    limited to 3.
"""

import chess
import time
from evaluation import evaluate_position
from alpha_beta_with_move_ordering_and_transposition_table import alpha_beta_with_improvements
from monte_carlo import mcts


def compare_algorithms(board, depth):
    """
    Compare Alpha Beta with Aspiration Window and Search Window, and MCTS.
    """
    print("\n--- Performance Comparison ---")
    start = time.time()
    pruning_eval = alpha_beta_with_improvements(board, depth, float('-inf'), float('inf'), True)
    print(f"Alpha Beta Pruning: Eval = {pruning_eval / 100:.2f}, Time = {time.time() - start:.2f}s")

    start = time.time()
    mcts_result = mcts(board, iterations=1000)
    print(f"MCTS: Eval = {evaluate_position(mcts_result) / 100:.2f}, Time = {time.time() - start:.2f}s")


# Example Usage:
if __name__ == "__main__":
    board = chess.Board()  # Start from the initial position
    compare_algorithms(board, depth=3)
