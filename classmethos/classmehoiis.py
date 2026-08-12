class employee:
    company = "apply"
    def show(self):
        print(f"the employee name is {self.name} is working in the {self.company}")
    @classmethod
    def  changingcompany(turne,newcomp):
        turne.company =newcomp
a1 = employee()       
a1.name = "fahad"
a1.show()
a1.changingcompany("tesla")
a1.show()
print(employee.company)