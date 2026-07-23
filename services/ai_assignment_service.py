from ai_model.inference import AIInference
from graph.weapon_target_graph import WeaponTargetGraphBuilder


class AIAssignmentService:

    def __init__(self):
        self.builder = WeaponTargetGraphBuilder()
        self.ai = AIInference()

    def compatibility(self, weapon, target):

        graph = self.builder.build(
            weapon,
            target
        )

        prediction = self.ai.predict(graph)

        score = prediction[0][1].item()

        return score