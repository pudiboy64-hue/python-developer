class company:
    companyname ="apply.inc"
    noofvompany =0
    def __init__(self,name):
        self.name =name
        self.raiseamount = 0.02
        company.noofvompany +=1
    def show(self):
        print(f"the employee name is {self.name} foloow {self.noofvompany} his raise is{self.raiseamount} by follow {self.companyname}")    
a1 = company("fahad")
a1.raiseamount = 0.03
a1.companyname = "dell.inc"
print(company.companyname)
a1.show()
a2 =company("rohan")        
a2.show()