from ai_model.inference import AIInference


class AIDecisionEngine:

    def __init__(self):

        self.ai = AIInference()

    def predict_target_risk(self, graph):

        probabilities = self.ai.predict(graph)

        return probabilities