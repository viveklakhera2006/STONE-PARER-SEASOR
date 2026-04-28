# Stone Paper Scissors Game

A fun and interactive command-line Stone Paper Scissors game built with Python. Play against the computer and keep track of your score across multiple rounds!

## Features

- 🎮 **Interactive Gameplay** - Play multiple rounds against the computer
- 🏆 **Score Tracking** - Keep track of wins, losses, and draws
- 🎲 **Random Computer Moves** - The computer makes random choices each round
- 🎨 **User-Friendly Interface** - Clear menu-driven interface with formatted output
- 🎯 **Simple Rules** - Classic Stone Paper Scissors rules apply

## How to Play

### Requirements
- Python 3.x installed on your system

### Running the Game

```bash
python "stone paper scissor.py"
```

### Game Instructions

1. When the game starts, you'll see a menu with four options:
   - **1. Stone** - Select stone
   - **2. Paper** - Select paper
   - **3. Scissors** - Select scissors
   - **4. Quit** - Exit the game

2. Enter your choice (1, 2, 3, or 4)

3. The computer will randomly select its move

4. The round result will be displayed:
   - **YOU WIN** - Your move beats the computer's move
   - **COMPUTER WINS** - The computer's move beats yours
   - **IT'S A DRAW** - Both moves are the same

5. Your score and the computer's score will be updated and displayed

6. Continue playing as many rounds as you want

7. Enter **4** to quit and see the final scores

## Game Rules

- **Stone beats Scissors** ✋
- **Paper beats Stone** 📄
- **Scissors beats Paper** ✂️
- **Same moves result in a Draw** 🤝

## Example Gameplay

```
===================================
   STONE  PAPER  SCISSORS GAME
===================================

Choose your move:
  1. Stone
  2. Paper
  3. Scissors
  4. Quit

Enter your choice (1/2/3/4): 1

--- Round 1 ---
You chose    : STONE
Computer chose: SCISSORS
Result: YOU WIN this round!

Score => You: 1  |  Computer: 0
```

## Project Structure

```
stone-paper-scissor-game/
├── stone paper scissor.py    # Main game file
└── README.md                 # This file
```

## Functions

- **`get_computer_choice()`** - Returns a random choice for the computer
- **`check_winner(player, computer)`** - Determines the round winner
- **`play_game()`** - Main game loop that handles user input and game flow

## Future Enhancements

- 🎵 Add sound effects
- 💾 Save high scores to a file
- 🎮 Multiplayer mode
- 🏅 Achievement/badge system
- 📊 Game statistics and history

## License

This project is open source and available for educational purposes.

## Author

Created by ys7337211

---

Enjoy the game! 🎉
