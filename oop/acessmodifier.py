# # bank barnch
# # ========================================================================
# # CONCEPTUAL MODEL: BankBranch
# # ========================================================================

# # SYSTEM DEFINITION BankBranch:
    
# #     [PUBLIC ZONE]
# #         - Lobby Chairs
# #         - Entrance Doors
# #         - Information Pamphlets
        
# #     [PROTECTED ZONE]
# #         - Employee Computer Desks
# #         - Internal Branch Documents
        
# #     [PRIVATE ZONE]
# #         - Heavy Steel Vault
# #         - Cash Reserves
# #         - Customer PIN Database

# # ------------------------------------------------------------------------
# # RULES OF ENGAGEMENT (How the outside world interacts with the branch)
# # ------------------------------------------------------------------------

# # RULE 1: Interacting with the Public Zone
# #     - Anyone walking in from the street can sit in the Lobby Chairs.
# #     - Anyone can read the Information Pamphlets.
# #     - No permission or special clearance is needed.

# # RULE 2: Interacting with the Protected Zone
# #     - Customers see a "Staff Only" sign on the Employee Desks.
# #     - Protocol dictates customers should stay out.
# #     - If a customer walks behind the desk anyway, no automatic alarms go off, 
# #       but it breaks standard protocol.
# #     - Employees from corporate headquarters (Child Classes) are fully 
# #       allowed here.

# # RULE 3: Interacting with the Private Zone
# #     - No customer can open the Heavy Steel Vault directly.
# #     - Attempting to force the vault door results in an immediate security lock.
# #     - To get money from the Vault, a customer MUST stand in the Public Zone 
# #       and speak to a Teller (Public Interface).
# #     - The Teller checks the Customer PIN Database internally.
# #     - Only if the PIN matches does the Teller fetch the Cash Reserves for you.

# # ========================================================================
# class bankbranch:
#     def __init__(self,cash_amount,branch_id):
#         self.lobby_chairs="free to take a seat"
#         self.doors="enter from door"
#         self.pamplet="free to take it"
#         self._employee_desks="Employee desk"
#         self._branch_id=branch_id
#         self.__vault_cash=cash_amount
#         self.__pin_data={
#             "name":"Alice",
#             "pin":1234
#         }
#     def speak_to_teller(self,customer_name,entered_pin,amount):
#         if customer_name in  self.__pin_data and  self.__pin_data[customer_name]==entered_pin:
#             if amount <=self.__vault_cash:
#                 self.__vault_cash -=amount
#                 print(f"verfication suceesful here is your {amount} money")
#             else:
#                 print("sorry the vault does have any cash")   
#         else:
#             print("sorry verfication does not succesed")    
# downtown_branch = bankbranch(cash_amount=50000, branch_id="BR-101")

# # 1. Interacting with the Public Zone
# print(downtown_branch.lobby_chairs)  # Output: Available for everyone

# # 2. Interacting with the Protected Zone (Gives a warning in IDEs, but works)
# print(downtown_branch._employee_desks)  # Output: Staff workspace

# # 3. Interacting with the Private Zone (Fails completely)
# try:
#     print(downtown_branch.__vault_cash)  # Direct access to vault
# except AttributeError:
#     print("System Error: Vault is locked! Cannot access directly.")

# # 4. The Correct Way: Use the public interface to interact with private assets
# downtown_branch.speak_to_teller("Alice", 1234, 500)                  
class BankBranch:
    def __init__(self, cash_amount, branch_id):
        # 1. PUBLIC: Anyone can see and use these
        self.lobby_chairs = "Available for everyone"
        self.pamphlets = "Free to take"
        
        # 2. PROTECTED: Intended for staff, but Python doesn't physically lock it
        self._employee_desks = "Staff workspace"
        self._branch_id = branch_id
        
        # 3. PRIVATE: Locked away. Cannot be touched directly from outside.
        self.__vault_cash = cash_amount
        self.__pin_database = {
            "Alice": 1234,
            "Bob": 5678
        }

    # Public Interface: The teller who safely accesses the private vault for you
    def speak_to_teller(self, customer_name, entered_pin, withdrawal_amount):
        # Validate using private data
        if customer_name in self.__pin_database and self.__pin_database[customer_name] == entered_pin:
            if withdrawal_amount <= self.__vault_cash:
                self.__vault_cash -= withdrawal_amount
                print(f"Teller: Verification successful. Here is your ${withdrawal_amount}.")
            else:
                print("Teller: Sorry, the vault does not have enough cash right now.")
        else:
            print("Teller: Security Alert! Invalid credentials.")


# --- Outside the Bank (The Main Program) ---

downtown_branch = BankBranch(cash_amount=50000, branch_id="BR-101")

# 1. Interacting with the Public Zone
print(downtown_branch.lobby_chairs)  # Output: Available for everyone

# 2. Interacting with the Protected Zone (Gives a warning in IDEs, but works)
print(downtown_branch._employee_desks)  # Output: Staff workspace

# 3. Interacting with the Private Zone (Fails completely)
try:
    print(downtown_branch.__vault_cash)  # Direct access to vault
except AttributeError:
    print("System Error: Vault is locked! Cannot access directly.")

# 4. The Correct Way: Use the public interface to interact with private assets
downtown_branch.speak_to_teller("Alice", 1234, 500)  # Output: Verification successful. Here is your $500.
