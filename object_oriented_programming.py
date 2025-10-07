# Base class
class Smartphone:
    def __init__(self, brand, model, battery_capacity, price):
        self.brand = brand
        self.model = model
        self.battery_capacity = battery_capacity  # in mAh
        self.__price = price  # private attribute (encapsulation)
    
    def make_call(self, number):
        print(f"📞 Calling {number} from {self.brand} {self.model}...")
    
    def charge_battery(self):
        print(f"⚡ {self.brand} {self.model} is charging...")
    
    def get_phone_info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Battery: {self.battery_capacity}mAh"
    
    # Getter method for private attribute
    def get_price(self):
        return f"Price: ${self.__price}"
    
    # Setter method for private attribute
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("❌ Invalid price entered!")


# Derived class (Inheritance)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery_capacity, price, refresh_rate, cooling_system):
        super().__init__(brand, model, battery_capacity, price)
        self.refresh_rate = refresh_rate
        self.cooling_system = cooling_system
    
    # Polymorphism (method overriding)
    def make_call(self, number):
        print(f"🎮 Calling {number} with enhanced voice quality from {self.brand} {self.model} (Gaming Mode On).")
    
    def start_game_mode(self):
        print(f"🔥 {self.brand} {self.model} activated Game Mode — Refresh Rate: {self.refresh_rate}Hz, Cooling: {self.cooling_system}")


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S24", 5000, 1200)
gaming_phone = GamingSmartphone("Asus", "ROG Phone 7", 6000, 1500, 165, "Liquid Cooling")

# Using base class methods
print(phone1.get_phone_info())
phone1.make_call("+254712345678")
print(phone1.get_price())

# Changing price using setter
phone1.set_price(1100)
print(phone1.get_price())

print("\n--- GAMING SMARTPHONE DEMO ---")
# Using derived class methods
print(gaming_phone.get_phone_info())
gaming_phone.make_call("+254700123456")
gaming_phone.start_game_mode()
