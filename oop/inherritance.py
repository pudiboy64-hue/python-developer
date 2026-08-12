class Empoolyee:
    def __init__(self,name,id):
        self.name =name
        self.id =id
    def show(self):
        print(f"the employee is {self.id} name is  {self.name}")   
class programmer(Empoolyee):
    def showdetails(self):
     print("this is a pyhton program followw s that example of coding")
e1 = Empoolyee("fahad",2)
e1.show() 
e2 = programmer("fahad",3)
e2.showdetails() 
e2.show()      
