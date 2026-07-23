from graph.graph_builder import GraphBuilder
from simulator.scenario import create_scenario
from ai_model.gat_model import GATModel

weapons, targets = create_scenario()

builder = GraphBuilder()

graph = builder.build_graph(
    weapons,
    targets
)

model = GATModel()

output = model(graph)

print(output.shape)
print(output)