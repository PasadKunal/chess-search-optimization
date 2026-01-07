import chess


def evaluate_position(board):
    """
    Evaluate the board position with material balance and simple heuristics.
    """
    material = 0
    piece_values = {
        chess.PAWN: 1.0,
        chess.KNIGHT: 3.0,
        chess.BISHOP: 3.1,  # Slightly favor bishops over knights due to bishop pair advantage
        chess.ROOK: 5.0,
        chess.QUEEN: 9.0,
        chess.KING: 0.0
    }

    # Calculate material balance
    for piece_type in piece_values:
        material += len(board.pieces(piece_type, chess.WHITE)) * piece_values[piece_type]
        material -= len(board.pieces(piece_type, chess.BLACK)) * piece_values[piece_type]

    # Add mobility heuristic (number of legal moves for the side to move)
    mobility = len(list(board.legal_moves)) * 0.1
    if board.turn:  # White's turn
        material += mobility
    else:  # Black's turn
        material -= mobility

    # Return evaluation scaled to centipawns
    return material
