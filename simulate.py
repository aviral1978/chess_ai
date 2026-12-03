from chess_engine.chess_game import Chess_game

search_depth = 4
chess_match = Chess_game(search_depth)
print(chess_match.auto_play_game())