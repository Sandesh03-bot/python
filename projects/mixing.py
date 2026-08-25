from tkinter import *

# Quiz data
qno = [
    "What number comes next in the series: 2, 4, 8, 16, ...?",
    "If you rearrange the letters 'CIFAIPC', you would have the name of: City, Animal, Ocean, River",
    "Which one of the five is least like the other: Dog, Mouse, Lion, Snake, Elephant",
    "If you have three apples and you take away two, how many do you have?",
    "What is the missing number in the sequence: 1, 3, 6, 10, __?",
    "Which word does not belong with the others? Inch, Kilogram, Centimeter, Yard",
    "If a train leaves the station at 3 PM traveling at 60 mph, what time will it arrive at a station 180 miles away?",
    "What is the next letter in the series: A, C, E, G, __?",
    "If you multiply this number by 2, you get 16. What is the number?",
    "Which of the following is the odd one out? Red, Blue, Green, Carrot"
]

answer = ["32", "Ocean", "Snake", "1", "15", "Kilogram", "6pm", "I", "8", "Carrot"]
prize = [1000, 5000, 10000, 50000, 100000, 500000, 1000000, 5000000, 10000000, 7000000]

# Game state
current_q = 0
total_winnings = 0

# GUI setup
root = Tk()
root.title("Quiz Game Show")
root.geometry("600x400")

question_label = Label(root, text="", wraplength=500, font=("Arial", 14))
question_label.pack(pady=20)

entry = Entry(root, font=("Arial", 14))
entry.pack()

feedback_label = Label(root, text="", font=("Arial", 12))
feedback_label.pack(pady=10)

prize_label = Label(root, text="Total Winnings: ₹0", font=("Arial", 12))
prize_label.pack(pady=10)

def show_question():
    if current_q < len(qno):
        question_label.config(text=f"Q{current_q+1}: {qno[current_q]}")
        entry.delete(0, END)
        feedback_label.config(text="")
    else:
        question_label.config(text="🎉 Congratulations! You've completed the quiz.")
        entry.pack_forget()
        submit_btn.pack_forget()
        feedback_label.config(text=f"Your total winnings: ₹{total_winnings}")
        replay_btn.pack()

def check_answer():
    global current_q, total_winnings
    user_ans = entry.get().strip()
    if user_ans.lower() == answer[current_q].lower():
        total_winnings += prize[current_q]
        feedback_label.config(text=f"✅ Correct! You won ₹{prize[current_q]}")
        prize_label.config(text=f"Total Winnings: ₹{total_winnings}")
        current_q += 1
        root.after(1500, show_question)
    else:
        feedback_label.config(text=f"❌ Wrong answer. Game Over.")
        entry.pack_forget()
        submit_btn.pack_forget()
        replay_btn.pack()

def replay_game():
    global current_q, total_winnings
    current_q = 0
    total_winnings = 0
    prize_label.config(text="Total Winnings: ₹0")
    entry.pack()
    submit_btn.pack()
    replay_btn.pack_forget()
    show_question()

submit_btn = Button(root, text="Submit", command=check_answer, font=("Arial", 12))
submit_btn.pack(pady=10)

replay_btn = Button(root, text="Play Again", command=replay_game, font=("Arial", 12))

show_question()
root.mainloop()