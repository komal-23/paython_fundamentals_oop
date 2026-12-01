number = int(input('Enter Number to calculate sum :'))
i=1
sum = 0
while i <= number:
    sum += i
    i+=1

print("Total sum", sum)

factorial = 1
for index in range(1,number+1):
    factorial *=index
    index +=1

print("Factorial of", str(number),"is",str(factorial) )