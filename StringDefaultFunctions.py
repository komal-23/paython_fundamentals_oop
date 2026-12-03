#String Operations
strNew = "I am a good girl. I love to play football. I am a good student. I am a good friend. "
print(len(strNew)) # 82
print(strNew.count("$")) # 0
print(strNew.count('I')) # 4
print(strNew.count('i')) # 1
print(strNew.rtrim()) # I am a good girl. I love to play football. I am a good student. I am a good friend.
print(strNew.upper()) # I AM A GOOD GIRL. I LOVE TO PLAY FOOTBALL. I AM A GOOD STUDENT. I AM A GOOD FRIEND.
print(strNew.lower()) # i am a good girl. i love to play football. i am a good student. i am a good friend.
print(strNew.replace('o', 'a')) # I am a gaad girl. I lave ta play faatball. I am a gaad student. I am a gaad friend.
print(strNew.split('.')) # ['I am a good girl', ' I love to play football', ' I am a good student', ' I am a good friend', '']
print(strNew.find('good')) # 7
print(strNew.endswith('friend.')) # True
print(strNew.startswith('I am')) # True

print(strNew.isspace()) # False
spaceStr = "      "
print(spaceStr.isspace()) # True


print(strNew.isprintable()) # True
isPrint = "I am a Developer.\nI am a good girl."
print(isPrint.isprintable()) # False due to \n character


print(isPrint.islower()) # False
lowerStr = "i am a good girl."
print(lowerStr.islower()) # True

isAlpha = "Developer"
print(isAlpha.isalpha()) # True - should only contain A-Z and a-z characters

isAlpha = "Developer0"
print(isAlpha.isalpha()) # False - contains 0-9 characters

print(isAlpha.isalnum()) # True - should contains A-Z, a-z and 0-9 characters
isAlnum = "Developer1 ."
print(isAlnum.isalnum()) # False - contains special character


print(strNew.istitle()) # False - should contain first letter of each word in capital letter and rest in small letter
print(strNew.title()) # I Am A Good Girl. I Love To Play Football. I Am A Good Student. I Am A Good Friend. - first letter of each word in capital letter and rest in small letter
isTitle = "Welcome To Python"
print(isTitle.istitle()) # True - first letter of each word in capital letter and rest in small letter

print(isTitle.swapcase()) #wELCOME tO pYTHON - swaps the case of each letter in the string

