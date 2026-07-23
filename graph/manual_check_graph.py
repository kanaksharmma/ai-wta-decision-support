from simulator.scenario import create_scenario
from graph.graph_builder import GraphBuilder

weapons, targets = create_scenario()

builder = GraphBuilder()

graph = builder.build_graph(
    weapons,
    targets
)

print(graph)

print()

print("Node Features :", graph.x.shape)

print("Edge Index :", graph.edge_index.shape)

print("Edge Features :", graph.edge_attr.shape)

print("Edge Labels :", graph.edge_label.shape)