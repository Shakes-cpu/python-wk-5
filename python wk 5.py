# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")
    
    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.brand} {self.model} charged to {self.battery}% 🔋")


# Derived class
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery, gpu_power):
        super().__init__(brand, model, storage, battery)
        self.gpu_power = gpu_power

    def play_game(self, game):
        if self.battery > 10:
            print(f"Playing {game} on {self.brand} {self.model} 🎮 with GPU power {self.gpu_power}")
            self.battery -= 10
        else:
            print("Battery too low to play games! ⚡")

# Example usage
phone1 = Smartphone("Apple", "iPhone 14", "128GB", 80)
phone1.call("123-456-7890")
phone1.charge(15)

gaming_phone = GamingSmartphone("Asus", "ROG Phone 6", "256GB", 50, "High")
gaming_phone.play_game("Genshin Impact")
gaming_phone.charge(30)
