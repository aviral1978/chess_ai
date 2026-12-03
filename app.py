import traceback
from flask import Flask, Response, request
import webbrowser
import time
import chess
import chess.svg
from chess_engine.chess_game import Chess_game

game = Chess_game(4)
is_game_over = False
status_message = ''


app = Flask(__name__)
# Front Page of the Flask Web Page
@app.route("/")
def main():
    global game, status_message, is_game_over
    if game.winner != None:
        is_game_over = True
        status_message = game.winner
    try:
        if game.turn and (not is_game_over):
            move = game.make_move()
            game.board.push(move)
            status_message = "Human Turn"
            game.turn = 0
    except Exception as e:
        print(f"crashed in AI turn with exception {e}")
    if game.winner != None:
        is_game_over = True
        status_message = game.winner

    html_output = '<html><head>'
    html_output += '<style>input {font-size: 20px; } button { font-size: 20px; }</style>'
    html_output += '</head><body>'
    html_output += f'<p></a>{status_message}<a></p>'
    html_output += '<img width=510 height=510 src="/board.svg?%f"></img></br></br>' % time.time()
    html_output += '<form action="/game/" method="post"><button name="New Game" type="submit">New Game</button></form>'
    html_output += '<form action="/undo/" method="post"><button name="Undo" type="submit">Undo Last Move</button></form>'
    html_output += '<form action="/move/"><input type="submit" value="Make Human Move:"><input name="move" type="text"></input></form>'
    return html_output

# Display Board
@app.route("/board.svg/")
def board():
    return Response(chess.svg.board(board=game.board, size=700), mimetype='image/svg+xml')


# Human Move
@app.route("/move/")
def move():
    print("ji")
    global status_message
    try:
        if (not game.turn) and (not is_game_over):
            move = request.args.get('move', default="")
            game.board.push_san(move)
            game.turn = 1
            status_message = "AI Turn"
    except Exception:
        traceback.print_exc()
        status_message = "Illegal Move"
    return main()


# # Make Ai’s Move
# @app.route("/dev/", methods=['POST'])
# def dev():
#     try:
#         aimove()
#     except Exception:
#         traceback.print_exc()
#     return main()



# New Game
@app.route("/game/", methods=['POST'])
def game_reset():
    game.board.reset()
    game.turn = 1
    return main()


# Undo
@app.route("/undo/", methods=['POST'])
def undo():
    try:
        game.board.pop()
    except Exception:
        traceback.print_exc()
    return main()

if __name__ == '__main__':
    host_addr = "127.0.0.1"
    port = 5001
    webbrowser.open(f"http://{host_addr}:{str(port)}/")
    app.run(host=host_addr, port = port)