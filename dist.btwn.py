import math

# Input coordinates of first point
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))

# Input coordinates of second point
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

# Calculate Euclidean distance
distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# Display result
print ("Distance between the two points:", distance)
print("Distance between the two points:", round(distance, 2))