#program to check if a list is palindrom or not

list = [1,2,3,2,1,1,2,3,2,1]
reverseList = list.copy()
list.reverse()
if(list == reverseList):
    print('List is palindrom')
else:
    print('List is not palindrom')