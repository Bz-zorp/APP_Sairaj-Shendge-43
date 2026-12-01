class Flower:
    def __init__(self, name, color, price):
        self.name = name
        self.color = color
        self.price = price

class FlowerShop:
    def __init__(self):
        self.flowers = []

    def add_flower(self, flower):
        self.flowers.append(flower)

    def display_details(self):
        print("Available Flowers in Shop:")
        for f in self.flowers:
            print(f"Name: {f.name}, Color: {f.color}, Price: ₹{f.price}")

shop = FlowerShop()
shop.add_flower(Flower("Rose", "Red", 50))
shop.add_flower(Flower("Lily", "White", 80))
shop.add_flower(Flower("Sunflower", "Yellow", 60))

shop.display_details()
