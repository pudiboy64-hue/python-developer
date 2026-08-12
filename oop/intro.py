class person:
    name = "fahad"
    occuption = "software developer"
    newtwork = 10
    def info(self):
        print(f"{self.name} is a {self.occuption}")
a = person()
# a.name ="karim"
# a.occuption = "data science"
print(a.name,a.occuption)    
a.info()