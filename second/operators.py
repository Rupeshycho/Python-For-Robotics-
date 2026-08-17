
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

# comparison (RELATIOONAL ) operators
num1 = 10
num2 = 20
print("num1: ", num1)
print("num2: ", num2)

#Equality operator
print("Equality operator (num1 == num2): ", num1 == num2)

#Not equal to operator
print("Not equal to operator (num1 != num2): ", num1 != num2)

#Greater than operator
print("Greater than operator (num1 > num2): ", num1 > num2)

#Less than operator
print("Less than operator (num1 < num2): ", num1 < num2)

#Greater than or equal to operator
print("Greater than or equal to operator (num1 >= num2): ", num1 >= num2)

#Less than or equal to operator
print("Less than or equal to operator (num1 <= num2): ", num1 <= num2)

#identity operators
print("Identity operator (num1 is num2): ", num1 is num2)
print("Identity operator (num1 is not num2): ", num1 is not num2)
print("Identity operator (num1 is num1): ", num1 is num1)
print("Identity operator (num2 is num2): ", num2 is num2)



