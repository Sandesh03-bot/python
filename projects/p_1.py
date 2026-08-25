# Simple Calculator----->

operator = input("Enter operator (+, -, *, /): ")
num_1 = int(input("Enter your number: "))
num_2 = int(input("Enter your another number: "))


def add(num_1, num_2):
    return num_1 + num_2
def subtract(num_1, num_2):
    return num_1 - num_2    
def multiply(num_1, num_2):
    return num_1 * num_2
def divide(num_1, num_2):
    if num_2 == 0:
        return "Cannot divide by zero"
    return num_1 / num_2

if operator in ['+']:
    result = add(num_1, num_2)
elif operator in ['-']:
    result = subtract(num_1, num_2)
elif operator in ['*']:
    result = multiply(num_1, num_2)
elif operator in ['/']:
    result = divide(num_1, num_2)
else:
    result = "Invalid operator"
    
print("The result of", num_1 ,operator, num_2, "is:", result)