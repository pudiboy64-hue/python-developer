# class company:
#     companyname ="apply.inc"
#     noofvompany =0
#     def __init__(self,name):
#         self.name =name
#         self.raiseamount = 0.02
#         company.noofvompany +=1
#     def show(self):
#         print(f"the employee name is {self.name} foloow {self.noofvompany} his raise is{self.raiseamount} by follow {self.companyname}")    
# a1 = company("fahad")
# a1.raiseamount = 0.03
# a1.companyname = "dell.inc"
# print(company.companyname)
# a1.show()
# a2 =company("rohan")        
# a2.show()
# CLASS Car:
#     // Shared class data
#     SHARED total_cars_built = 0

#     CONSTRUCTOR(car_color):
#         INSTANCE color = car_color
#         INSTANCE speed = 0
#         total_cars_built = total_cars_built + 1

#     // 1. INSTANCE METHOD
#     // It directly changes this specific car's unique speed.
#     METHOD accelerate():
#         INSTANCE speed = INSTANCE speed + 10
#         PRINT "This specific " + INSTANCE color + " car is going " + INSTANCE speed

#     // 2. CLASS METHOD
#     // It works with factory-level data. It doesn't know about individual car colors.
#     DECORATOR @CLASS_METHOD
#     METHOD check_factory_output(CLASS_CONTEXT):
#         PRINT "Total cars rolled off the assembly line: " + CLASS_CONTEXT.total_cars_built

#     // 3. STATIC METHOD
#     // A pure utility helper. It doesn't touch the car's color OR the factory counter.
#     DECORATOR @STATIC_METHOD
#     METHOD convert_km_to_miles(km_value):
#         RETURN km_value * 0.62
class Car:
    total_cars_built=0
    def __init__(self,car_color):
        self.color=car_color
        self.speed=0
        Car.total_cars_built+=1
    def accelerate(self):
        self.speed+=10
        print(f"this specific  {self.color}  car is going {self.speed}")
    @classmethod
    def check_factory_output(cls):
        print(f"total cars rolled off the assembky: {cls.total_cars_built}")
    @staticmethod
    def convert_km_to_miles(km_value):
        return km_value*0.62    


car1 = Car("Red")
car2 = Car("Blue")

# Test instance method
car1.accelerate()  # Output: This specific Red car is going 10 mph.

# Test class method (Correctly tracks '2' cars now!)
Car.check_factory_output()  # Output: Total cars rolled off the assembly line: 2

# Test static method
miles = Car.convert_km_to_miles(100)
print(miles)  # Output: 62.0

