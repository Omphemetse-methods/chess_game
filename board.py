from player import Player

class Board:
    def __init__(self, n, m):
        self.dimensions = (n,m)
        self.grid = [[f"{x}{y}" for y in range(m)] for x in range(n)]

    def printBoardWithPieces(self, player1: Player, player2: Player):
        print('\n!Board with pieces')
        for _ , piece in player1.pieces.items():
           self.grid[piece.position[0]][piece.position[1]] = piece.piece_type
        for _ , piece in player2.pieces.items():
            self.grid[piece.position[0]][piece.position[1]] = piece.piece_type
            
        for row in self.grid:
            print(row)