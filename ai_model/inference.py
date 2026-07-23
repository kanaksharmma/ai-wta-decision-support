import torch

from ai_model.model_loader import ModelLoader


class AIInference:

    def __init__(self):

        self.device = torch.device(
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )

        self.model = ModelLoader.get_model()

    def predict(self, graph):

        graph = graph.to(self.device)

        with torch.no_grad():

            prediction = self.model(graph)

            probability = torch.softmax(
                prediction,
                dim=1
            )

        return probability