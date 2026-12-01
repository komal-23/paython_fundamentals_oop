class Employee:
    def __init__(self,role,dept,sal):
        self.role = role
        self.dept = dept
        self.sal = sal

    def showDetails(self):
        print(self.role,self.dept,self.sal)


class Engineer(Employee):
    def __init__(self, name, age, role,dept,sal):
        super().__init__(role,dept,sal)
        self.name = name
        self.age = age

    def showDetails(self):
        super().showDetails()
        print(self.name,self.age)

e = Engineer('komal', 23,'Developer','IT',23000)
e.showDetails()