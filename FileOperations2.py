# with open("practice.txt",'r') as f:
#     f.write('Hi everyone\nWe are learning File I/O\nusing java\nI like programming in java')
#     f.close()


def check_word_line():      
    word = 'learning'
    data = True
    line_no = 1
    with open("practice1.txt",'r') as f:
        while data:
            data = f.readline()
            if(word in data):
                return line_no
            line_no+=1
    return -1

print(check_word_line())