from enum import Enum

class Color(Enum):
    black = "black"
    white = "white"

class PieceType(Enum):
    pawn = 'pawn'
    rook = 'rook'   
    bishop = 'bishop'
    queen = 'queen'
    king = 'king' 