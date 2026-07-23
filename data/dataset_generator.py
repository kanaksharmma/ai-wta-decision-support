import random
import pandas as pd

from simulator.weapon import Weapon
from simulator.target import Target
from optimizer.wta_optimizer import WTAOptimizer

optimizer = WTAOptimizer()

WEAPONS = [
    ("Akash", 25, 50000, 0.85),
    ("QRSAM", 30, 80000, 0.92),
    ("MRSAM", 70, 150000, 0.95),
]

TARGET_TYPES = [
    "Drone",
    "Missile",
    "Aircraft",
    "Helicopter",
    "Cruise Missile"
]

rows = []

for _ in range(10000):

    weapons = []

    for i, (name, range_km, cost, pk) in enumerate(WEAPONS):

        weapons.append(
            Weapon(
                i + 1,
                name,
                range_km,
                cost,
                pk,
                random.randint(1, 10)
            )
        )

    target = Target(
        "T1",
        random.choice(TARGET_TYPES),
        random.randint(1, 10),
        random.randint(5, 70),
        random.randint(100, 350)
    )

    selected_weapon = optimizer.select_best_weapon(
        weapons,
        target
    )

    for weapon in weapons:

        rows.append({

            "target_type": target.target_type,
            "target_priority": target.priority,
            "target_distance": target.distance,
            "target_speed": target.speed,

            "weapon_name": weapon.name,
            "weapon_range": weapon.range_km,
            "weapon_cost": weapon.cost,
            "weapon_pk": weapon.kill_probability,
            "weapon_quantity": weapon.quantity,

            "selected": 1 if weapon == selected_weapon else 0

        })

df = pd.DataFrame(rows)

df.to_csv("data/wta_dataset.csv", index=False)

print("Dataset Generated Successfully!")
print(df.head())