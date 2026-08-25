# # class myclass:
# #     def __init__(self,value):
# #         self._value = value
# #     def show(self):
# #         print(f"the value is {self._value}")  
# #     @property
# #     def ten_value(self):
# #         return 10*self._value
# #     @ten_value.setter
# #     def ten_value(self,new_value):
# #        self._value = new_value/10
# # obj = myclass(10)   
# # obj.ten_value = 67
# # print(obj.ten_value)       
# # obj.show()


# # CLASS UserProfile:

# #     // CONSTRUCTOR: Runs when a new profile is created
# #     CONSTRUCTOR(input_first, input_last, input_username, input_age):
# #         SET internal_first_name = input_first
# #         SET internal_last_name = input_last
        
# #         // Use the setters below to apply safety rules immediately
# #         CALL SET_username(input_username)
# #         CALL SET_age(input_age)


# #     // 🛡️ SETTER: Validates and cleans the age before saving
# #     METHOD SET_age(new_age):
# #         IF new_age IS LESS THAN 0 THEN:
# #             PRINT "Error: Age cannot be negative!"
# #             EXIT METHOD
# #         ELSE:
# #             SET internal_age = new_age
# #         ENDIF


# #     // 🔄 SETTER: Standardizes username format automatically
# #     METHOD SET_username(new_username):
# #         // Automatically convert to lowercase to avoid duplicate confusion
# #         SET internal_username = CONVERT_TO_LOWERCASE(new_username)


# #     // ⚙️ GETTER: Dynamically creates a value on the fly
# #     METHOD GET_full_name():
# #         // Combines first and last name automatically when requested
# #         RETURN internal_first_name + " " + internal_last_name


# # // ==========================================
# # // HOW IT WORKS IN PRACTICE (EXECUTION)
# # // ==========================================

# # // 1. Creating a user profile
# # CREATE user1 AS NEW UserProfile("John", "Doe", "JohnDoe99", 25)

# # // 2. Testing the Data Transformation Setter
# # PRINT user1.internal_username  // Output: "johndoe99" (Notice it was forced to lowercase)

# # // 3. Testing the Dynamic Getter
# # PRINT user1.GET_full_name()    // Output: "John Doe"

# # // 4. Testing the Validation Setter (Safe Mode)
# # CALL user1.SET_age(-5)         // Output: "Error: Age cannot be negative!"
# # PRINT user1.internal_age       // Output: 25 (The original age was preserved safely)




# class userpofile:
#     def __init__(self,input_first,input_last,input_username,input_age):
#         self.input_name=input_first
#         self.input_last=input_last
#         self.age=input_age
#         self.username=input_username
#     @property
#     def age(self):
#      return self._age
#     @age.setter
#     def age(self,new_age):
#            if new_age <0:
#               print("error : age cannot be negative")
#            else:
#               self._age=new_age
#     @property
#     def username(self):
#        return self._username
   
#     @username.setter
#     def username(self,new_name):
#        self._username=new_name
#     @property
#     def full_name(self):
#        return self.input_name+" "+self.input_last
# user1=userpofile("john","joe","johnjoe99",25)
# print(user1.username)
# print(user1.full_name)
# user1.set_age=-5
# print(user1.age)           
       
    
#         CLASS BankAccount:
    
#     // Hidden private variable
#     HIDDEN balance = 0

#     // Constructor to set up the account
#     CONSTRUCTOR(starting_money):
#         CALL SET_BALANCE(starting_money)

#     // GETTER: Simply lets the outside world see the balance
#     METHOD GET_BALANCE():
#         RETURN balance

#     // SETTER: Guards the balance and checks for errors
#     METHOD SET_BALANCE(new_amount):
#         IF new_amount IS LESS THAN 0 THEN:
#             PRINT "Error: You cannot have a negative balance!"
#         ELSE:
#             balance = new_amount
#             PRINT "Success: Balance updated."

# // --- TESTING THE LOGIC ---

# CREATE account1 WITH starting_money = 100

# // Using the Getter
# PRINT CALL account1.GET_BALANCE()   // Output: 100

# // Trying to set a bad value using the Setter
# CALL account1.SET_BALANCE(-50)      // Output: Error: You cannot have a negative balance!

# // Checking the balance again to prove it didn't change
# PRINT CALL account1.GET_BALANCE()   // Output: 100


class bankaccount:
    balance=0
    def __init__(self,start_money):
        self.balance=start_money
        @property
        def balance(self):
            return self._balance
        @balance.setter
        def balance(self,new_amount):
            if new_amount <0:
                "Error : you cannot having negative balance"
            else:
                self._balance=new_amount
                print("sucess: balnce checkk")

acc1=bankaccount(100)
print(acc1.balance)
acc1.balance=-50
print(acc1.balance)
 