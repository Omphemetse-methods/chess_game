from board import Board

def initializeBoard() -> Board:
    n, m = 8, 8  # board dimensions
    board = Board(n,m)
    
    print('!Initiale board')
    for row in board.grid:
        print(row)
    
    return board
