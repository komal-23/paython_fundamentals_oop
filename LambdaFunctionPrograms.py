# Addition of two number
addition = lambda a, b: a+b
print(addition(10, 20))


#double every number From list
doubleNumber = list(map(lambda x:x*2, numbers))
print(doubleNumber)


# Increase every employee's salary by 10%.
salaries = [20000, 30000, 40000, 50000]
increseSal = list(map(lambda x : x + (x*10/100),salaries))
print(increseSal)


# evenNumbers
numbers = [2,3,1,4,6,5]
evenNumbers = list(filter( lambda x:x%2 == 0, numbers))
print(evenNumbers)


# Get employees whose salary is greater than ₹30,000

