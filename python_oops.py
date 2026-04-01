class badminton:
    def __init__(self, brand, price ,material):
        self.brand=brand
        self.price=price
        self.material=material

    def start(self):
        print(f"the badmintion is made up of {self.material} with a price of {self.price} of brand {self.brand}")
    def set(self):
        print (f"the badminton {self.brand} is a very famous brand ")

badminton1 = badminton("yonex","1000","graphite")
badminton2 = badminton("li-ning","1500","carbon fibre")

print(badminton1.brand)        
print(badminton2.material)

badminton1.start()
badminton2.start()

badminton1.set()
badminton2.set()

        