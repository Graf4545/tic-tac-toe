import random
from board import GameBoard

class AIPlayer:
    def __init__(self, symbol='O'):
        self.symbol = symbol
    
    def get_move(self, board):
        # Simple random move for now
        empty_cells = []
        for i in range(3):
            for j in range(3):
                if board.board[i][j] == ' ':
                    empty_cells.append((i, j))
        
        return random.choice(empty_cells) if empty_cells else (0, 0)
