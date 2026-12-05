class Student:
    total = 0
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def getAverage(self):
        data = self.marks
        for i in data:
            self.total += int(i)
        return self.total/3

s1 = Student("komal",[90,89,98])

print("Average score is",s1.getAverage()) 