"""
    With Alpha Beta Pruning, we can see that the evaluations get faster towards the end of the game.
    This is because we are using Aspiration window and Window Search to narrow down the search window,
    and penalize the moves that do not lead to checkmate. This makes the engine choose the moves that can potentially
    lead to checkmate.
"""

from parse_pgn import parse_pgn, extract_round_games
from analyze_game import analyze_games_with_alpha_beta_pruning_and_aspiration_window


if __name__ == "__main__":
    # Path to the PGN file
    pgn_path = "./2018-wcc.pgn"

    # Parse PGN and load games
    games = parse_pgn(pgn_path)

    for num in range(13, 14):  # Loop through specific rounds. Feel free to adjust as there are a total of 15 rounds.
        round_games = extract_round_games(games, num)
        print(f"Round {num}:")

        for game in round_games:
            res = game.headers['Result']
            print(f"Result: {'Draw' if res == '1/2-1/2' else game.headers['White']+' Won' if res == '1-0' else game.headers['Black']+' Won'}")

            # Analyze the game using our algorithm
            analyze_games_with_alpha_beta_pruning_and_aspiration_window(game)
