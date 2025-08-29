# Parent class
class Device:
    def __init__(self, brand):
        self.brand = brand
    
    def power_on(self):
        print(f"{self.brand} device is powering on...")

# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage):
        super().__init__(brand)  # inherit brand from Device
        self.model = model
        self.storage = storage
        self.__battery = 100   # encapsulated private attribute

    def use(self, hours):
        """Simulates phone usage reducing battery."""
        self.__battery -= hours * 5
        if self.__battery < 0:
            self.__battery = 0
        print(f"{self.model} battery at {self.__battery}%")

    def charge(self):
        self.__battery = 100
        print(f"{self.model} is fully charged!")

    def get_battery(self):
        """Encapsulation: controlled access to private attribute"""
        return self.__battery


# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "256GB")
phone2 = Smartphone("Samsung", "Galaxy S24", "512GB")

phone1.power_on()
phone1.use(3)
print("Battery left:", phone1.get_battery(), "%")
phone1.charge()
