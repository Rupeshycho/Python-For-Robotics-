name = "Rupesh "
message = "Hello World!"

print(name)
print(message)

first_name = "Rupesh"
last_name = "Kumar"
print("Full Name: ", first_name + " "+ last_name)


fname= input("Enter your first name: ")
lname= input("Enter your last name: ")
print(f'Hello , {fname}! Welcome back to the lobby. Proud to have a {lname} in the house.')

name = "python"
print(len(name))

print(name *3)

print(name[3:6]) #hon 

text = "Hello world python "
result = text.split()
print(result )


data = "10 2 30 40"
numbers = data.split()
print(numbers )


text = "  Hello world   hrllo  hood  "
print("split: ", text.split()) 
print("strip removes white spaces. :",text.strip())

text = "         Hello       "
print(text.lstrip())
print(text.rstrip())
