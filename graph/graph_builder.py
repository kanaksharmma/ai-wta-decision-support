import torch
from torch_geometric.data import Data


class GraphBuilder:

    def build(self, target):

        x = torch.tensor(
            [[
                target.priority,
                target.distance,
                target.speed,
                target.threat_score
            ]],
            dtype=torch.float
        )

        edge_index = torch.empty(
            (2, 0),
            dtype=torch.long
        )

        edge_attr = torch.empty(
            (0, 2),
            dtype=torch.float
        )

        edge_label = torch.zeros(
            0,
            dtype=torch.long
        )

        return Data(
            x=x,
            edge_index=edge_index,
            edge_attr=edge_attr,
            edge_label=edge_label
        )