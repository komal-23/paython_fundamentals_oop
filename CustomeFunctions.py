
# Custom Functions
cities = ["Mumbai","Pune","Chennai","Delhi"]
girlNames = ["Komal","Kishori","Manisha","Vandana","Sonal","Vinaya"]

def print_len(list):
    print(len(list))

print_len(cities)
print_len(girlNames)

def print_string(list):
    for item in list:
        print(item, end= " ")
    print()

print_string(cities)
print_string(girlNames)

def factorial(n):
    fact = 1
    i=1
    while i <= n:
        fact *= i
        i +=1

    print("!",n," = ",fact)

factorial(3)
factorial(5)
factorial(10)


def converter(usd):
    inr_val = usd*95
    print(usd," USD = ", inr_val,"INR")

converter(1)
converter(50)
converter(10)

