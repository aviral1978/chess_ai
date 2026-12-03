import discord
from discord_token import *
from chess_engine.chess_game import Chess_game
import time
import chess, chess.svg


is_active_game = False
current_player = None
game_end_time = None
game = None

def activate_bot():

    intents = discord.Intents.default()
    intents.message_content = True
    # intents = discord.Intents.all()

    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        print(f'We have logged in as {client.user}')

    @client.event
    async def on_message(message):
        global is_active_game, current_player, game_end_time, game

        target_channel = client.get_channel(1249038471928374512)
        if message.channel == target_channel and message.content[0] == "!":

            command = message.content
            player = message.author


            if command == "!help":
                help_text = '''
                    Instructions:\n
                    Only one player can play against the bot. There will be 10 minutes worth of gametime.\n
                    to make a move, type in ![move]. For example, if you want to move a pawn from e2 to e4, type "!e2e4".'''
                await target_channel.send(help_text)



            if is_active_game and game_end_time-time.time() < 0:
                await target_channel.send(f'ran out of time with player {current_player}')
                current_player = None
                is_active_game = False

            if command[:6] == "!start" and not is_active_game:
                try:
                    plies = 4
                    if len(command) == 8 and int(command[7]) <= 4:
                        plies = int(command[7])
                    await target_channel.send(f'Starting chess game with {player} with difficulty at {plies}')
                    game_end_time = time.time() + 600
                    game = Chess_game(plies)
                    # embed = discord.Embed()
                    # a = chess.svg.board(board=game.board, size=700)
                    # embed.description = a
                    # await target_channel.send(a)
                    current_player = player
                    is_active_game = True

                except Exception:
                    await target_channel.send("Incorrect input, please type in correct input to start game. Ex: '!start 4'")
            else:
                await target_channel.send(f'Currently in game with {current_player}. {round(game_end_time - time.time(), 0)} seconds remainig')
            

            if is_active_game and message.author == current_player:
                if command == "!moves":
                    await target_channel.send(game.board.legal_moves)
                response_text = f'\nTime remaning: {round(game_end_time - time.time(), 0)}\n'
                try:
                    game.board.push_san(command[1:])
                    if game.board.is_checkmate():
                        response_text = f"You won!"
                        is_active_game = False
                    if game.board.is_stalemate():
                        response_text = "Stalemate"
                    if game.board.is_insufficient_material():
                        response_text = "Stalemate"
                    if game.turn == 1:
                        game.turn = 0
                    else:
                        game.turn = 1
                    move = game.make_move()
                    if game.turn == 1:
                        game.turn = 0
                    else:
                        game.turn = 1
                    if move == 0:
                        response_text = f"Winner is {game.winner}!"
                        is_active_game = False
                    else:
                        game.board.push(move)
                        response_text = f"{response_text}Your move: {command[1:]}\nAI move: {move}\n"
                        number = 8
                        board_display = str(game.board)
                        formatted_rows = ''
                        for i in range(len(board_display)):
                            if board_display[i] == '\n':
                                formatted_rows = f"{formatted_rows} {str(number)}\n{str(number-1)} "
                                number -= 1
                            else:
                                formatted_rows = formatted_rows + board_display[i]
                        formatted_rows = f"8 {formatted_rows} 1"
                        board_display = f"`  a b c d e f g h  \n{formatted_rows}\n  a b c d e f g h   `\n{'='*20}"
                        board_display = board_display.replace(".","-")
                        response_text = f"{response_text}{board_display}"
                    await target_channel.send(response_text)
                except Exception as e:
                    number = 8
                    board_display = str(game.board)
                    formatted_rows = ''
                    for i in range(len(board_display)):
                        if board_display[i] == '\n':
                            formatted_rows = f"{formatted_rows} {str(number)}\n{str(number-1)} "
                            number -= 1
                        else:
                            formatted_rows = formatted_rows + board_display[i]
                    formatted_rows = f"8 {formatted_rows} 1"
                    board_display = f"`  a b c d e f g h  \n{formatted_rows}\n  a b c d e f g h   `\n{'='*20}"
                    board_display = board_display.replace(".","-")
                    print(f"Failed to move in chess with exception {e}")
                    await target_channel.send(f"{response_text}Illegal move, try again.\n{board_display}")







    

    client.run(token)


activate_bot()