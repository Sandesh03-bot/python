# 1. Python program to check whether the given number is even or not.


#By using if-else statement

try:
    user = int(input("Enter a number: "))

    if user%2 == 0:
        print("Even")
    else:
        print("Odd")
    
except ValueError:
    print("Please enter a valid integer.")    
    
#By using function and if-else statement both

try:
    user = int(input("Enter a number: "))

    def check():
        if user%2 == 0:
            print("Even")
        else:
            print("Odd")
        
    check()

except ValueError:
    print("Please enter a valid integer.")


# 2. Python program to convert the temperature in degree centigrade to Fahrenheit

# user = int(input("Enter the temperature in degree centigrade: "))
# def formu():
#     return (user * 9/5) + 32

# print("The temperature in Fahrenheit is: ", formu())