from board import GameBoard
from ai import AIPlayer

def get_player_move(board):
    while True:
        try:
            row = int(input(\"Enter row (0-2): \"))
            col = int(input(\"Enter column (0-2): \"))
            
            if 0 <= row <= 2 and 0 <= col <= 2:
                if board.board[row][col] == ' ':
                    return row, col
                else:
                    print(\"Cell already occupied! Try again.\")
            else:
                print(\"Please enter numbers between 0 and 2!\")
        except ValueError:
            print(\"Please enter valid numbers!\")

def main():
    board = GameBoard()
    ai = AIPlayer('O')
    current_player = 'X'
    
    print(\"Welcome to Tic-Tac-Toe!\")
    print(\"You are 'X', AI is 'O'\")
    
    while True:
        board.display()
        
        if current_player == 'X':
            # Human player
            row, col = get_player_move(board)
            board.make_move(row, col, current_player)
            current_player = 'O'
        else:
            # AI player
            print(\"AI is thinking...\")
            row, col = ai.get_smart_move(board)
            board.make_move(row, col, current_player)
            current_player = 'X'
        
        # Check game state
        winner = board.check_winner()
        if winner:
            board.display()
            print(f\"Player {winner} wins!\")
            break
        
        if board.is_full():
            board.display()
            print(\"It's a draw!\")
            break

if __name__ == \"__main__\":
    main()
