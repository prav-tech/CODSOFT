import tkinter as tk
from tkinter import messagebox
import math

board = [" " for _ in range(9)]

# Check winner
def check_winner(player):
    win_positions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for pos in win_positions:
        if all(board[i] == player for i in pos):
            return True
    return False

# Check draw
def is_draw():
    return " " not in board

# Minimax Algorithm
def minimax(is_maximizing):

    if check_winner("O"):
        return 1

    if check_winner("X"):
        return -1

    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(best_score, score)

        return best_score

# AI Move
def ai_move():

    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"

            score = minimax(False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"
    buttons[move]["text"] = "O"

# Restart game
def restart():
    global board
    board = [" " for _ in range(9)

]
    for btn in buttons:
        btn.config(text="", state="normal")

# Button click
def player_move(index):

    if board[index] != " ":
        return

    board[index] = "X"
    buttons[index]["text"] = "X"

    if check_winner("X"):
        messagebox.showinfo("Game Over", "🎉 You Win!")
        restart()
        return

    if is_draw():
        messagebox.showinfo("Game Over", "🤝 Draw!")
        restart()
        return

    ai_move()

    if check_winner("O"):
        messagebox.showinfo("Game Over", "🤖 AI Wins!")
        restart()
        return

    if is_draw():
        messagebox.showinfo("Game Over", "🤝 Draw!")
        restart()

# Main Window
root = tk.Tk()
root.title("Tic-Tac-Toe AI")
root.geometry("400x450")

title = tk.Label(
    root,
    text="Tic-Tac-Toe AI",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = []

for i in range(9):
    btn = tk.Button(
        frame,
        text="",
        font=("Arial", 24),
        width=5,
        height=2,
        command=lambda i=i: player_move(i)
    )

    btn.grid(row=i//3, column=i%3)

    buttons.append(btn)

restart_btn = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 12),
    command=restart
)

restart_btn.pack(pady=20)

root.mainloop()