#function to find the greater number----->


# def first(a , b):
#     if a > b:
#         print("A is greater than B")
#     else:
#         print("B is greater than A")
        
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# first(a, b)


# Function to find the mean of two numbers----->


# def first(a, b):
#     mean = (a + b) / 2
#     return mean

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# output = first(a, b)
# print(output)

#practicing function

# def calc_sum(a, b):
#     sum = a+b
#     print(sum)
#     return sum

# calc_sum(10, 20)
# calc_sum(100, 200)
# calc_sum(1000, 2000)

#function with no parameter

# def blank():
#     print("This is a blank function")

# print_hello = blank()
# print(print_hello)

#use of return statement in function

# def func1(a,b):
#     c = a + b
#     return c
    
# output = func1(20, 20)
# print(output)

# another = output + 100
# print(another)

#by defult parameter value

# def cal_sum(a=2,b=3):
#     sum = a + b
#     print(sum)
#     return sum

# cal_sum()

#practicing function with list

# cities = ["kathmandu", "pokhara", "bhaktapur"]
# heros = ["superman", "batman", "spiderman"]


# def print_list(list):
#     print(list)
    
# print_list(cities)

# with open("code/demo.txt", "r") as f:
#     data = f.read()
#     print(data)
    
# with open("code/demo.txt", "w") as f:
#     f.write("This is a new line added to the file.\n")

# import os

# os.remove("code/demo.txt")

# with open("code/demo.txt", "w") as f:
#     f.write("Hi everyone we are learn file i/o\n")

# ex = {
#     "name": "Sandesh",
#     "age": 16,
#     "city": "Bhairahawa",
#     "learning": "Python",
#     "is understanding": True,
#     "chapters": ["data types", "variables","String and conditional statement","List and tuples","dictionary and sets","loops", "functions", "file i/o","oops"],
# }

# print(ex["name"])

# ex["name"] = "sanadesh ghimire"

# print(ex["name"])

# print(ex["chapters"])

# ex["chapters"] = ["new ho kei xaina"]

# print(ex["chapters"])

# class Student:
#     name = "Sandesh Ghimire"
#     def __init__(self, fullname):
#         self.name = fullname
#         print("adding a student")

# s1 = Student()


# class Car:
#     color = "red"
#     brand = "Toyota"
    
# car1 = Car()
# print(car1.color)
# print(car1.brand)


# tup = (1,2,3)
# print(type(tup),tup)

# lis = [1,2,3]
# print(type(lis),lis)
