# 📝 Assignment 1: Design Your Own Class

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def info(self):
        print(f"{self.brand} {self.model} with {self.storage}GB storage")

# Inheritance example (Smartphone → GamingPhone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu_power):
        super().__init__(brand, model, storage)  # Call parent constructor
        self.gpu_power = gpu_power

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} 🎮 with GPU: {self.gpu_power}")

# Example usage
phone1 = Smartphone("Apple", "iPhone 15", 256)
phone1.info()
phone1.call("+123456789")

gaming_phone = GamingPhone("Asus", "ROG Phone 7", 512, "Adreno 740")
gaming_phone.info()
gaming_phone.play_game("PUBG Mobile")
