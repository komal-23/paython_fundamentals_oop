# 1st way Write to a file
f = open('practice.txt', 'w')

f.write('Hi everyone')
f.write('\nWe are learning File I/O')
f.write('\nusing java')
f.write('\nI like programming in java')
f.close()

# 2nd way Write to a file using with statement
with open('practice1.txt','w') as f:
    f.write('Hi everyone\nWe are learning File I/O\nusing java\nI like programming in java')
    f.close()

# Replace word in a file
with open('practice1.txt','r') as f:
    data = f.read()
    
new_data = data.replace('java','Python')

with open('practice1.txt','w') as f:
    f.write(new_data)
    f.close()

#check if a word exists in the file
def check_word_exist():
    with open("practice1.txt","r") as f:
        data = f.read()
        word = "learningq"
        if(data.find(word) != -1):
            print("Word found")
        else:
            print("Word not found")

check_word_exist()