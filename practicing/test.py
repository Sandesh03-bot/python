# example 1

# user = int(input("Enter a number: "))
# if user%2 == 0:
#     print("Even")
# else:
#     print("Odd")
    
    
# example 2    

# user = int(input("Enter the temperature: "))

# def fun():
#     return (user - 32) * 5/9

# print(f"The temperature in Celsius is {fun()}°C")

# Example 3

# side_a = int(input("Enter the length of side a: "))
# side_b = int(input("Enter the length of side b: "))
# side_c = int(input("Enter the length of side c: "))

# def half():
#     return (side_a + side_b + side_c) / 2

# def area():
#     s = half()
#     return (s * (s - side_a) * (s - side_b) * (s - side_c)) ** 0.5

# print(f"The area of the triangle is {area()}")

# Example 4

# try:
#     count = int(input("Enter how many numbers avg wanted: "))

#     i = 0
#     total = 0

#     def avg():
#         return total/count

#     for i in range(count):
#         if i<count:
#             num = int(input("Enter the number :"))
#             i += 1
#             total += num
        
#     print(f"The avg of the given numbers is {avg()}")
    
# except ValueError:
#     print("Please enter a valid integer for the count and numbers.")

# Example 5

# print("Multiply the given numbers")
# print("Enter the total number of inputs you want to multiply")
# try:
#     num = int(input("Enter the total number: "))

#     i = 0
#     total = 1


#     for i in range(num):
#         if i<num:
#             ask = int(input("Enter the number: "))
#             i += 1
#         total *= ask
            
#     print(f"The product of the given numbers is {total}")
            
# except ValueError:
#     print("Please enter a valid integer for the count and numbers.")

# Example 6

# rad = int(input("Enter the radius of the circle: "))

# def cir():
#     return 2 * 3.14 * rad
# def area():
#     return 3.14 * rad ** 2

# print(f"The circumference of the circle is {cir()} units")
# print(f"The area of the circle is {area()} square units")

# Example 7

# num = int(input("Enter a number: "))

# def check():
#     return num%5 == 0
# if check():
#     print(f"{num} is divisible by 5")
# else:
#     print(f"{num} is not divisible by 5")

# Example 8

# num = int(input("Enter a number: "))

# def check():
#     return num%5 == 0 and num%7 == 0
# if check():
#     print(f"{num} is divisible by 5 as well as 7")
    
# else:
#     print(f"{num} is not divisible by 5 as well as 7")

#Example 9

# a = int(input("Enter a number: "))

# def sq():
#     return a*a

# ans = sq()
# print(f"The square of {a} is {sq()}")

# Example 10

# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))

# def num(a , b):
#     return a+b

# ans = num(a , b)
# print(f"The sum of {a} and {b} is {num(a , b)}")

# Example 11

# ans = input("Enter your name: ")

# def greet(ans = "sir"):
#     return(f"Hello {ans}")

# ans = greet()
# print(ans)

# Example 12

# cube = lambda x , y ,z: x * y * z

# print(cube(2 , 3 ,4))

class Car:
    def __init__(self, brand , model):
        self.brand = brand
        self.model = model
    
my_car = Car("Toyota", "Corolla")
print(my_car)