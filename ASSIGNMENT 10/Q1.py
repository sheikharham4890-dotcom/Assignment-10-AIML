class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print()

car1 = Car("Creta", "Audi")
car2 = Car("Tesla", "Scorpio")

car1.display_info()
car2.display_info()