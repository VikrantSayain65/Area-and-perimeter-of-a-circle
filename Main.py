class Circle: 
    def __init__(self, radius):
        self.radius = radius
pi = (3.14159)
d = int(input("Please input the diameter: "))
radius = d/2
Area = pi * radius ** 2
print("This is the Area: ",Area)
Perimeter = pi * d
print("This is the Perimeter: ",Perimeter)