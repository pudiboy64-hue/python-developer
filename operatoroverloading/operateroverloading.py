class vector:
    def __init__(self,i,j,k):
        self.i=i
        self.j=j
        self.k=k
    def __str__(self):
        return f"{self.i}i + {self.j}j + {self.k}k"
    def __add__(self, other):
        return f"{self.i+other.i}i + {self.j+other.j}j + {self.k+other.k}k"
v =vector(1,2,5)
print(str(v))     
v2 =vector(3,10,45)
print(str(v2))   
print(v + v2)  