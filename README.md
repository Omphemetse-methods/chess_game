# Chess Game

A Python implementation of a chess game that allows you to initialize a chess board with pieces and visualize the starting position.

## Overview

This project is a chess game implementation that provides:
- An 8x8 chess board
- Player management with white and black pieces
- Chess piece initialization (pawns, rooks, knights, bishops, queen, and king)
- Board visualization with pieces placed in their starting positions

## Project Structure

```
chess_game/
├── index.py              # Main entry point
├── board.py              # Board class for managing the chess board
├── player.py             # Player class for managing players and their pieces
├── piece.py              # Piece class representing individual chess pieces
├── _types/
│   └── index.py          # Type definitions (Color, PieceType enums)
└── utilis/
    └── index.py          # Utility functions (board initialization)
```

## Features

- **Board Management**: Create and manage an 8x8 chess board
- **Player System**: Support for two players (white and black)
- **Piece Initialization**: Automatically sets up all chess pieces in their standard starting positions
- **Board Visualization**: Display the board with pieces in their positions

## Requirements

- Python 3.7+

Currently, this project uses only Python standard library. However, if dependencies are added in the future, they will be listed in `requirements.txt`.

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Omphemetse-methods/chess_game.git
cd chess_game
```

2. (Optional) Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies (if any are added to `requirements.txt`):
```bash
pip install -r requirements.txt
```

## How to Run

Run the game using:

```bash
python index.py
```

This will:
1. Initialize an empty 8x8 chess board
2. Create two players (Player 1 - white, Player 2 - black)
3. Initialize all chess pieces for both players
4. Display the board with pieces in their starting positions

## Example Output

When you run the game, you'll see:
- The initial empty board with coordinate labels
- The board with all pieces placed in their starting positions

## Classes

### Board
Manages the chess board grid and provides methods to display the board with pieces.

### Player
Represents a chess player with a name and color. Handles piece initialization and management.

### Piece
Represents an individual chess piece with:
- `piece_type`: The type of piece (pawn, rook, knight, bishop, queen, king)
- `color`: The color of the piece (white or black)
- `position`: The current position on the board as a tuple (row, column)

## Future Enhancements

Potential features to add:
- Move validation
- Game logic and rules
- Turn-based gameplay
- Check/checkmate detection
- Piece movement animations
- Game history and replay

## License

This project is open source and available for educational purposes.

