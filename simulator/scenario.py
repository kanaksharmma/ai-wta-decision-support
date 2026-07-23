import random

from simulator.weapon import Weapon
from simulator.target import Target


def create_scenario():

    weapons = [

        Weapon(1, "Akash", 25, 50000, 0.85, random.randint(5, 15)),

        Weapon(2, "QRSAM", 30, 80000, 0.92, random.randint(4, 12)),

        Weapon(3, "MRSAM", 70, 150000, 0.95, random.randint(2, 8)),

        Weapon(4, "S-400", 250, 400000, 0.99, random.randint(1, 4)),

        Weapon(5, "Barak-8", 100, 220000, 0.96, random.randint(2, 6))

    ]

    target_types = [

        "Drone",
        "Aircraft",
        "Cruise Missile",
        "Ballistic Missile",
        "Helicopter",
        "UAV"

    ]

    targets = []

    number_of_targets = random.randint(10, 20)

    for i in range(number_of_targets):

        target = Target(

            target_id=f"T{i+1}",

            target_type=random.choice(target_types),

            priority=random.randint(1, 10),

            distance=random.randint(10, 220),

            speed=random.randint(150, 1200)

        )

        targets.append(target)

    return weapons, targets