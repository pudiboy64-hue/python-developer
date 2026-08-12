# class person:
#     def __init__(self):
#         print("this is default constructor")
# a = person()        
class person:
    def __init__(self,name,occup):
        self.name = name
        self.ocuption = occup
    # def info(self):    
        # print(f"{self.name} is a {self.ocuption}")
        
a = person("fahad","datascience") 
b = person("harry","sensei")