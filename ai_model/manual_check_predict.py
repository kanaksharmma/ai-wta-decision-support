from simulator.scenario import create_scenario
from ai_model.predict import Predictor

weapons, targets = create_scenario()

predictor = Predictor()

prediction = predictor.predict(
    weapons,
    targets
)

print("\nPrediction Probabilities:\n")
print(prediction)