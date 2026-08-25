#<13 child teen(13-19) 20-59 adult 60+old
age = int(input("Enter your age: "))
if age < 13:
    print("You are a child.")
elif 13 <= age < 20:
    print("You are a teen.")
elif 20 <= age < 60:
    print("You are an adult.")
elif age >= 60:
    print("You are old.")
else:
    print("Invalid age entered.")