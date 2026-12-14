#Python Decorators
    # a function that modifies or extends -> behaviour of another function ->without changing its original code

def my_decorator(fx):
    def wrapper():
        print("Function started")
        fx()
        print("Function End")
    return wrapper

@my_decorator
def greet():
    print("Hello I am komal")

greet()


# Function started
# Hello I am komal
# Function End