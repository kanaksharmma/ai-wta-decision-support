from graph.graph_dataset import GraphDataset

dataset = GraphDataset(100)

graphs = dataset.generate()

print("Number of Graphs :", len(graphs))
print()

print(graphs[0])
print()

print("Node Features Shape :", graphs[0].x.shape)
print()

print("Edges :", graphs[0].edge_index.shape)
print()

print("Labels :", graphs[0].y.shape)