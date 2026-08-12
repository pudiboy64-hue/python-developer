class Employee:
    def __init__(self,name,salary):
        self.name =name
        self.salary=salary
    @classmethod    
    def show(trunx,string):
        return trunx(string.split("-")[0],int(string.split("-")[1]))    
a1 = Employee("fahad",2300)
print(a1.name)        
print(a1.salary)
string = "harry-2300"
a2 = Employee.show(string)
print(a2.name)
print(a2.salary)