name = input("Enter robot name: ")
print("Robot name is: ", name)

distance = int(input("Enter distance to travel in meters: "))
if distance < 10:
    print("Obstacles detected, cannot travel. ")
else: 
    print("Traveling distance: ", distance, " meters.")
    