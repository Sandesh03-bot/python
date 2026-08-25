questions = [
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4],
    ["Which language was used to create fb","python","fernch","javascript","php", 4]]

levels = [1000,2000,3000,4000,5000,6000,7000,8000,9000,10000,11000,12000,13000,14000,15000,16000,17000,18000,19000,20000]

for i in range(0,len(questions)):
    question = questions[i]
    print(f"Question for Rs.{levels[i]}")
    print(f"a. {question[1]}        b.{question[2]}")
    print(f"c. {question[3]}       d.{question[4]}")
    reply = int(input ("Enter your answer (1-4): "))
    if(reply == question[-1]):
        print(f"correct answer! You have won Rs.{levels[i]}")
        if(i == 4):
            money = 10000
        elif(i == 9):
            money = 15000
        elif(1 == 14):
            money = 20000
    else:
        print("wrong answer!")
        break
    
# print(f"You have won Rs.{money}")