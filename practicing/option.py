def load_questions(file_name):
    questions = []
    with open(file_name, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            q, opts, ans = line.split("|")
            options = opts.split(";")
            answer = int(ans)
            questions.append((q, options, answer))
    return questions

questions = load_questions("./practicing/question.txt")

score = 0
points_per_question = 10
loss_per_question = 5

for i, (q, options, answer) in enumerate(questions, 1):
    print(f"\nQ{i}. {q}")
    for j, opt in enumerate(options):
        print(f"  {j+1}. {opt}")
    try:
        user_ans = int(input("Your answer (1-4): ")) - 1
        if user_ans == answer:
            print("Correct!")
            score += points_per_question
        else:
            print("Wrong!")
            score -= loss_per_question
        print(f"Your current score is {score}")
    except ValueError:
        print("Invalid input! No points")

print(f"\nYour final score: {score} points")
if score == len(questions) * points_per_question:
    print("Excellent! You got all answers correct!")
elif score >= (len(questions) * points_per_question) * 0.7:
    print("Great job! You know a lot about Nepal’s zoos and temples.")
elif score >= (len(questions) * points_per_question) * 0.4:
    print("Not bad, but you can learn more!")
else:
    print("Keep studying! Nepal’s heritage is fascinating.")