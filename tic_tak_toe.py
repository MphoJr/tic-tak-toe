import tkinter as tk
from tkinter import messagebox

# Game state
current_player = "X"
board = [""] * 9

def check_winner():
    combos = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]
    for a, b, c in combos:
        if board[a] == board[b] == board[c] != "":
            return board[a]
    if "" not in board:
        return "Tie"
    return None

def button_click(index):
    global current_player
    if board[index] == "":
        board[index] = current_player
        buttons[index].config(text=current_player, disabledforeground="black")
        buttons[index].config(state="disabled")
        winner = check_winner()
        if winner:
            if winner == "Tie":
                messagebox.showinfo("Game Over", "It's a tie!")
            else:
                messagebox.showinfo("Game Over", f"Player {winner} wins!")
            reset_game()
        else:
            current_player = "O" if current_player == "X" else "X"
            status_label.config(text=f"Player {current_player}'s turn")

def reset_game():
    global board, current_player
    board = [""] * 9
    current_player = "X"
    for btn in buttons:
        btn.config(text="", state="normal")
    status_label.config(text="Player X's turn")

# Main window
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("300x350")

status_label = tk.Label(root, text="Player X's turn", font=("Arial", 14))
status_label.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = []
for i in range(9):
    btn = tk.Button(frame, text="", width=8, height=3, font=("Arial", 14),
                    command=lambda i=i: button_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

reset_btn = tk.Button(root, text="Reset Game", command=reset_game, font=("Arial", 12))
reset_btn.pack(pady=10)

root.mainloop()
