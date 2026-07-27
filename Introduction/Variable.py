class Mobile:

    # Class Variable
    company = "Samsung"

    def __init__(self, price):
        # Instance Variable
        self.price = price

mobile1 = Mobile(10000)
mobile2 = Mobile(12000)

print(mobile1.company) 
print(mobile1.price) 
print(mobile2.company) 
print(mobile2.price) 

Mobile.company = "Apple"
print(mobile1.company) 
print(mobile1.price) 
print(mobile2.company) 
print(mobile2.price)