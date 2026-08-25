# Program to add two numbers in python---->

# a = int(input("Enter a number : "))
# b = int(input("Enter another number : "))

# print("The sum of given two number is ", a + b)

#python program to show hello world---->
# print("Hello world")

#python program to find square root---->

# a = int(input("Enter a number : "))
# print("The square root of the given number is ", a**0.5)

#python program to find square root using math module ---->
# import math
# a = int(input("Enter a number : "))
# print("The square root of the given number is ", math.sqrt(a))

# a = int(input("Enter the year: "))

# if a%400 == 0 or (a%4 == 0 and a%100 != 0):
#     print(a, "is a leap year")
# else:
#     print(a, "is not a leap year")

# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))
# c = int(input("Enter one more number: "))

# if a>b and a>c:
#     print(a, "is the greatest number")
# elif b>a and b>c:
#     print(b, "is the greatest number")
# else:
#     print(c, "is the greatest number")

# a = int(input("Enter a number: "))
# for i in range(2,a):
#     if a%i == 0:
#         print(a, "is not a prime number")
#         break
#     else:
#         print(a, "is a prime number")
#         break

# name = "nabin" #variable
# class Person:  #class attribute
#     name = 'nabin'
#     #instance method
#     def speak(self):
#         return 'speakinng......'
    
# p = Person()#instance object
# print(p.speak())

# Create a validate_user() function, using some helper validation functions to verify user input.

# The function should take in the parameters: name, email, and password.
# The function should call each of the helper validation functions (validate_name(), validate_email(), and validate_password()).
# If any check fails, raise a ValueError with a descriptive error message about the failing validation.
# If all checks pass, return True.
# Now that you've validated that all the user details are correct, you want to allow users to register to the app. Create a register_user() function to handle the registration logic.

# The function should take in the parameters: name, email, and password.
# Inside, it should call validate_user() to ensure that the user input is valid.
# If validate_user() raises a ValueError, register_user() should catch the exception and return False.
# Otherwise, it should create and return a dictionary with the keys: name, email, and password.

# from python_functions import validate_name, validate_email, validate_password, top_level_domains   

