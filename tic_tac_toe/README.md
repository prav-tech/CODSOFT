# 🎮 Tic-Tac-Toe AI

## Description

This project is an AI-powered Tic-Tac-Toe game developed using Python and Tkinter. The game allows a human player to compete against an intelligent AI opponent.

The AI uses the **Minimax Algorithm**, a popular game theory algorithm, to evaluate all possible moves and choose the optimal one. As a result, the AI is unbeatable and always plays the best possible move.

## Features

* Human vs AI gameplay
* Interactive Graphical User Interface (GUI)
* Unbeatable AI using the Minimax Algorithm
* Automatic win and draw detection
* Restart game functionality
* Real-time move evaluation

## Technologies Used

* Python
* Tkinter
* Minimax Algorithm
* Game Theory
* Recursive Search

## How It Works

1. The human player plays as **X**.
2. The AI plays as **O**.
3. After each player move, the AI calculates the best possible move using the Minimax Algorithm.
4. The game continues until a player wins or the match ends in a draw.

## Algorithm Used

### Minimax Algorithm

The Minimax Algorithm is a decision-making algorithm used in two-player games.

* Maximizing Player → AI (O)
* Minimizing Player → Human (X)

The algorithm explores all possible future game states and chooses the move that maximizes the AI's chance of winning while minimizing the player's chance of winning.

## Project Objective

To implement an AI agent that plays the classic Tic-Tac-Toe game against a human player using the Minimax Algorithm and demonstrate concepts of game theory and search algorithms.

## How to Run

Run the application using:

```bash
python tic_tac_toe_ai.py
```

## Game Rules

* The player uses **X**.
* The AI uses **O**.
* Three matching symbols in a row, column, or diagonal wins the game.
* If all cells are filled and no player wins, the game is declared a draw.

## Future Improvements

* Add Alpha-Beta Pruning for optimization
* Add difficulty levels (Easy, Medium, Hard)
* Add score tracking
* Add sound effects
* Improve UI design

## Output

The application displays a graphical Tic-Tac-Toe board where the user competes against an AI opponent that never loses.

## Author

Pravallika
