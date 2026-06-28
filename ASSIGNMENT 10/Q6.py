class MobilePhone:
    def __init__(self, brand, model, battery_percentage):
        self.brand = brand
        self.model = model
        self.battery_percentage = battery_percentage

    def charge(self, percent):
        self.battery_percentage += percent
        if self.battery_percentage > 100:
            self.battery_percentage = 100
        print("Battery after charging:", self.battery_percentage, "%")

    def use_phone(self, minutes):
        battery_used = minutes // 10
        self.battery_percentage -= battery_used
        if self.battery_percentage < 0:
            self.battery_percentage = 0
        print("Battery after usage:", self.battery_percentage, "%")

    def show_status(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Battery:", self.battery_percentage, "%")


phone = MobilePhone("Samsung", "Galaxy A54", 45)

phone.show_status()
phone.use_phone(30)
phone.charge(20)
phone.show_status()