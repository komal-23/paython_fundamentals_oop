# Variable-Length Arguments (*args) used when you don't know how many positional arguments will be passed.
def sum(*args): # args could be any name, but *args is a convention
    total=0
    for i in args:
        total +=i

    return total

print(sum(1,2,3))
print(sum(4,5,6,7))


# Enumerate function print index without creating new index variable
l1 = [23,34,45,56]
for i, m in enumerate(l1):
    print(i, m)