class Order:
    def __init__(self,item,price):
        self.item = item
        self.price = price

    def __gt__(self,other):
        if(self.price>other.price):
            print(self.price,"is greater than",other.price )
        else:
            print(self.price,"is less than",other.price )

odr1 = Order('Chips',20)
odr2 = Order('Maggi',15)

odr1>odr2