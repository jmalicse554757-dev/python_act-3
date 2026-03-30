

num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
else:
    print("Negative or zero")



def greet(name, message="Hello"):
    return f"{message}, {name}!"

print(greet("welcome")) 
print(greet(name="USER", message="Good morning")) 


def add_numbers(*args):
    return sum(args)

print("Sum:", add_numbers(1, 2, 3, 4))



square = lambda x: x * x
print("Square:", square(5))



x = 10  # global variable

def test():
    x = 5  # local variable
    print("Local:", x)

test()
print("Global:", x)