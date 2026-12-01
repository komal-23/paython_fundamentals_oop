#print all odd numbers from 1-20
numbers = range(1, 21);

for i in numbers:
    if i%2 == 1:
        print(i);

#print table of 57
print('---------------------');
print('print table of 57');
numbers = range(1,11);

for i in numbers:
    print("57 * " + str(i)+" = "+str(57*i));



#print all multiple of 3 from 1 to 50 and skip 15
print('---------------------');
print('all multiple of 3 from 1 to 50 and skip 15');
numbers = range(1,51)

for i in numbers:
    if i == 15:
        continue
    if i%3 == 0: 
        print(i)


# take two integers a and b as input
# find and print the first number between 1 and 1000 that is divisible by both numbers

a = int(input("Enter 1st number:"))
b = int(input("Enter 2nd number:"))

numbers = range(1,1001)

for i in numbers:
    if (i%a == 0) and (i%b == 0):
        print(i)
        break