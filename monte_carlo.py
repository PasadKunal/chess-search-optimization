import random


class MCTSNode:
    def __init__(self, board, parent=None):
        self.board = board  # The chess board with 64 spots
        self.parent = parent
        self.children = []
        self.visits = 0
        self.value = 0

    def is_fully_expanded(self):
        return len(self.children) == len(list(self.board.legal_moves))  # All the moves are being considered

    def best_child(self, exploration_weight=1.414):
        """
        Choosing the best move
        """
        return max(
            self.children,
            key=lambda child: child.value / (child.visits + 1) + exploration_weight * (2 * (self.visits)**0.5 / (child.visits + 1))
        )


def mcts(board, iterations=1000):
    root = MCTSNode(board)

    for _ in range(iterations):
        node = root
        while node.is_fully_expanded():
            node = node.best_child()
        if not node.board.is_game_over():
            for move in node.board.legal_moves:  # We still want to predict the move upon abrupt termination
                child_board = node.board.copy()
                child_board.push(move)
                node.children.append(MCTSNode(child_board, node))
        leaf = random.choice(node.children)
        simulation_result = simulate_game(leaf.board)
        backpropagate(leaf, simulation_result)  # Using backpropagation for choosing the best move

    return root.best_child(exploration_weight=0).board


def simulate_game(board):
    """
    Play a random game and return the result: 1 for white win, -1 for black win, 0 for draw.
    """
    current_board = board.copy()
    while not current_board.is_game_over():
        move = random.choice(list(current_board.legal_moves))
        current_board.push(move)
    result = current_board.result()
    if result == "1-0":
        return 1
    elif result == "0-1":
        return -1
    else:
        return 0


def backpropagate(node, result):
    """
    Update the node's value and visit count up to the root.
    """
    while node is not None:
        node.visits += 1
        node.value += result
        result = -result  # Switch perspective for opponent
        node = node.parent
