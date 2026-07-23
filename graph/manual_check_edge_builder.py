from simulator.scenario import create_scenario
from graph.edge_builder import EdgeBuilder

weapons, targets = create_scenario()

builder = EdgeBuilder()

edge_index, edge_attr, edge_labels = builder.build_edges(
    weapons,
    targets
)

print(edge_index)
print()
print(edge_attr.shape)
print()
print(edge_labels.shape)