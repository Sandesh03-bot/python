try:
        a = int(input("Enter a numper:"))
        for i in range(1,11):
                print(f"{int(a)} X {i} = {int(a)*i} ")
except Exception as e:
    print("sorry!")