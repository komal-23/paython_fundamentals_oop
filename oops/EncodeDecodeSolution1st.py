import random
import string

def three_char():
    return "".join(random.choices(string.ascii_lowercase, k=3))

def encoded_fun(str1):
    encoded_string = list()
    for s in str1:
        if len(s) <= 3:
            s = s[::-1]
        else:
            l = list(s)
            l.append(l.pop(0))
            s = three_char() + "".join(l) + three_char()
        encoded_string.append(s)
    return " ".join(encoded_string)

def decoded_fun(str1):
    decoded_string = list()
    str1 = str1.split(" ")
    str1 = list(str1)
    for s in str1:
        if len(s) <= 3:
            s = s[::-1]
        else:
            removed_ele = list(s)
            del removed_ele[0:3]
            del removed_ele[-3:]
            removed_ele.insert(0, removed_ele.pop(-1))
            s = "".join(removed_ele)
        decoded_string.append(s)
    return " ".join(decoded_string)

str1 = input("Enter message to encode:\n")
str1 = str1.split(" ")
str1 = list(str1)

encoded_string_new = encoded_fun(str1)
print("Encoded String: ", encoded_string_new)

original_string = decoded_fun(encoded_string_new)
print("Original Message: ", original_string)