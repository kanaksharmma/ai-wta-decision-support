import random

from simulator.weapon import Weapon
from simulator.target import Target


def create_weapons():

    return [

        Weapon(1, "Akash", 25, 4000000, 0.85, 8),

        Weapon(2, "QRSAM", 30, 6000000, 0.92, 10),

        Weapon(3, "MRSAM", 70, 12000000, 0.95, 6),

        Weapon(4, "S-400", 250, 50000000, 0.99, 3),

        Weapon(5, "Barak-8", 100, 15000000, 0.96, 5)

    ]


def drone_swarm():

    targets = []

    for i in range(20):

        targets.append(

            Target(

                f"D{i+1}",

                "Drone",

                random.randint(5, 10),

                random.randint(15, 90),

                random.randint(60, 150)

            )

        )

    return create_weapons(), targets


def missile_attack():

    targets = []

    for i in range(10):

        targets.append(

            Target(

                f"M{i+1}",

                "Cruise Missile",

                random.randint(8, 10),

                random.randint(80, 220),

                random.randint(500, 900)

            )

        )

    return create_weapons(), targets


def air_strike():

    targets = []

    for i in range(8):

        targets.append(

            Target(

                f"A{i+1}",

                "Aircraft",

                random.randint(5, 10),

                random.randint(50, 180),

                random.randint(250, 450)

            )

        )

    for i in range(4):

        targets.append(

            Target(

                f"H{i+1}",

                "Helicopter",

                random.randint(3, 7),

                random.randint(30, 100),

                random.randint(150, 250)

            )

        )

    return create_weapons(), targets


def mixed_attack():

    targets = []

    types = [

        "Drone",

        "Aircraft",

        "Cruise Missile",

        "Helicopter",

        "UAV"

    ]

    for i in range(18):

        t = random.choice(types)

        targets.append(

            Target(

                f"T{i+1}",

                t,

                random.randint(1, 10),

                random.randint(20, 220),

                random.randint(80, 700)

            )

        )

    return create_weapons(), targets