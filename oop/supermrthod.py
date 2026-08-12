class employee:
    def __init__(self,name,age):
        self.name =name
        self.age = age
class programmer(employee):
    def __init__(self,name,age,lang):
     super().__init__(name,age)
     self.lang =lang
rohan = employee("fahad","2344")
ali = programmer("zian","3455","python")
print(ali.name)
print(ali.age)
print(ali.lang)           