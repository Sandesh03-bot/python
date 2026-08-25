# steps:
#     open file
#     perform operation(read/write)
#     close file

# syntax:
    # file = open('filename', 'mode')
# write mode(w): create new file if doesn't exist
# file = open('file1.txt', 'w')
    # create new file if doesn't exist
    # Deletes old content if already exists
    
# file = open('data.txt', 'w')
# file.write('Hello refreshing')
# file.close()

# read mode(r)
#     reads content from file
#     file must exists
# try:
#     file = open('file.txt', 'r')
#     content = file.read()
#     print(content)
#     file.close()
# except FileNotFoundError:
#     print('File not found')

# append mode(a)
#     add data at the end of the file
#     doesn't overwrite existing content

# file = open('data.txt', 'a')
# file.write('\nWelcome to file handling')
# file.close()

# read+erite(r+)
#     file must exist
#     can read and write

# file = open('data.txt', 'r+')
# file.write('\nAdding new line')
# content = file.read()
# print(content)

# write+read(w+)
#     delete old data
#     can write and read

# file = open('data.txt', 'w+')
# file.write('new world')
# file.seek(0)
# content = file.read()
# print(content)
# file.close()

# append + read(a+)
#     create new file if doesn't exist
#     initial pointer at the end of the file
#     add data at the end of the file

# file = open('data.txt', 'a+')
# file.write('\nAppending new line')
# file.seek(0)
# content = file.read()
# print(content)

# with open('data.txt', 'r') as file:
#     content = file.read()
#     print(content)
    
# with open('data.txt', 'a') as file:
#     file.write('\nAppending new line using with statement')

#-----> Saving user input to a file
try:
    name = input('Enter your name: ')
    age = input('Enter your age: ')
    
    with open('user.txt', 'a') as file:
        file.write(f'name:{name}, age:{age}\n')
        print('User information saved successfully.')
except ValueError as e:
    print(f'An error occurred: {e}')