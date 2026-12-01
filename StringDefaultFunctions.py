#String Operations
str = "I am a good boy. I love to play football. I am a good student. I am a good friend."
print(len(str)) # 82
print(str.count("$")) # 0

print(str.upper()) # I AM A GOOD BOY. I LOVE TO PLAY FOOTBALL. I AM A GOOD STUDENT. I AM A GOOD FRIEND.
print(str.lower()) # i am a good boy. i love to play football. i am a good student. i am a good friend.
print(str.replace('o', 'a')) # I am a gaad bay. I lave ta play faatball. I am a gaad student. I am a gaad friend.
print(str.split('.')) # ['I am a good boy', ' I love to play football', ' I am a good student', ' I am a good friend', '']
print(str.find('good')) # 7