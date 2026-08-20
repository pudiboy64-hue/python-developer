# class Employee:
#     def __init__(self,name,salary):
#         self.name =name
#         self.salary=salary
#     @classmethod    
#     def show(trunx,string):
#         return trunx(string.split("-")[0],int(string.split("-")[1]))    
# a1 = Employee("fahad",2300)
# print(a1.name)        
# print(a1.salary)
# string = "harry-2300"
# a2 = Employee.show(string)
# print(a2.name)
# print(a2.salary)
# START

#     // 1. Setup the initial factory blueprint
#     CLASS ToyFactory:
#         SHARED global_color = "Blue" // This belongs to the whole factory, not one toy

#         // The Class Method (The Inspector)
#         CLASS_METHOD change_factory_color(new_color):
#             SET global_color = new_color

#         // The Blueprint for making a single toy
#         CONSTRUCTOR create_toy(toy_name):
#             SET my_name = toy_name
#             SET my_color = global_color // Takes whatever color the factory is currently using


#     // 2. Run the practical simulation
#     CREATE toy_1 USING create_toy("Action Figure")
#     PRINT toy_1 name self.color and toy_1 color 
#     // Output: "Action Figure is Blue"

#     // Use the Class Method to change the factory setting
#     RUN change_factory_color("Red")

#     CREATE toy_2 USING create_toy("Race Car")
#     PRINT toy_2 name and toy_2 color 
#     // Output: "Race Car is Red"

#     // Checking the first toy (it stays blue because it was already made)
#     PRINT toy_1 name and toy_1 color 
#     // Output: "Action Figure is Blue"

# END
class toyfactory:
    global_color="blue"
    @classmethod 
    def change(trunc,new_color):
        trunc.global_color=new_color
       
    def __init__(self,toy_name):
        self.toy_name=toy_name
        self.my_color=toyfactory.global_color
toy1=toyfactory("action Figure")
print(toy1.toy_name," is ",toy1.my_color)  
toy1.change("red")
toy2=toyfactory("race car")
print(toy2.toy_name,"is",toy2.my_color)     
print(toy1.toy_name," is ",toy1.my_color)
