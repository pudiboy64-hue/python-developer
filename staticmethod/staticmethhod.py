class  Math:
    def __init__(self,n):
        self.num =n
    def addtonum(self,addto):
        self.num =self.num + addto

    @staticmethod
    def add(a,b):
        return a+b

a = Math(5)
print(a.num)
a.addtonum(3)
print(a.num)

a.add(4,5)
print(Math.add(3,4))