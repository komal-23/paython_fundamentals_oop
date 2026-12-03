x = int(input("Enter a number: "))

match x:
    case 0:
        print(x)
    case 1:
        print(x)
    case _ if x > 10:
        print(x, "is greater than 10")
    case _ if x % 2 == 0:
        print(x, "is even number")
    case _:
        print("Default case")