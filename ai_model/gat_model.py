import torch
import torch.nn.functional as F

from torch_geometric.nn import GATConv


class GATModel(torch.nn.Module):

    def __init__(self):

        super().__init__()

        self.gat1 = GATConv(
            in_channels=5,
            out_channels=32,
            heads=4,
            concat=True
        )

        self.gat2 = GATConv(
            in_channels=128,
            out_channels=32,
            heads=1,
            concat=True
        )

        self.edge_classifier = torch.nn.Sequential(

            torch.nn.Linear(
                32 * 2 + 7,
                64
            ),

            torch.nn.ReLU(),

            torch.nn.Linear(
                64,
                32
            ),

            torch.nn.ReLU(),

            torch.nn.Linear(
                32,
                2
            )

        )

    def forward(self, data):

        x = self.gat1(
            data.x,
            data.edge_index
        )

        x = F.relu(x)

        x = self.gat2(
            x,
            data.edge_index
        )

        x = F.relu(x)

        source = x[data.edge_index[0]]
        destination = x[data.edge_index[1]]

        edge_input = torch.cat(

            [
                source,
                destination,
                data.edge_attr
            ],

            dim=1

        )

        return self.edge_classifier(edge_input)