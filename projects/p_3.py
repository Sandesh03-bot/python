# This script calculates the price based on age and day of the week

try:
    age = int(input("Enter your age: "))
    day = input("Enter the day of the week: ").strip().lower()
    price = 0
    
    
    if age < 13:
        price = 5
        print("your price is: ", price, "$")
        if day == "wednesday":
            price -= 2
            print("It's Wednesday, you get a discount! so, Your price is now: ", price, "$")
    elif 13 <= age < 18:
        price = 10
        print("Your price is: ", 10, "$")
        if day == "wednesday":
            price -= 2
            print("It's Wednesday, you get a discount! so, Your price is now: ", price, "$")
    elif age >= 18 :
        price = 15
        print("Your price is: ", 15, "$")
        if day == "wednesday":
            price -= 2
            print("It's Wednesday, you get a discount! so, Your price is now: ", price, "$")
    else:
        print("Invalid age entered.")

except ValueError:
    print("Please enter a valid integer for age.")