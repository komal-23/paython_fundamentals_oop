#print number 1 to 100 using while

n = 1
while n<=100:
    print(n)
    n +=1 

#Print number 100 to 1 using while
n = 100
while n>=1:
    print(n)
    n -=1 

# Print table of 11 using while loop
tableFor = 11
i=1
while i<=10:
    print(i*tableFor) 
    i+=1


#Print square of 1 to 10 using while loop
l1=[]
i=1
while i<=10:
    l1.append(i**2) 
    i+=1

print(l1) #[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# Print Number exists or not in list using while loop
i=0
searchValue = 4
isFind = False
l1 = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100) # Tuple
while i <len(l1)-1:
    if(l1[i] == searchValue):
        isFind = True
        break
    i+=1

if isFind:
    print('Find')
else:
    print('Not find')  