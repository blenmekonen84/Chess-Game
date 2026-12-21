<img width="366" height="447" alt="Screenshot 2026-12-20 190349" src="https://github.com/user-attachments/assets/c2027f63-c536-4fcd-8c6f-e886617526da" />
<img width="370" height="444" alt="Screenshot 2026-12-20 190332" src="https://github.com/user-attachments/assets/38dbf68e-c341-4e33-85fa-3c9e0bd140e7" />
<img width="371" height="447" alt="Screenshot 2026-12-20 190320" src="https://github.com/user-attachments/assets/0dd7fce7-c83a-4abf-b124-830466a0e58e" />
<img width="374" height="446" alt="Screenshot 2026-12-20 184404" src="https://github.com/user-attachments/assets/caabb0d6-d313-4586-9865-ae4e41e179ad" />
<img width="366" height="447" alt="Screenshot 2026-12-20 190349" src="https://github.com/user-attachments/assets/4b55746e-ec69-40c4-a366-ac69e6dfbd97" />
<img width="366" height="447" alt="Screenshot 2026-12-20 190349" src="https://github.com/user-attachments/assets/8c48a370-5e53-4ea7-a368-49920d08ff4c" />
# Chess Game

A chess game built with Python using the CMU Graphics library, featuring a bot opponent.

<img width="366" height="447" alt="Screenshot 2026-12-20 190349" src="https://github.com/user-attachments/assets/c2027f63-c536-4fcd-8c6f-e886617526da" />
<img width="370" height="444" alt="Screenshot 2026-12-20 190332" src="https://github.com/user-attachments/assets/38dbf68e-c341-4e33-85fa-3c9e0bd140e7" />
<img width="371" height="447" alt="Screenshot 2026-12-20 190320" src="https://github.com/user-attachments/assets/0dd7fce7-c83a-4abf-b124-830466a0e58e" />
<img width="374" height="446" alt="Screenshot 2026-12-20 184404" src="https://github.com/user-attachments/assets/caabb0d6-d313-4586-9865-ae4e41e179ad" />
<img width="366" height="447" alt="Screenshot 2026-12-20 190349" src="https://github.com/user-attachments/assets/4b55746e-ec69-40c4-a366-ac69e6dfbd97" />
<img width="366" height="447" alt="Screenshot 2026-12-20 190349" src="https://github.com/user-attachments/assets/8c48a370-5e53-4ea7-a368-49920d08ff4c" />
## How to Play

### Getting Started
1. Run the game: `python main.py`
2. Click the **"Start Game!"** button to begin

### Game Rules

#### Objective
- Capture the opponent's king (Checkmate)
- You play as the **white pieces** (light colored)
- The **bot plays as the black pieces** (dark colored)

#### How to Move
1. **Click a white piece** to select it (it will turn hot pink)
2. **Click on a valid square** to move the piece there
   - Valid moves are shown as blue circles (can capture) or blue dots (empty squares)
3. **Press R** to restart the game at any time
4. **Press G** to trigger game over

#### Piece Movement Rules

| Piece | How it moves |
|-------|--------------|
| **Pawn (P)** | Moves forward 1 square (or 2 squares on first move). Captures diagonally. |
| **Knight (N)** | Moves in an L-shape (2 squares in one direction, 1 square perpendicular). |
| **Bishop (B)** | Moves diagonally any number of squares. |
| **Rook (R)** | Moves horizontally or vertically any number of squares. |
| **Queen (Q)** | Moves any direction (horizontal, vertical, or diagonal) any number of squares. |
| **King (K)** | Moves 1 square in any direction. |

### Game Status

The top banner shows:
- **"Your Turn"** (pink) - Click to move your pieces
- **"Bot's Turn"** (gray) - Wait for the bot to move
- **"Game Over"** (red) - Shows when the game ends

### Winning Conditions

- **Checkmate**: You put the opponent in check with no legal moves → **You Win!**
- **Checkmate**: Bot puts you in check with no legal moves → **Bot Wins!**
- **Stalemate**: A player has no legal moves but is not in check → **Draw**

## Game Features

- **Smart Bot AI**: Uses Minimax algorithm with alpha-beta pruning to look 2 moves ahead
- **Move Validation**: All chess rules are enforced
- **Check Detection**: Detects when the king is under attack
- **Legal Move Highlighting**: Shows which squares you can move to

## Controls

| Key | Action |
|-----|--------|
| **R** | Restart the game |
| **G** | End the game (Game Over) |
| **Mouse Click** | Select pieces and move |

## File Structure

```
Chess-Game/
├── main.py          # Main game file
├── requirements.txt # Dependencies
├── README.md        # This file
└── images/          # Chess piece images
    ├── wP.png       # White Pawn
    ├── wN.png       # White Knight
    ├── wB.png       # White Bishop
    ├── wR.png       # White Rook
    ├── wQ.png       # White Queen
    ├── wK.png       # White King
    ├── bP.png       # Black Pawn
    ├── bN.png       # Black Knight
    ├── bB.png       # Black Bishop
    ├── bR.png       # Black Rook
    ├── bQ.png       # Black Queen
    └── bK.png       # Black King
```

## Installation

1. Make sure Python 3.x is installed
2. Install dependencies: `pip install -r requirements.txt`
3. Run the game: `python main.py`

## Have Fun! ♔

