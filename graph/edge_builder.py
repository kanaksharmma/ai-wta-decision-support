import torch


class EdgeBuilder:

    def build_edges(self, weapons, targets):

        edge_index = []
        edge_attr = []
        edge_labels = []

        number_of_weapons = len(weapons)

        for weapon_index, weapon in enumerate(weapons):

            for target_index, target in enumerate(targets):

                target_node = number_of_weapons + target_index

                edge_index.append([weapon_index, target_node])

                in_range = 1 if weapon.range_km >= target.distance else 0

                score = (
                    weapon.kill_probability * target.priority
                    - weapon.cost / 100000
                )

                edge_attr.append([
                    weapon.range_km,
                    target.distance,
                    weapon.kill_probability,
                    target.priority,
                    weapon.quantity,
                    weapon.cost,
                    in_range
                ])

                if in_range and score > 5:
                    edge_labels.append(1)
                else:
                    edge_labels.append(0)

        edge_index = torch.tensor(
            edge_index,
            dtype=torch.long
        ).t().contiguous()

        edge_attr = torch.tensor(
            edge_attr,
            dtype=torch.float
        )

        edge_labels = torch.tensor(
            edge_labels,
            dtype=torch.long
        )

        return edge_index, edge_attr, edge_labels