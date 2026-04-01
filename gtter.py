class Car:
    def __init__(self, model, color):
        self.model = model  # instance attribute
        self.color = color  # instance attribute
    
    def start(self):
        print(f"The {self.color} {self.model} is starting.")

# Creating two instances of Car
my_car1 = Car("Tesla", "Red")  # Instance 1
my_car2 = Car("BMW", "Blue")   # Instance 2

# Each instance has its own unique attributes
print(my_car1.model)  # Output: Tesla
print(my_car2.model)  # Output: BMW

# Each instance can call the same method, but behave based on its own attributes
my_car1.start()  # Output: The Red Tesla is starting.
my_car2.start()  # Output: The Blue BMW is starting.


