class BMW:
    #making the functions of the bmw that I like [M4 Competition model :)]
    def model(self):
        print("Model:BMW M4 competition")
        #telling the pricing
    def price(self):
        print("Price: $70,000")
        #showing the mileage
    def mileage(self):
        print("Mileage: 16 Miles per gallon")
        #telling the top speed
    def speed(self):
        print("Top Speed: 155  per hour")
class Ferrari:
    #making the functions of the ferrari [Ferrari La Ferrari model :)] 
    def model(self):
        print("Model: Ferrari La Ferrari")
        #giving the pricing
    def price(self):
        print("Price: $1,500,000")
        #giving the mileage
    def mileage(self):
        print("Mileage: 14 Miles per gallon")
        #telling the speed
    def speed(self):
        print("Top Speed: 217 kilometers per hour")
        #creating object for both classes
bmw = BMW()
ferrari = Ferrari()
#call the functions and printing them directly
for i in (ferrari,bmw):
    i.model()
    i.price()
    i.mileage()
    i.speed()
