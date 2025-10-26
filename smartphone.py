# Smartphone Class Example

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.is_on = False

    def power_on(self):
        self.is_on = True
        print(f"{self.brand} {self.model} is now ON 🔋")

    def power_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is now OFF 📴")

    def take_photo(self):
        if self.is_on:
            print(f"{self.brand} {self.model} takes a photo 📸")
        else:
            print(f"Please turn on your {self.brand} {self.model} first!")

# Inheritance Example: GamingSmartphone inherits from Smartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, cooling_system):
        super().__init__(brand, model, storage)
        self.cooling_system = cooling_system

    def play_game(self):
        if self.is_on:
            print(f"Playing games on {self.brand} {self.model} with {self.cooling_system} cooling 💥")
        else:
            print(f"Turn on your {self.brand} {self.model} before gaming!")


# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "256GB")
phone2 = GamingSmartphone("ASUS", "ROG Phone 7", "512GB", "Liquid Cooling")

# Try methods
phone1.power_on()
phone1.take_photo()

phone2.power_on()
phone2.play_game()
