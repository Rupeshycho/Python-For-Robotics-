#Fixed variables

x = 10
y = 10
z = [1,2,3]
w = [1,2,3]

#Demonstrating the identity operators 
print("Value of x: ", x)  #10
print("Value of y: ", y) #10
print("Value of z: ", z) # [1, 2, 3]
print("Value of w: ", w) #[1, 2, 3]


# 'is' operator checks if two variables point to the same object in memory 
print("\nIs x the same object as y? (x is y):", x is y)  #True 
print("Is z the same object as w? (z is w): ", z is w)   #False

# 'is not' operator checks if two variables point to different objects in memory
print("Is z not the same object as w? (z is not w): ", z is not w ) #True
print("Is x not the same object as y? (x is not y): ", x is not y)  #False


def apply(func, value):
    return func(value)
def square(x):
    return x**2

result = apply(square , 4)
print(result)


def outer(x):
    def inner(y): 
        return x + y
    return inner

add_five = outer(5)
result = add_five(10)
print(result)  # Output: 15