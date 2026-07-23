class Inventory:

    def __init__(self):
        self.weapons = []

    def add_weapon(self, weapon):
        self.weapons.append(weapon)

    def remove_weapon(self, weapon_id):

        self.weapons = [
            w for w in self.weapons
            if w.weapon_id != weapon_id
        ]

    def get_available_weapons(self):

        return [
            w
            for w in self.weapons
            if w.quantity > 0
        ]

    def display(self):
        print("\n===== Weapon Inventory =====")

        for weapon in self.weapons:
            print(weapon)