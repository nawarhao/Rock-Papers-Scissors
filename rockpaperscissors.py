import tkinter as tk
import random

# Function to play the game
def play(user_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(text=f"Your Choice: {user_choice}\nComputer Choice: {computer_choice}\n\n{result}")

# Create main window
root = tk.Tk()
root.geometry("400x400")
root.title("Length Converter App")

# Instructions Label
label = tk.Label(root, text="Choose Rock, Paper, or Scissors", font=("Arial", 14))
label.pack(pady=20)

# Buttons for user choices
btn_rock = tk.Button(root, text="Rock", width=15, command=lambda: play("Rock"))
btn_rock.pack(pady=5)

btn_paper = tk.Button(root, text="Paper", width=15, command=lambda: play("Paper"))
btn_paper.pack(pady=5)

btn_scissors = tk.Button(root, text="Scissors", width=15, command=lambda: play("Scissors"))
btn_scissors.pack(pady=5)

# Label for result
result_label = tk.Label(root, text="", font=("Arial", 12), fg="blue")
result_label.pack(pady=30)

# Run Tkinter loop
root.mainloop()
