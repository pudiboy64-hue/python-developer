# class shape:
#     def __init__(self,x,y):
#         self.x =x
#         self.y =y
#     def area(self):    
#         return (self.x * self.y)
# class circle(shape):
#     def __init__(self,radius):
#         self.radius = radius
#         super().__init__(radius,radius)
#     def area(self):
#         return 3.14 * super().area()    
# re = shape(3.5)
# // Base Parent Class
# CLASS OrderCalculator:
#     INITIALIZE WITH items_total, weight_kg
    
#     // Calculates a standard 10% tax rate
#     METHOD calculate_tax():
#         RETURN items_total * 0.10
        
#     // Calculates standard shipping: $5 base + $2 per kg
#     METHOD calculate_shipping():
#         RETURN 5.00 + (weight_kg * 2.00)

# // Subclass 1: Modifying calculation rules for International Orders
# CLASS InternationalCalculator INHERITS OrderCalculator:
#     INITIALIZE WITH items_total, weight_kg, destination_country:
#         CALL Parent INITIALIZE WITH items_total, weight_kg
#         SET self.destination_country = destination_country
        
#     // OVERRIDE: International orders have customs duty tax (15% instead of 10%)
#     METHOD calculate_tax():
#         RETURN items_total * 0.15
        
#     // OVERRIDE: Extends the base shipping cost by adding an international flat fee
#     METHOD calculate_shipping():
#         SET base_shipping = CALL Parent calculate_shipping()
#         SET international_fee = 25.00
#         RETURN base_shipping + international_fee

# // Subclass 2: Modifying calculation rules for Urgent Express Orders
# CLASS ExpressCalculator INHERITS OrderCalculator:
#     // No new attributes needed, we just inherit the total and weight
    
#     // OVERRIDE: Express shipping costs 3 times more than standard shipping
#     METHOD calculate_shipping():
#         SET standard_shipping = CALL Parent calculate_shipping()
#         RETURN standard_shipping * 3.00
class ordercalculater:
    def __init__(self,item_total,weight_kg):
        self.item_total=item_total
        self.weight_kg=weight_kg
        pass
    def calculate_tax(self):
        return self.item_total *0.1
    def calculate_shipping(self):
        return 5.00 + (self.weight_kg*2.00)
    pass
class internationalcalculater(ordercalculater):
    def __init__(self, item_total, weight_kg,destination_country):
        super().__init__(item_total, weight_kg)
        self.destinatio_country=destination_country
    def calculate_tax(self):
        return self.item_total*0.15    
    def calculate_shipping(self):
        base_shipping=super().calculate_shipping()
        international_fee=25.00
        return base_shipping+international_fee

    pass

class expresscalculator(ordercalculater):
    def __init__(self, item_total, weight_kg):
        super().__init__(item_total, weight_kg)
    def calculate_shipping(self):
        standard_shipping=super().calculate_shipping()
        return standard_shipping*3.00    
    pass