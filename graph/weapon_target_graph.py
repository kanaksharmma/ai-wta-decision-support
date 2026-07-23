import torch

from torch_geometric.data import Data


class WeaponTargetGraphBuilder:

    def build(self, weapon, target):

        # ---------- Weapon Node ----------

        weapon_node = [

            weapon.range_km / 250,

            weapon.kill_probability,

            weapon.quantity / 20,

            weapon.cost / 100000,

            0.0

        ]

        # ---------- Target Node ----------

        target_node = [

            target.priority / 10,

            target.distance / 250,

            target.speed / 2000,

            target.threat_score,

            1.0

        ]

        x = torch.tensor(

            [

                weapon_node,

                target_node

            ],

            dtype=torch.float

        )

        edge_index = torch.tensor(

            [

                [0],

                [1]

            ],

            dtype=torch.long

        )

        edge_attr = torch.tensor(

            [[

                abs(weapon.range_km - target.distance),

                weapon.kill_probability,

                target.priority,

                target.distance,

                target.speed,

                target.threat_score,

                weapon.quantity

            ]],

            dtype=torch.float

        )

        edge_label = torch.zeros(

            1,

            dtype=torch.long

        )

        return Data(

            x=x,

            edge_index=edge_index,

            edge_attr=edge_attr,

            edge_label=edge_label

        )