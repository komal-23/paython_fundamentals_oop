# Find the grade of student based on marks
marks = int(input('enter student marks:'))

if(marks >= 90):
    print("You got A grade")
elif(90 > marks and marks >= 80):
    print("You got B grade")
if(80 > marks and marks >= 70):
    print("You got C grade")
if(70 > marks):
    print("You got D grade")
