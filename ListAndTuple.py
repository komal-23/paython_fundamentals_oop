list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
x = 299
isFound = False
for n in list:
    if(n == x):
        isFound = True
        break
    
if(isFound):
    print(x,"found")
else:
    print(x,"not found")
#299 not found

# Find index of an element in a tuple using for loop
tuple = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
index = 0
x= 25
for n in tuple:
    if(n == x):
        print(x,"found at index", index) #25 found at index 4
    index+=1