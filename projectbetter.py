import tkinter as tk
from tkinter import messagebox

# Function to handle a button click
def button_click(row, col):
    if board[row][col] == "":
        board[row][col] = current_player
        buttons[row][col].config(text=current_player)
        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_game()
        elif all(board[r][c] != "" for r in range(3) for c in range(3)):
            messagebox.showinfo("Game Over", "It's a tie!")
            reset_game()
        else:
            switch_player()

# Function to switch players
def switch_player():
    global current_player
    current_player = "O" if current_player == "X" else "X"

# Function to check if there's a winner 
def check_winner():
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] != "":
            return True
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != "":
            return True
    if board[0][0] == board[1][1] == board[2][2] != "":
        return True
    if board[0][2] == board[1][1] == board[2][0] != "":
        return True
    return False

# Function to reset the game
def reset_game():
    global board, current_player
    board = [["" for _ in range(3)] for _ in range(3)]
    current_player = "X"
    for row in range(3):
        for col in range(3):
            buttons[row][col].config(text="")

# Set up the main window
root = tk.Tk()
root.title("Tic-Tac-Toe")

# Initialize the board and current player
board = [["" for _ in range(3)] for _ in range(3)]
current_player = "X"

# Create buttons for the Tic-Tac-Toe grid
buttons = [[None for _ in range(3)] for _ in range(3)]
for row in range(3):
    for col in range(3):
        buttons[row][col] = tk.Button(root, text="", font=("Arial", 40), width=5, height=2,
                                      command=lambda row=row, col=col: button_click(row, col))
        buttons[row][col].grid(row=row, column=col, padx=20, pady=20)

# Create a reset button
reset_button = tk.Button(root, text="Reset Game!", font=("Arial", 14), command=reset_game)
reset_button.grid(row=3, column=0, columnspan=3, pady=20)

# Start the Tkinter event loop 
root.mainloop()

