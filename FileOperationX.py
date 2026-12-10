with open("practice41.txt", "x+") as file:
    file.write("Hello Python")

    file.seek(0)
    print(file.read())

    file.seek(0)
    print(file.readline())

    file.seek(0)
    print(file.readlines())

  

# Hello Python
# Hello Python
# ['Hello Python']