with open("practice4.txt", "r") as file:
    print(file.read(5))
    print(file.tell())


with open("practice4.txt", "r") as file:
    print(file.readline())
    print(file.tell())

with open("practice4.txt", "r") as file:
    print(file.readlines())
    print(file.tell())

# Hi ev
# 5
# Hi everyone

# 13
# ['Hi everyone\n', 'We are learning File I/O\n', 'using java\n', 'I like programming in java\n', 'Hi everyone1\n', 'We are learning File I/O1\n', 'using java1\n', 'I like programming in java1']
# 160