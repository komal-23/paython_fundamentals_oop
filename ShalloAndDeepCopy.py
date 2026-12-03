import copy
print("\n---------------- Shallow copy ---------------\n")
a = [1, 2, 3,["Test","Komal"]]

shallow = copy.copy(a) 
print(shallow)
a[3][0] = '1'
print(a)
print(shallow)

# [1, 2, 3, ['Test', 'Komal']]
# [1, 2, 3, ['1', 'Komal']]
# [1, 2, 3, ['1', 'Komal']]

print("\n------------------ Deep copy ----------------\n")
b = [1, 2, 3,["Test","Komal"]]
deepCopty = copy.deepcopy(b)
print(deepCopty)
b[3][0] = '1'
print(b)
print(deepCopty)

# [1, 2, 3, ['Test', 'Komal']]
# [1, 2, 3, ['1', 'Komal']]
# [1, 2, 3, ['Test', 'Komal']]