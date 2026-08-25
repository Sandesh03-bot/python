qno = [
    "1. What number comes next in the series: 2, 4, 8, 16, ...?",
    "2. If you rearrange the letters 'CIFAIPC,' you would have the name of: City, Animal, Ocean, River",
    "3. Which one of the five is least like the other: Dog, Mouse, Lion, Snake, Elephant",
    "4. If you have three apples and you take away two, how many do you have?",
    "5. What is the missing number in the sequence: 1, 3, 6, 10, __?",
    "6. Which word does not belong with the others? Inch, Kilogram, Centimeter, Yard",
    "7. If a train leaves the station at 3 PM traveling at 60 mph, what time will it arrive at a station 180 miles away?",
    "8. What is the next letter in the series: A, C, E, G, ...?",
    "9. If you multiply this number by 2, you get 16. What is the number?",
    "10. Which of the following is the odd one out? Red, Blue, Green, Carrot"
]

answer = [
    "32",
    "ocean",
    "snake",
    "1",
    "15",
    "kilogram",
    "6pm",
    "i",
    "8",
    "carrot"
]

prize = [1000,5000,10000,50000,100000,500000,1000000,5000000,10000000,70000000]
i = 0
total_win = 0

while True:
    while i < len(qno):
        qno_ans = input(qno[i] + "\n" + "your answer is :").casefold()
        if qno_ans == answer[i].casefold():
            total_win += prize[i]
            print("You are correct! \nYou won: ", prize[i])
            i +=1
        else:
            print("❌nope you are incorrect!\n You lost the Game")
            print("Your toatal amount is: ", total_win)
            play_again = input("Do you want to play again? (Yes/No) : ").casefold()
            
            if play_again == "yes":
                continue
            else:
                print("Nice Game!\n Play again next time")
                break
            
            