"""
A car rental system where we can available cars, rent a car, and return a car.

Car: ID, model, year, status (available/rented)
- Multiple cars of same models and years => unique ID
- Rent a car by ID
+ If not available => error message (car not available)
+ If already rented => error message (car already rented)
+ If available => change status to rented
- Track when returning using the status
- Return a car that is already returned => error message (car already returned)

Input:
- Car: ID, model, year, status (available/rented)
- Rent a car: ID (data type?)
- Return a car: ID (data type?)

Class Car:
- Attributes: ID, model, year, status
- Function: Update status of the car (available/rented)

Class CarRentalSystem:
- Attributes: List of cars => Should use dictionary
- Functions:
    - Rent a car by ID => change status to rented
    - Return a car by ID => change status to available
    - Display available cars: 3 options - all cars, by model, by year
"""

class Car:
    def __init__(self, car_id, model, year):
        self.car_id = car_id
        self.model = model
        self.year = year
        self.status = "available"  # status can be "available" or "rented"

    def update_status(self):
        if self.status == "available":
            self.status = "rented"
        else:
            self.status = "available"

class CarRentalSystem:
    def __init__(self):
        self.cars = [Car("1", "Toyota", 2020), Car("2", "Honda", 2019), Car("3", "Ford", 2021), Car("4", "Toyota", 2020)]

    def rent_car(self, car: Car):
        if car not in self.cars:
            return "This car is not in the system."
        if car.status == "rented":
            return "Error: Car is already rented."
        car.update_status()
        return f"Car {car.car_id} has been rented."

    def return_car(self, car: Car):
        if car not in self.cars:
            return "Error: This car does not exist."
        if car.status == "available":
            return "Error: Car is already returned."
        car.update_status()
        return f"Car {car.car_id} has been returned."

    def display_available_cars(self, model=None, year=None):
        # No parameter => display all available cars
        available_cars = [car for car in self.cars if car.status == "available"]
        if not available_cars:
            return "No cars available"
        if model:
            available_cars = [car for car in available_cars if car.model == model]
            if available_cars == []:
                return "No cars available for this model"
        if year:
            available_cars = [car for car in available_cars if car.year == year]
            if available_cars == []:
                return "No cars available for this year"
        for car in available_cars:
            return (f"Car ID: {car.car_id}, Model: {car.model}, Year: {car.year}, Status: {car.status}")
    
# Example usage:
rental_system = CarRentalSystem()
print(rental_system.display_available_cars())  # Display all available cars
# Expect: [Car("1", "Toyota", 2020), Car("2", "Honda", 2019), Car("3", "Ford", 2021), Car("4", "Toyota", 2020)]

car_to_rent = rental_system.cars[0]  # Car with ID "1"
print(rental_system.rent_car(car_to_rent))  # Rent car with ID "1"
# Expect: "Car 1 has been rented."
print(rental_system.rent_car(car_to_rent))  # Rent car with ID "1"
# Expect: "Error: Car is already rented."
car_to_rent_invalid = Car("5", "BMW", 2022)  # Car not in the system
print(rental_system.rent_car(car_to_rent_invalid)) 
# Expect: "This car is not in the system."


print(rental_system.display_available_cars())  # Display all available cars
# Expect: [Car("2", "Honda", 2019), Car("3", "Ford", 2021), Car("4", "Toyota", 2020)]
print(rental_system.return_car(car_to_rent))  # Return car with ID "1"
# Expect: "Car 1 has been returned."
print(rental_system.return_car(car_to_rent))  # Return car with ID "1" again
# Expect: "Error: Car is already returned."
print(rental_system.display_available_cars())  # Display available cars
# Expect: [Car("1", "Toyota", 2020), Car("2", "Honda", 2019), Car("3", "Ford", 2021), Car("4", "Toyota", 2020)]
print(rental_system.display_available_cars(model="Toyota"))  # Display available cars by model
# Expect: [Car("1", "Toyota", 2020), Car("4", "Toyota", 2020)]
print(rental_system.display_available_cars(year=2021))  # Display available cars by year
# Expect: [Car("3", "Ford", 2021)]




"""
ask if know about Python (explain in general english rather than code)
DATA TYPE!!!!
DISCUSS OUTPUT!!!!!!!!!!!!!!!!!!!!!!!!!!!
"""