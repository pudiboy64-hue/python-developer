# class Empoolyee:
#     def __init__(self,name,id):
#         self.name =name
#         self.id =id
#     def show(self):
#         print(f"the employee is {self.id} name is  {self.name}")   
# class programmer(Empoolyee):
#     def showdetails(self):
#      print("this is a pyhton program followw s that example of coding")
# e1 = Empoolyee("fahad",2)
# e1.show() 
# e2 = programmer("fahad",3)
# e2.showdetails() 
# e2.show()      
# CLASS User:
#     INITIALIZE WITH username, email
    
#     METHOD login():
#         PRINT username + " has successfully logged in"

# CLASS Admin INHERITS User:
#     INITIALIZE WITH username, email, access_level:
#         CALL Parent INITIALIZE WITH username, email
#         SET self.access_level = access_level
        
#     METHOD delete_user(target_user):
#         PRINT "Admin deleted user: " + target_user
# class user:
#     def __init__(self,input_username,input_email):
#         self._username=input_username
#         self._email=input_email
#     def login(self):
#         print(self._username +" has succesfully logged in")
# class admin(user):
#     def __init__(self, input_username, input_email,access_level):
#         super().__init__(input_username, input_email)            
#         self.access_level=access_level
#     def delete_user(self,target_user)    
#         print("admin deleted user" +target_user)
# CLASS Payment:
#     INITIALIZE WITH amount
    
#     METHOD process():
#         RAISE ERROR "Must be implemented by specific payment types"

# CLASS CreditCardPayment INHERITS Payment:
#     INITIALIZE WITH amount, card_number:
#         CALL Parent INITIALIZE WITH amount
#         SET self.card_number = card_number
        
#     METHOD process():
#         PRINT "Charged $" + amount + " to card ending in " + last_four_digits(card_number)

# CLASS CryptoPayment INHERITS Payment:
#     INITIALIZE WITH amount, wallet_address:
#         CALL Parent INITIALIZE WITH amount
#         SET self.wallet_address = wallet_address
        
#     METHOD process():
#         PRINT "Sent $" + amount + " to wallet address " + wallet_address
# class payment:
#     def __init__(self,amount):
#         self.balance=amount
#     def process(self):
#         print("Error must be implemented by specific payment tyhpes")
# class creditcardpayment(payment):
#     def __init__(self, amount,card_amount):
#         super().__init__(amount)          
#         self.card_number=card_amount
#     def process(self):
#         print("charged $ "+ str(self.balance) + "to card ending in " +str(self.card_number))     
# class cryptopayment(payment):
#     def __init__(self, amount,wallet_address):
#             super().__init__(amount)
#             self.wallet_address=wallet_address
#     def process(self):
#          print("sent $ "+str(self.amount)+"to wallet address"+str(self.wallet_address))        
# CLASS Employee:
#     INITIALIZE WITH name, employee_id
    
#     METHOD get_info():
#         RETURN "ID: " + employee_id + ", Name: " + name

# CLASS Manager INHERITS Employee:
#     INITIALIZE WITH name, employee_id, department:
#         CALL Parent INITIALIZE WITH name, employee_id
#         SET self.department = department
        
#     METHOD get_info():
#         SET basic_info = CALL Parent get_info()
#         RETURN basic_info + ", Department: " + department

# CLASS Director INHERITS Manager:
#     INITIALIZE WITH name, employee_id, department, stock_options:
#         CALL Parent INITIALIZE WITH name, employee_id, department
#         SET self.stock_options = stock_options
        
#     METHOD approve_budget():
#         PRINT name + " approved the budget for " + department

class employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def get_info(self):
        return "ID: " +self.id+", Name:"+self.name
        
        pass
    pass
class manager(employee):
    def __init__(self, name, id,department):
        super().__init__(name, id)
        self.department=department
    def get_info(self):
        basic_info=super().get_info()
        return basic_info +" ,deparment" +self.department    
    pass
class director(manager):
    def __init__(self, name, id, department,stock_options):
        super().__init__(name, id, department)
        self.stock_options=stock_options
    def approve_budget(self):
        print(self.name +"approved the budget for "+self.department)
    pass