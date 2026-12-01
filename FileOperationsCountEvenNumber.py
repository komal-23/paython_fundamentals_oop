# with open("practice.txt",'r') as f:
#     f.write('Hi everyone\nWe are learning File I/O\nusing java\nI like programming in java')
#     f.close()


def count_even_numbers():      
    with open("practiceEvenNumbers.txt", 'r') as f:
        count = 0
        list = f.read().split(',')
        for i in list:
            i = int(i)
            if(i % 2 == 0):
                count +=1
        return count
print(count_even_numbers())