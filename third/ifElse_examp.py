if 5> 3: 
    print("5 is greater than 3")

if 5> 20: 
    print("5 is greateer than 10 ")
else: 
    print("5 is not greater ")

age = 20 
if age < 18: 
    print("You are a minor")
elif age ==18: 
    print("You just became a adult")
else: 
    print("You are an adult")

#Nested if-else statement 
# marks = int(input("Enter your marks: "))
marks = 72

if marks >= 75:
    print("Distinction")

elif marks >= 60: 
    print("First Class ")
    if marks > 70: 
        print("Your score is above 70!!")
    else: 
        print("Between 60 and 70")
else: 
    print("Didnot achieve first class")