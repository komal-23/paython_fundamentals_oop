def my_decorator(fx,*args, **kwargs):
    def wrapper(*args, **kwargs):
        print("Function started")
        fx(*args, **kwargs)
        print("Function End\n")
    return wrapper

@my_decorator
def add(a,b):
    print(f"Addition of {a} & {b} = {(a + b)}")

@my_decorator
def sub(a,b):
    print(f"Substraction of {a} & {b} = {(a - b)}")

@my_decorator
def multi(a,b):
    print(f"Multiplication of {a} & {b} = {(a * b)}")
    
add(12,12)
sub(12,12)
multi(12,12)