import numpy as np
import shap
import torch
from torch_geometric.data import Data
from ai_model.model_loader import ModelLoader

FEATURE_NAMES = [
    "range_gap", "kill_probability", "priority",
    "distance", "speed", "threat_score", "quantity"
]

class SHAPExplainer:
    def __init__(self):
        self.model = ModelLoader.get_model()
        self.model.eval()

    def _predict(self, edge_attr_batch, node_x, edge_index):
        """edge_attr_batch: numpy array (N, 7) -> returns compatibility prob (N,)"""
        outputs = []
        for row in edge_attr_batch:
            data = Data(
                x=node_x,
                edge_index=edge_index,
                edge_attr=torch.tensor([row], dtype=torch.float)
            )
            with torch.no_grad():
                pred = self.model(data)
                prob = torch.softmax(pred, dim=1)[0][1].item()
            outputs.append(prob)
        return np.array(outputs)

    def explain(self, weapon, target, graph_builder):
        graph = graph_builder.build(weapon, target)
        node_x, edge_index = graph.x, graph.edge_index
        base_edge_attr = graph.edge_attr.numpy()

        # background: small perturbation cloud around the actual point
        background = np.repeat(base_edge_attr, 20, axis=0)
        background = background + np.random.normal(0, 0.05, background.shape)

        explainer = shap.KernelExplainer(
            lambda x: self._predict(x, node_x, edge_index),
            background
        )

        shap_values = explainer.shap_values(base_edge_attr, nsamples=25)

        result = sorted(
            zip(FEATURE_NAMES, shap_values[0]),
            key=lambda pair: abs(pair[1]),
            reverse=True
        )
        return result  # e.g. [("kill_probability", 0.21), ("distance", -0.08), ...]