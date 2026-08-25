# This program checks the age of a person and categorizes them into different age groups.----->


# a = int(input("enter your age: "))
# if a < 18:
#     print("You are a minor.")
# elif a < 65:
#     print("You are an adult.")
# elif a < 100:
#     print("You are a senior citizen.")
# else:
#     print("You are an alien.")


# This program checks if a person can buy an item based on their budget.----->


# price = int(input("Enter the price of the item: "))
# budget = 200
# if price < budget:
#     print("You can buy the item.")
# elif price == budget:
#     print("You can buy the item, but it will use up your entire budget.")
# else:
#     print("You cannot buy the item, it exceeds your budget.")
# print("Your budget is:", budget - price if price <= budget  else  print("it is out of budget so u can't buy it"))


#alternative code for the budget check----->


# price = int(input("Enter the price of the item: "))
# budget = 200
# if price < budget:
#     print("You can buy the item.")
#     remaining_budget = budget - price
#     print("Your remaining budget is:",remaining_budget)
# elif price == budget:
#     print("You can buy the item, but it will use up your entire budget.")
#     print("Your remaining budget is: 0")
# else:
#     print("You cannot buy the item, it exceeds your budget.")
#     print("It is out of budget, so you can't buy it.")


# This program checks the current time and greets the user accordingly.----->


# from datetime import datetime
# timestamp = datetime.now().strftime("%H:%M:%S")
# print("Current timestamp:" ,timestamp)

# if timestamp < "12:00:00":
#     print("Good morning!")
# elif timestamp < "18:00:00":
#     print("Good afternoon!")
# else:
#     print("Good evening!") 


# This program gives budget advice based on the user's input and also checks if the input is a valid integer.----->


# try:
#     price = int(input("Enter the price of the item: "))
#     budget = 200

#     match price:
#      case _ if price < budget:
#         print("You can buy the item.")
#         remaining_budget = budget - price
#         print("Your remaining budget is:", remaining_budget)
#      case _ if price == budget:
#         print("You can buy the item, but it will use up your entire budget.")
#         print("Your remaining budget is: 0")
#      case _ if price > budget:
#         print("You cannot buy the item, it exceeds your budget.")
#         print("It is out of budget, so you can't buy it.")
#      case _:
#         print("Invalid input.")
# except ValueError:
#     print("Please enter a valid integer for the price.")


# This program checks the salary of a person based on their name. If the name is found in the database, it displays the salary; otherwise, it shows a not found message.----->


# data = {"Ram": 1000, "Shyam": 2000, "Hari": 3000}
# salary = (input("Enter your name: "))
# if salary in data:
#     print(f"Your salary is: {data[salary]}")
# else:
#     print("Name not found in the database.")

# name = input("Enter your name: ")

# def greeting():
#     return"Hello, welcome to the program! "

# result = greeting() + name
# print(result)

# greeting = greeting()
# print(greeting)

# This program defines a function to calculate the sum of two numbers and prints the result.----->

# def a_2_N(a,b):  
    # result = (a + b)
    # return result

# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))

# print("The sum of the two numbers is:", a_2_N(a, b)) 
                                                            
#alternative code for the function a_2_N----->

# def a_2_N(a,b):  
    # result = (a + b)
    # print("The sum of the two numbers is:", result)

# a_2_N(a = int(input("enter first numeber")) , b = int(input("enter second number")))

# This program defines a function to convert Celsius to Fahrenheit with return.----->

# def celcius_to_fahrenheit(celsius):
#     fahrenheit = (celsius * 9/5) + 32
#     return fahrenheit
    
# temp_f = celcius_to_fahrenheit(int(input("Enter temperature in Celsius: ")))
# print(temp_f, type(temp_f))

# This program defines a function to convert Celsius to Fahrenheit with print.----->

# def celcius_to_fahrenheit(celsius):
#     fahrenheit = (celsius * 9/5) + 32
#     print(fahrenheit)
    
# temp_f2 = celcius_to_fahrenheit(int(input("Enter temperature in Celsius: ")))
# print(temp_f2, type(temp_f2))


