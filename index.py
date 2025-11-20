from board import Board
from player import Player
from utilis.index import initializeBoard


def startGame():
   # intialize chess board
    board = initializeBoard()

    # intialize players
    player1 = Player(name='Player 1', color='white')
    player1.initializePieces()

    player2 = Player(name='Player 2', color='black')
    player2.initializePieces()

    # print board with pieces
    board.printBoardWithPieces(player1, player2)


if __name__ == "__main__":
    print('!starting chess game', '\n')
    startGame()