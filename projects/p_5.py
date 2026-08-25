fruit_Name = ["apple", "banana", "orange", "grape", "kiwi", "strawberry","mango","peach","pineapple","watermelon","blueberry"]
try:
    fruit = input("Enter a fruit: ")
    color = input("Enter the color of the fruit: ").casefold()

    if fruit.casefold() in fruit_Name:
        if color == "red":
            print("the fruit is unripe")
        elif color == "green":
            print("the fruit is ripe")
        elif color == "yellow":
            print("the fruit is unripe")
        else:
            print("the fruit is of an unknown color")

except ValueError as e:
    print(f"Error: {e}")














# if fruit == "apple":
#     if color == "red":
#         print("This is an unripe apple.")
#     elif color == "green":
#         print("This is a ripe apple.")
#     else:
#         print("This is an apple of an unknown color.")

# if fruit == "banana":
#     if color == "yellow":
#         print("This is a ripe banana.")
#     elif color == "green":
#         print("This is an unripe banana.")
#     else:
#         print("This is a banana of an unknown color.")

# if fruit == "orange":
#     if color == "orange":
#         print("This is a ripe orange.")
#     elif color == "green":
#         print("This is an unripe orange.")
#     else:
#         print("This is an orange of an unknown color.")
        
# if fruit == "grape":
#     if color == "purple":
#         print("This is a ripe grape.")
#     elif color == "green":
#         print("This is an unripe grape.")
#     else:
#         print("This is a grape of an unknown color.")
        
# if fruit == "kiwi":
#     if color == "brown":
#         print("This is a ripe kiwi.")
#     elif color == "green":
#         print("This is an unripe kiwi.")
#     else:
#         print("This is a kiwi of an unknown color.")
        
# if fruit == "strawberry":
#     if color == "red":
#         print("This is a ripe strawberry.")
#     elif color == "green":
#         print("This is an unripe strawberry.")
#     else:
#         print("This is a strawberry of an unknown color.")
        
