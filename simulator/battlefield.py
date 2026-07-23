from simulator.inventory import Inventory
from optimizer.wta_optimizer import WTAOptimizer


class Battlefield:
    def __init__(self):
        self.inventory = Inventory()
        self.targets = []
        self.optimizer = WTAOptimizer()

    def add_weapon(self, weapon):
        self.inventory.add_weapon(weapon)

    def add_target(self, target):
        self.targets.append(target)

    def update(self):
        for target in self.targets:
            if not target.destroyed:
                target.move()

    def attack(self, weapon_index, target_index):
        weapon = self.inventory.weapons[weapon_index]
        target = self.targets[target_index]

        if target.destroyed:
            print(f"{target.target_id} is already destroyed.")
            return

        if weapon.fire():
            target.destroyed = True
            print(f"{weapon.name} destroyed {target.target_id}")
        else:
            print(f"{weapon.name} has no ammunition left.")

    def auto_assign(self):
        for target in self.targets:

            if target.destroyed:
                continue

            weapon = self.optimizer.select_best_weapon(
                self.inventory.weapons,
                target
            )

            if weapon:
                weapon.fire()
                target.destroyed = True
                print(f"{weapon.name} assigned to {target.target_id}")

            else:
                print(f"No suitable weapon found for {target.target_id}")

    def show_status(self):
        print("\n===== WEAPONS =====")
        self.inventory.display()

        print("\n===== TARGETS =====")
        for target in self.targets:
            print(target)