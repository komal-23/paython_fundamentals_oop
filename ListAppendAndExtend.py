
print("\n------------------ Append ----------------\n")
movie1 = input('Enter 1st movie:')
movie2 = input('Enter 2nd movie:')
movie3 = input('Enter 3rd movie:')

list = []
list.append(movie1)
list.append(movie2)
list.append(movie3)
print(list)


movies = []
movies.append(input('Enter 1st movie:'))
movies.append(input('Enter 2nd movie:'))
movies.append(input('Enter 3rd movie:'))
print(movies)

# Enter 1st movie:lucy
# Enter 2nd movie:heer
# Enter 3rd movie:jannza
# ['lucy', 'heer', 'jannza']


# Appending a list to another list
numbers = [10, 20, 30]
numbers.append([40, 50])
print(numbers) # [10, 20, 30, [40, 50]]

a = [2,'a',23,2]
a.append(['w','a'])
a.append(('w','a'))
a.append({'w' :"test",'a':"sdds"})
a.append({'w','a'})
print(a) # [2, 'a', 23, 2, ['w', 'a'], ('w', 'a'), {'w': 'test', 'a': 'sdds'}, {'w', 'a'}]

print("\n------------------ Extend ----------------\n")

a = [2,'a',23,2]
a.extend(['w','a'])
a.extend(('w','a'))
a.extend({'w' :"test",'a':"sdds"})
a.extend({'w','a'})
print(a) #[2, 'a', 23, 2, 'w', 'a', 'w', 'a', 'w', 'a', 'w', 'a']


numbers = [10, 20, 30]
numbers.extend([40, 50])
print(numbers) #[10, 20, 30, 40, 50]
