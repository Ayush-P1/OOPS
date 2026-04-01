# class shape:
#     def area(self):
#         pass

# class rectangle:
#     def __init__(self, length, breadth):
#         self.lenght=length
#         self.breadth= breadth
#     def area(shape):
#         return self.area*self.breadth
    
# class circle:
#     def __init__(self,radius):
#          self.radius=radius
#     def area(shape):
#         return 3.14* self.radius* self.radius
    
# recc= rectangle(10,20)
# cirr= circle(5)

# print(rectangle.area())
# print(circle.area())

class Shape:
    def area(self):
        pass  # Placeholder method

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius * self.radius

# Create objects
rect = Rectangle(4, 3)
circle = Circle(5)

# Calculate areas
print("Rectangle area:", rect.area())
print("Circle area:", circle.area())