try:
    grade = int(input("Enter your grade: "))
    if grade < 50:
        print("You failed.")
    elif 50 <= grade < 60: 
        print("You passed with a D grade.")
    elif 60 <= grade < 70:
        print("You passed with a C grade.")
    elif 70 <= grade < 80: 
        print("You passed with a B grade.")
    elif 80 <= grade < 90:
        print("You passed with an A grade.")
    elif 90 <= grade <= 100:
        print("You passed with an A+ grade.")
    else:
        print("Invalid grade entered. Please enter a grade between 0 and 100.")
    
except ValueError:
    print("Please enter a valid integer for grade.")