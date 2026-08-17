age = input("Enter your age: ")
print(age )
print(type(age))
age= int(age)
print(type(age))

# split() -> splits the data from whitespace

x,y = input("Enter the two numbers separated by space :  ").split()
print(f'Age 1: {x}, Age 2: {y}')
x = int(x)
y =int(y)
print("sum: ", x+y )


#Operators And expressions 
num1,num2=input("Enter the numbers: ").split()
num1 = int(num1)
num2 = int(num2)
floor_division = num1// num2 
print("Floor division: ", floor_division)

modulus   = num1 % num2
print("The Modulus :", modulus)

#logical operators 
# and -> T  t = T T = T  
# or -> T F T    
# not (10>5) - F 

condition1 = True
condition2 = False

#demonstrating logical operators 
print("Condition1 : ", condition1)
print("Condition2: ", condition2)


#logical AND
result_and = condition1 and condition2
print("Logical AND ( conditional1 and conditional2): ", result_and)

#logical OR 
result_or = condition1 or condition2 
print("Logical  OR (conditional1 or conditional2 ):", result_or) 

#Logical NOT
result_not_conditional1 = not condition1
result_not_conditional2 = not condition2
print("Logical NOT (not condition1): ", result_not_conditional1)
print("Logical NOT (not condition2): ", result_not_conditional2)
