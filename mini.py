<!-- Feature login added -->
import tkinter as tk
import random

# Initialize scores
user_score = 0
computer_score = 0

choices = ["Rock", "Paper", "Scissors"]

# Function to play game
def play(user_choice):
    global user_score, computer_score
    
    computer_choice = random.choice(choices)
    
    result = ""
    
    if user_choice == computer_choice:
        result = "It's a Draw!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
        user_score += 1
    else:
        result = "Computer Wins! 😢"
        computer_score += 1

    # Update labels
    result_label.config(text=f"Computer chose: {computer_choice}\n{result}")
    score_label.config(text=f"You: {user_score}  |  Computer: {computer_score}")

# Create window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x400")

# Title
title_label = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Result label
result_label = tk.Label(root, text="Choose an option", font=("Arial", 12))
result_label.pack(pady=20)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack()

tk.Button(button_frame, text="Rock", width=10, command=lambda: play("Rock")).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Paper", width=10, command=lambda: play("Paper")).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("Scissors")).grid(row=0, column=2, padx=5)

# Score label
score_label = tk.Label(root, text="You: 0  |  Computer: 0", font=("Arial", 12, "bold"))
score_label.pack(pady=20)

# Run app
root.mainloop()
