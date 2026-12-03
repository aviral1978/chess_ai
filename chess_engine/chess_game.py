import chess
import chess.polyglot
from .piece_values import *
import os

path = os.path.dirname(os.path.abspath(__file__))

class Chess_game:
    def __init__(self, plies) -> None:
        self.board = chess.Board()
        self.winner = None
        self.turn = 1 # white, min player
        self.plies = plies #depth of looking, deeper the better but slower
        self.move_count = 0 #prevents inf loops


    def auto_play_game(self):

        while True:
            self.move_count += 1
            if self.turn:
                print("White Turn")
            else:
                print("Black Turn")
            move = self.make_move()
            if self.winner != None or not move or self.move_count > 1000:
                break
            self.board.push(move)
            if self.turn:
                self.turn = 0
            else:
                self.turn = 1
            board_display = str(self.board)
            formatted_rows = ''
            number = 1
            for i in range(len(board_display)):
                if board_display[i] == '\n':
                    formatted_rows = f"{formatted_rows} {str(number)}\n{str(number+1)} "
                    number += 1
                else:
                    formatted_rows = formatted_rows + board_display[i]
            formatted_rows = f"1 {formatted_rows} 8"
            board_display = f"  a b c d e f g h  \n{formatted_rows}\n  a b c d e f g h   \n{'='*20}"
            print(board_display)

        
        return self.winner
        


    def make_move(self):
        #check win first
        if self.board.is_checkmate():
            if self.turn:
                self.winner = "White"
            else:
                self.winner = "Black"
            return 0
        if self.board.is_stalemate():
            self.winner = "Stalemate"
            return 0
        if self.board.is_insufficient_material():
            self.winner = "Stalemate"
            return 0
        try:
            #Reading from openers
            move = chess.polyglot.MemoryMappedReader(f"{path}/books/human.bin").weighted_choice(self.board).move
            return move
        except:
            #minimax alpha beta
            if self.turn == 1:
                move = self.min_value( self.plies, float('-inf'),float('inf'))[1]
            else:
                move = self.max_value( self.plies, float('-inf'),float('inf'))[1]
            return move
    
    def min_value(self, plies : int, alpha : int, beta : int):
        if plies == 0:
            return self.evaluate_board(), None
        if self.board.is_checkmate():
            return 9999, None
        if self.board.is_stalemate():
            return 0, None
        if self.board.is_insufficient_material():
            return 0, None
        best_score : int = float('inf')
        best_move = None
        # get all legal moves and search to find best one for min player
        legal_moves = self.board.legal_moves
        for move in legal_moves:
            self.board.push(move)
            value = self.max_value(plies-1, alpha, beta)[0]
            self.board.pop()
            if value < best_score:
                best_score = value
                beta = min(beta, value)
                best_move = move
            if value <= alpha:
                return value, best_move
        return best_score, best_move
    
    
    def max_value(self, plies : int, alpha : int, beta : int):
        if plies == 0:
            return self.evaluate_board(), None
        if self.board.is_checkmate():
            return -9999, None
        if self.board.is_stalemate():
            return 0, None
        if self.board.is_insufficient_material():
            return 0, None
        best_score : int = float('-inf')
        best_move = None
        # get all legal moves and search to find best one for max player
        legal_moves = self.board.legal_moves
        for move in legal_moves:
            self.board.push(move)
            value = self.min_value(plies-1, alpha, beta)[0]
            self.board.pop()
            if value > best_score:
                best_score = value
                alpha = max(alpha, value)
                best_move = move
            if value >= beta:
                return value, best_move
        return best_score, best_move
    


    def evaluate_board(self):
        '''
        White wants to have a lower score
        '''
        if self.board.is_checkmate():
            if self.turn:
                return -9999
            else:
                return 9999
        if self.board.is_stalemate():
                return 0
        if self.board.is_insufficient_material():
                return 0
        piece_counts = {'num_wp':len(self.board.pieces(chess.PAWN, chess.WHITE)),
        'num_bp':len(self.board.pieces(chess.PAWN, chess.BLACK)),
        'num_wn':len(self.board.pieces(chess.KNIGHT, chess.WHITE)),
        'num_bn':len(self.board.pieces(chess.KNIGHT, chess.BLACK)),
        'num_wb':len(self.board.pieces(chess.BISHOP, chess.WHITE)),
        'num_bb':len(self.board.pieces(chess.BISHOP, chess.BLACK)),
        'num_wr':len(self.board.pieces(chess.ROOK, chess.WHITE)),
        'num_br':len(self.board.pieces(chess.ROOK, chess.BLACK)),
        'num_wq':len(self.board.pieces(chess.QUEEN, chess.WHITE)),
        'num_bq':len(self.board.pieces(chess.QUEEN, chess.BLACK)),
        'num_bk':len(self.board.pieces(chess.KING, chess.BLACK)),
        'num_wk':len(self.board.pieces(chess.KING, chess.WHITE))}
        piece_score = 0
        for key in piece_counts:
            multiplier = 1
            if key[-2] == 'w':
                multiplier = -1
            piece_score += individual_piece_values[key[-1]]*piece_counts[key]*multiplier
        
        pst_score = 0
        pst_score += -sum([pawntable[i] for i in self.board.pieces(chess.PAWN, chess.WHITE)]) + sum([pawntable[chess.square_mirror(i)]for i in self.board.pieces(chess.PAWN, chess.BLACK)])

        pst_score += -sum([knightstable[i] for i in self.board.pieces(chess.KNIGHT, chess.WHITE)])+ sum([knightstable[chess.square_mirror(i)]
                                for i in self.board.pieces(chess.KNIGHT, chess.BLACK)])
        pst_score += -sum([bishopstable[i] for i in self.board.pieces(chess.BISHOP, chess.WHITE)])+ sum([bishopstable[chess.square_mirror(i)]
                                for i in self.board.pieces(chess.BISHOP, chess.BLACK)])
        pst_score += -sum([rookstable[i] for i in self.board.pieces(chess.ROOK, chess.WHITE)]) + sum([rookstable[chess.square_mirror(i)]
                            for i in self.board.pieces(chess.ROOK, chess.BLACK)])
        pst_score += -sum([queenstable[i] for i in self.board.pieces(chess.QUEEN, chess.WHITE)]) + sum([queenstable[chess.square_mirror(i)]
                                for i in self.board.pieces(chess.QUEEN, chess.BLACK)])
        #Future implementation the second kings square
        pst_score += -sum([kingstable[i] for i in self.board.pieces(chess.KING, chess.WHITE)]) + sum([kingstable[chess.square_mirror(i)]
                            for i in self.board.pieces(chess.KING, chess.BLACK)])
        
        return piece_score + pst_score