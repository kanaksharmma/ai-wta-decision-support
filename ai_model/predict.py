import torch

from ai_model.gat_model import GATModel
from graph.graph_builder import GraphBuilder


class Predictor:

    def __init__(self):

        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        self.model = GATModel().to(self.device)

        self.model.load_state_dict(
            torch.load(
                "models/gat_model.pth",
                map_location=self.device
            )
        )

        self.model.eval()

        self.builder = GraphBuilder()

    def predict(self, weapons, targets):

        graph = self.builder.build_graph(
            weapons,
            targets
        )

        graph = graph.to(self.device)

        with torch.no_grad():

            output = self.model(graph)

            prediction = torch.softmax(output, dim=1)

        return prediction.cpu()