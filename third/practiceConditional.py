'''
EX1: 
A machine requires regular lubrication if it operates continuously for more than 8 hours a day. 
Write a program that takes the operating hours of the machine as input and checks if it requires lubricants.
'''

operating_hours = float(input("Enter the number of hours the machine operates daily: "))

#checks if the machine requires lubrication
if operating_hours >8: 
    print("Needs regular lubrications")

else: 
    print("Does Not require lubrication. ")



'''
Ex2: 
A mechanical part is considered "safe" for use if its stress level is less than or equal to 200 Mpa. 
Write a program that takes the stress value as input and outputs whether the part is "safe" or "unsafe". 
'''

stress_level = float(input("Enter the stress value of the mechanical part (in MPa): "))

if stress_level <= 200: 
    print("Mechanical Part is SAFE")
else: 
    print("The mechanical part is UNSAFE for use. ")


'''
EX3: 
A cooling system operates at different efficiency levels based on the ambient temperature: 
    . Below 20 deg C : "High Efficiency" 
    . Between 20 deg C and 40 deg C: "Moderate Efficiency" 
    . Above 40 deg C: "Low Efficiency" 
WAP that takes the ambient temperature as input and outputs the system's efficiency level.
'''

ambient_temperature = float(input("Enter the ambient temperature: "))


if ambient_temperature < 20: 
    print(" The cooling system is operating at High Efficiency. ")
elif 20 <= ambient_temperature <=40: 
    print("The cooling system is operating at Moderate Efficiency. ")
else: 
    print("The cooling system is operating at Low Efficiency")

'''
EX4:
In a mechanical assembly, a bolt is  categorized based on its diameter: 
   . If the diameter is greater than 10mm: check if it's a  "high-strength bolt" (tensile strength >= 800MPa) or "Standard bolt." 
   . If the diameter is less than or equal to 10mm: check if it's a "Precision bolt" (tolerance <= 0.01mm ) or "general-purpose bolt. "
'''

diameter = float(input("Enter bolt diameter (mm): "))

if diameter > 10:
    tensile_strength = float(input("Enter tensile strength (MPa): "))

    if tensile_strength >= 800:
        print("The bolt is a High-strength bolt.")
    else:
        print("The bolt is a Standard bolt.")

else:
    tolerance = float(input("Enter tolerance (mm): "))

    if tolerance <= 0.01:
        print("The bolt is a Precision bolt.")
    else:
        print("The bolt is a General-purpose bolt.")