# # class person:
# #     def __init__(self):
# #         print("this is default constructor")
# # a = person()        
# class person:
#     def __init__(self,name,occup):
#         self.name = name
#         self.ocuption = occup
#     # def info(self):    
#         # print(f"{self.name} is a {self.ocuption}")
        
# a = person("fahad","datascience") 
# b = person("harry","sensei")





# ========================================================================
# CONCEPTUAL MODEL: Smartphone Factory (Constructor Logic)
# ========================================================================

# BLUEPRINT Smartphone:
    
#     // 1. The Phone's Internal Properties
#     CUSTOM PROPERTY color
#     CUSTOM PROPERTY storage_capacity
#     DEFAULT PROPERTY battery_charge
#     DEFAULT PROPERTY device_status

#     // 2. THE CONSTRUCTOR (The Setup Machine)
#     // This routine runs automatically the exact microsecond a phone is ordered.
#     INITIALIZATION_ROUTINE(chosen_color, chosen_storage)
        
#         // --- STEP A: Quality Control (Validation) ---
#         IF chosen_storage IS LESS THAN 64 THEN
#             TRIGGER ALARM: "Error: Storage capacity is too low for production!"
#             HALT ASSEMBLY LINE
#         END IF

#         // --- STEP B: Applying Custom Parts ---
#         Set phone color = chosen_color
#         Set phone storage_capacity = chosen_storage

#         // --- STEP C: Applying Factory Defaults ---
#         Set phone battery_charge = 50          // Always starts at 50%
#         Set phone device_status = "Unboxed"    // Always starts brand new
        
#         LOG: "Phone successfully configured and ready for shipping!"
        
#     END INITIALIZATION_ROUTINE

# ========================================================================
# MAIN FACTORY OPERATION (Creating Objects)
# ========================================================================

# START
#     // Order 1: Triggers the initialization routine instantly
#     CREATE phone_A FROM BLUEPRINT Smartphone("Space Gray", 256)
#     // Result: phone_A is created successfully.
#     // It is Gray, has 256GB, is 50% charged, and is marked "Unboxed".

#     // Order 2: Triggers the routine with different values
#     CREATE phone_B FROM BLUEPRINT Smartphone("Rose Gold", 512)
#     // Result: phone_B is created successfully with its own unique traits.

#     // Order 3: Bad Data Test
#     CREATE phone_C FROM BLUEPRINT Smartphone("Silver", 16)
#     // Result: Line halts! The initialization routine blocks production.
# END




# class smartphones:
#     color="red"
#     storage_capacity=100+"GB"
#     battery_charge=100+"%"
#     phone_status="New"
#     def __init__(self,chosen_color,chosen_capacity):
#         if chosen_capacity<=30+"GB":
#             print("halt!the production")
#         smartphones.color=self.chosen_color
#         smartphones.storage_capacity=chosen_capacity
#         smartphones.battery_charge=50+"%"
#         smartphones.status="unboxed"
#         print("phone succefull configured and ready for ship")
#         print(f"the phones color is {self.color} and capacity is {self.storage_capacity} and battery charge is {self.battery_charge} and the phon status is {self.phone_status}")
# obj1=smartphones("blue","29GB")
# print(obj1)        
       
# class Smartphone:  # Renamed to singular (best practice for classes)
    
#     def __init__(self, chosen_color, chosen_capacity):
#         # 1. Validation check using integers before converting to strings
#         if chosen_capacity <= 30:
#             print("❌ Halt! The production line has stopped. Storage capacity too low.")
#             return # Stops execution of the constructor safely
            
#         # 2. Saving unique attributes to this SPECIFIC phone using 'self'
#         self.color = chosen_color
#         self.storage_capacity = f"{chosen_capacity}GB"  # Converts 128 to "128GB"
#         self.battery_charge = "50%"                     # Default factory setting
#         self.phone_status = "Unboxed"                   # Default factory setting
        
#         print(" Phone successfully configured and ready for shipping!")

#     # 3. Special method to print object details nicely instead of a raw memory address
#     def __str__(self):
#         return (f"--- Phone Details ---\n"
#                 f"🎨 Color: {self.color}\n"
#                 f"💾 Capacity: {self.storage_capacity}\n"
#                 f"🔋 Battery: {self.battery_charge}\n"
#                 f"📦 Status: {self.phone_status}\n")


# # --- Testing the Fixed Code ---

# print("--- Testing Order 1 (Invalid Storage) ---")
# obj1 = Smartphone("Blue", 25)  # Passed 25 as a number. This will fail safely.

# print("\n--- Testing Order 2 (Valid Storage) ---")
# obj2 = Smartphone("Space Gray", 128)  # This will pass cleanly.
# print(obj2)  # Prints the pretty details format due to __str__



class Smartphone:
    def __init__(self, chosen_color, chosen_storage):
        # --- STEP A: Quality Control (Validation) ---
        if chosen_storage < 64:
            print("🚨 TRIGGER ALARM: Error: Storage capacity is too low for production!")
            print("🛑 HALT ASSEMBLY LINE")
            # We raise a ValueError to physically block the object from being created
            raise ValueError("Production halted due to low storage specifications.")

        # --- STEP B: Applying Custom Parts ---
        self.color = chosen_color
        self.storage_capacity = f"{chosen_storage}GB"

        # --- STEP C: Applying Factory Defaults ---
        self.battery_charge = "50%"          # Always starts at 50%
        self.device_status = "Unboxed"       # Always starts brand new
        
        print(f"📦 LOG: Phone ({self.color}, {self.storage_capacity}) successfully configured and ready for shipping!")


# ========================================================================
# MAIN FACTORY OPERATION (Creating Objects)
# ========================================================================

# Order 1: Space Gray, 256GB
print("--- Processing Order 1 ---")
phone_A = Smartphone("Space Gray", 256)
print(f"Result: phone_A has color {phone_A.color}, capacity {phone_A.storage_capacity}, and status {phone_A.device_status}.\n")

# Order 2: Rose Gold, 512GB
print("--- Processing Order 2 ---")
phone_B = Smartphone("Rose Gold", 512)
print(f"Result: phone_B has color {phone_B.color}, capacity {phone_B.storage_capacity}, and status {phone_B.device_status}.\n")

# Order 3: Bad Data Test (Silver, 16GB)
print("--- Processing Order 3 ---")
try:
    phone_C = Smartphone("Silver", 16)
except ValueError as error:
    print(f"Result: Assembly failed! {error}")

