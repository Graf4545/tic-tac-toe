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
    def get_smart_move(self, board):
        # Check for winning move
        for i in range(3):
            for j in range(3):
                if board.board[i][j] == ' ':
                    # Test if this move would win
                    board.board[i][j] = self.symbol
                    if board.check_winner() == self.symbol:
                        board.board[i][j] = ' '
                        return (i, j)
                    board.board[i][j] = ' '
        
        # Block opponent winning move
        opponent = 'X' if self.symbol == 'O' else 'O'
        for i in range(3):
            for j in range(3):
                if board.board[i][j] == ' ':
                    board.board[i][j] = opponent
                    if board.check_winner() == opponent:
                        board.board[i][j] = ' '
                        return (i, j)
                    board.board[i][j] = ' '
        
        # Take center if available
        if board.board[1][1] == ' ':
            return (1, 1)
        
        # Take corners
        corners = [(0,0), (0,2), (2,0), (2,2)]
        available_corners = [c for c in corners if board.board[c[0]][c[1]] == ' ']
        if available_corners:
            return random.choice(available_corners)
        
        # Random move
        return self.get_move(board)
