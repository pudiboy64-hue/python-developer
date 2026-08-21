# def greet(fx):
#     def show(*args,**kwargs):
#         print("welcome our guest")
#         fx(*args,**kwargs)
#         print("thank for using the lines")
#     return show
# @greet    
# def add(a,b):
#     print(a+b)
# @greet
# def world():
#     print("thank for using loi=ges")

# add(2,4)
# world()

# // 1. Define the security check decorator
# FUNCTION security_decorator(target_function)
#     FUNCTION wrapper()
#         IF user_is_logged_in IS TRUE THEN
#             START target_function() // Run the actual action
#         ELSE
#             PRINT "❌ Access Denied! Please log in first."
#         END IF
#     RETURN wrapper
# END FUNCTION

# // 2. Apply the decorator to practical actions
# @security_decorator
# FUNCTION view_bank_balance()
#     PRINT "💰 Your balance is $1,250."
# END FUNCTION

# @security_decorator
# FUNCTION transfer_money()
#     PRINT "💸 Money transferred successfully!"
# END FUNCTION

# // 3. Running the program
# user_is_logged_in = FALSE
# view_bank_balance() // Output: ❌ Access Denied! Please log in first.

# user_is_logged_in = TRUE
# view_bank_balance() // Output: 💰 Your balance is $1,250.
def security_decotary(target_function):
    def show():
        if user_is_loged is True:
            target_function()
        else:
            print("acees denied please log in first")  
    return show
@security_decotary
def view_bank_balance():
    print("your bank balance is 0000$")

@security_decotary
def transfer_money():
    print("your tranfer money to onther bank 0$ ")
user_is_loged=True
view_bank_balance()    
transfer_money()