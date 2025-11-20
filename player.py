from _types.index import Color
from piece import Piece

class Player:
    def __init__(self, name: str, color: Color):
        self.name = name
        self.color = color
        self.pieces = {}

    # initialize pieces for the player
    def initializePieces(self):

        rook1 = Piece(piece_type='rook', color=self.color, position=(0,0) if self.color == 'white' else (7,0))
        rook2 = Piece(piece_type='rook', color=self.color, position=(0,7) if self.color == 'white' else (7,7))
        knight1 = Piece(piece_type='knight', color=self.color, position=(0,1) if self.color == 'white' else (7,1))
        knight2 = Piece(piece_type='knight', color=self.color, position=(0,6) if self.color == 'white' else (7,6))
        bishop1 = Piece(piece_type='bishop', color=self.color, position=(0,2) if self.color == 'white' else (7,2))
        bishop2 = Piece(piece_type='bishop', color=self.color, position=(0,5) if self.color == 'white' else (7,5))
        queen = Piece(piece_type='queen', color=self.color, position=(0,3) if self.color == 'white' else (7,3))
        king = Piece(piece_type='king', color=self.color, position=(0,4) if self.color == 'white' else (7,4))

        pawn1 = Piece(piece_type='pawn', color=self.color, position=(1,0) if self.color == 'white' else (6,0))
        pawn2 = Piece(piece_type='pawn', color=self.color, position=(1,1) if self.color == 'white' else (6,1))
        pawn3 = Piece(piece_type='pawn', color=self.color, position=(1,2) if self.color == 'white' else (6,2))
        pawn4 = Piece(piece_type='pawn', color=self.color, position=(1,3) if self.color == 'white' else (6,3))
        pawn5 = Piece(piece_type='pawn', color=self.color, position=(1,4) if self.color == 'white' else (6,4))
        pawn6 = Piece(piece_type='pawn', color=self.color, position=(1,5) if self.color == 'white' else (6,5))
        pawn7 = Piece(piece_type='pawn', color=self.color, position=(1,6) if self.color == 'white' else (6,6))
        pawn8 = Piece(piece_type='pawn', color=self.color, position=(1,7) if self.color == 'white' else (6,7))

        # add pieces to the player's pieces dictionary
        self.pieces = {
            'rook1': rook1,
            'rook2': rook2,
            'knight1': knight1,
            'knight2': knight2,
            'bishop1': bishop1,
            'bishop2': bishop2,
            'queen': queen,
            'king': king,
            'pawn1': pawn1,
            'pawn2': pawn2,
            'pawn3': pawn3,
            'pawn4': pawn4,
            'pawn5': pawn5,
            'pawn6': pawn6,
            'pawn7': pawn7,
            'pawn8': pawn8,
        }