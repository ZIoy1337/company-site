class Product:
    def __init__(self, name, price, discount, category):
        self.name = name
        self.price = price          # ціна в гривнях
        self.discount = discount    # знижка у відсотках, може бути 0
        self.category = category

    def final_price(self):
        return round(self.price * (100 - self.discount) / 100)
