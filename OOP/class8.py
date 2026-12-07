# We will create a simple class to represent a "car" and demonstrate the basic principle of OOP

class Car:
    # Constructor to initialize the car's attributes 
    
    def __init__(self, make, model, year):
        self.make = make # brand of the car
        self.model = model # Model of the car
        self.year = year # Year of manufacture

# Method to start the car
    def display_info (self):
        return f"{self.year} {self.make} {self.model}"

# Method to start the car
    def start_engine(self):
        return f"The engine of the {self.make} {self.model} is now running"

# Creating instaces of CAR class (objects)
car1 = Car("Toyota", "Camry", 2022)
car2 = Car("Benz" ,"AMG", 2024) 

#Display car engines
print(car1.display_info())
print(car2.display_info())

# Starting car engines
print(car1.start_engine())
print(car2.start_engine())