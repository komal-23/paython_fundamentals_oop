#List Operations
l1 = [2,3,4,2,3,4]

print(l1[2:4])
print(l1)

l1.append(5)
print(l1)

l1.sort()
print(l1)

l1.sort(reverse=True)
print(l1)


# List of strings
l1 = ['apple','bat','age','ball']

l1.reverse() # ['ball', 'age', 'bat', 'apple']
print(l1)

l1.sort() 
print(l1) # ['age', 'apple', 'ball', 'bat']

l1.sort(reverse=True)
print(l1) # ['bat', 'ball', 'apple', 'age']

l1.reverse() 
print(l1) # ['age', 'apple', 'ball', 'bat'] last operation is reverse so it will reverse the list again to original order


l1.insert(3, 'Komal') # insert 'Komal' at index 3
print(l1) # ['age', 'apple', 'ball', 'Komal', 'bat']

l1.remove('Komal')
print(l1) #['age', 'apple', 'ball', 'bat'] remove 1st occurrence of 'Komal' from list

l1.pop(2)
print(l1) #['age', 'apple', 'bat'] remove element at index 2 from list

list = ['1','A','C','0', 'A','B','A','A','-1','D','B']  # ['-1', '0', '1', 'A', 'A', 'A', 'A', 'B', 'B', 'C', 'D']
list.sort()
print(list)