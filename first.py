print("Hello World")

length= 22
width = 12
area = length*width
print('The area of the Rectangle: ',area,"cm2")
'''
this is the multiline commnents 
this is used for showing unlimited number of senteces with break
'''

# Rules for naming a variables 
valid_variable = 10
_private = 4 
print(_private+valid_variable)

a = 1
b=2
c=3
a,b,c = 1,2,3
print('a+b+c:',a+b+c)
complex_num = a +3j
print('complex num: ',complex_num+area)

numbers = [1,2,3] #LIst 
coordinates= (2,3)  #Tuple 
unique_values = {1,2,3} #Set 
person = {'name': 'rupesh', 'age': 30} #Dictionary 

# Literals 
single_line =  'Hello '
MUlti_line = '''
Hello , I am Rupesh,  
I wanna Succeed one day . 
I just wanna earn 2 lakhs per month by 2029 
'''
print(MUlti_line)

data = None 
print(data)

A = 10
A = "Hello "

# Type Conersion 
# to convert data from one type to another and vice-versa

x = 10 #Integer 
y = float(x)
print(float(x)+10.90)
print(y)

a = '19' #string 
print(int(a))   #Int
y=int(a) 
print("The sum to int a: ", y+100)

#Explicit Type Conversion 
pi = 3.15
z = str(pi)
print("Type conversion to string: ",z)
print(type(z))

a1= 0 
b1= bool(a1)
print(b1)
print(type(b1))


c1=int(pi)
print(c1)



#BAsic Input and Output 
'''
Syntax: print(*objects, sep =' ' , end = ' ')
    . Objects: one or more items to be printed 
    . sep: Strings inserted between objects. Default is a space 
    . end: String appended after the last object: Default is a newline 
'''

#Basic Output 
print("python, world!")

#Multiple objects 
print("Name: ", "Rupesh", "Age:", 30)

#custom separator 
print("Rupesh" , "is", "the ", "boss", sep="\t" )
print("Rupesh" , "is", "the ", "boss", sep="\n" )
print("Rupesh" , "is", "the ", "boss", sep="\\" )
print("Rupesh" , "is", "the ", "boss", sep="\"" )
print("Rupesh" , "is", "the ", "boss", sep="\'" )

#custom END character
print("Hello", end =',')
print("World!")

#Escape Characters 
'''
\n Newline 
\t Tab 
\\ Backlash 
\' Single Quote
\" Double Quote

'''

#1. Using f-strings (Reccommended in python 3.6):

name = " john "
age = 25

print(f'The name is: {name} and He is {age} years old. ')

# format method: {} Empty curly brackets and  .format(var1,var2)Sequences
name1= "Rupesh"
name2= "AI Engineer"
print("Hello, I am {} \nAnd I wanne be {}.".format(name1,name2))

print("Hello, I am {} \nAnd I wanne be {}.".format(name2,name1))