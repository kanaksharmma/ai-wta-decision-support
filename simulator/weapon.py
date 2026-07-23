class Weapon:
    def __init__(self, weapon_id, name, range_km, cost, kill_probability, quantity):
        self.weapon_id = weapon_id
        self.name = name
        self.range_km = range_km
        self.cost = cost
        self.kill_probability = kill_probability
        self.quantity = quantity

    def fire(self):
        if self.quantity > 0:
            self.quantity -= 1
            return True
        return False

    def __str__(self):
        return f"[{self.weapon_id}] {self.name} | Qty={self.quantity} | Range={self.range_km} km | Pk={self.kill_probability}"