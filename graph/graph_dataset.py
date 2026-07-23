import random
import torch

from graph.graph_builder import GraphBuilder
from simulator.weapon import Weapon
from simulator.target import Target


class GraphDataset:

    def __init__(self, num_graphs=1000):
        self.num_graphs = num_graphs
        self.builder = GraphBuilder()

    def generate(self):

        dataset = []

        for _ in range(self.num_graphs):

            weapons = [

                Weapon(1, "Akash", 25, 50000, 0.85, random.randint(2, 10)),
                Weapon(2, "QRSAM", 30, 80000, 0.92, random.randint(2, 10)),
                Weapon(3, "MRSAM", 70, 150000, 0.95, random.randint(2, 10))

            ]

            targets = []

            number_of_targets = random.randint(3, 6)

            for i in range(number_of_targets):

                targets.append(

                    Target(

                        f"T{i+1}",

                        random.choice([
                            "Drone",
                            "Aircraft",
                            "Missile",
                            "Cruise Missile"
                        ]),

                        random.randint(1, 10),

                        random.randint(5, 70),

                        random.randint(100, 350)

                    )

                )

            graph = self.builder.build_graph(
                weapons,
                targets
            )

            labels = []

            for target in targets:

                best_weapon = None
                best_score = -1

                for weapon in weapons:

                    if weapon.quantity <= 0:
                        continue

                    if weapon.range_km < target.distance:
                        continue

                    score = weapon.kill_probability * target.priority

                    if score > best_score:
                        best_score = score
                        best_weapon = weapon

                for weapon in weapons:

                    if weapon == best_weapon:
                        labels.append(1)
                    else:
                        labels.append(0)

            graph.y = torch.tensor(labels, dtype=torch.long)

            dataset.append(graph)

        return dataset