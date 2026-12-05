import random
import string

def three_char():
    return "".join(random.choices(string.ascii_lowercase, k=3))

def encoded_fun(str1):
    encoded_string = []
    for word in str1:
        if len(word) <= 3:
            encoded_string.append(word[::-1])
        else:
            encoded_string.append(three_char() + word.[1:] + word[0] + three_char())
    return " ".join(encoded_string)

def decoded_fun(str1):
    decoded_string = []
    for word in str1.split(""):
        if len(word) <= 3:
           decoded_string.append(word[::-1])
        else:
            decoded_string.append(word[-4] + word[3,-4])
           
        decoded_string.append(word)
    return " ".join(decoded_string)

str1 = input("Enter message to encode:\n")

encoded_string_new = encoded_fun(str1)
print("Encoded String: ", encoded_string_new)

original_string = decoded_fun(encoded_string_new)
print("Original Message: ", original_string)