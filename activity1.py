class BMW:
    #making the functions of the bmw that I like [M4 Competition model :)]
    def model(self):
        print("Model:BMW M4 competition")
    def price(self):
        print("Price: $70,000")
    def mileage(self):
        print("Mileage: 16 Miles per gallon")
    def speed(self):
        print("Top Speed: 155 Miles per hour")
class Ferrari:
    #making the functions of the ferrari[Ferrari La Ferrari model :)] 
    def model(self):
        print("Model: Ferrari La Ferrari")
    def price(self):
        print("Price: $1,500,000")
    def mileage(self):
        print("Mileage: 14 Miles per gallon")
    def speed(self):
        print("Top Speed: 217 Miles per hour")
bmw = BMW()
ferrari = Ferrari()
for i in (ferrari,bmw):
    i.model()
    i.price()
    i.mileage()
    i.speed()