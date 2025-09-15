import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title("Tic-Tac-Toe")

# Variables
current_player = "X"
board = [" " for _ in range(9)]
buttons = []

# Function to check for a win
def check_winner(player):
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for combo in win_combos:
        if all(board[i] == player for i in combo):
            return True
    return False

# Function to check for a draw
def is_draw():
    return all(cell != " " for cell in board)

# Function to handle a button press (cell click)
def on_click(i):
    global current_player

    if board[i] == " ":
        board[i] = current_player
        buttons[i].config(text=current_player, state="disabled")

        if check_winner(current_player):
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            disable_all_buttons()
        elif is_draw():
            messagebox.showinfo("Game Over", "It's a draw!")
            disable_all_buttons()
        else:
            current_player = "O" if current_player == "X" else "X"

# Function to disable all buttons after game ends
def disable_all_buttons():
    for btn in buttons:
        btn.config(state="disabled")

# Function to reset the game
def reset_game():
    global board, current_player
    board = [" " for _ in range(9)]
    current_player = "X"
    for i in range(9):
        buttons[i].config(text=" ", state="normal")

# Create buttons (3x3 grid)
for i in range(9):
    btn = tk.Button(root, text=" ", width=8, height=4,
                    font=('Arial', 24), command=lambda i=i: on_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

# Add Restart Button
restart_btn = tk.Button(root, text="Restart", font=('Arial', 14), command=reset_game)
restart_btn.grid(row=3, column=0, columnspan=3, sticky="nsew", pady=10)

# Run the GUI loop
root.mainloop()
