from graph.graph_dataset import GraphDataset

from ai_model.inference import AIInference


print("\nLoading Graph...")

graph = GraphDataset(
    num_graphs=1
).generate()[0]

print("Loading AI Model...")

ai = AIInference()

print("Running Inference...")

prediction = ai.predict(graph)

print("\nPrediction Probabilities:\n")

print(prediction)