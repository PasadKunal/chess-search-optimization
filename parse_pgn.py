import chess.pgn


def parse_pgn(file_path):
    """Parse PGN file and return a list of games."""
    with open(file_path, "r") as pgn_file:
        games = []
        while True:
            game = chess.pgn.read_game(pgn_file)
            if game is None:
                break
            games.append(game)
    return games


def extract_round_games(games, round_number):
    """Filter games for a specific round."""
    round_games = []
    for game in games:
        if game.headers.get("Round") == str(round_number):
            round_games.append(game)
    return round_games


def extract_positions(game):
    """Extract positions from a game."""
    positions = []
    board = game.board()
    for move in game.mainline_moves():
        board.push(move)
        positions.append(board.copy())
    return positions
