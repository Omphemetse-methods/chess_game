from _types.index import Color, PieceType
from typing import Tuple

class Piece:
    def __init__(self, color: Color, position: tuple[int,int], piece_type: PieceType):
        self.piece_type = piece_type
        self.color = color
        self.position = position