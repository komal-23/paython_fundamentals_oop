#print_sum using recursion
def sum(n):
    if(n==1):
        return 1
    else:
        return n + sum(n-1)

print(sum(5))

#print list using recursion

def print_list(list, index = 0):
    if(len(list) == index):
        return 
    else:
        print(list[index])
        print_list(list, index+1)

list = ['1','2','3','4']

print_list(list)
