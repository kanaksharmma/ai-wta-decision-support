import os
import torch
import torch.nn.functional as F

from torch_geometric.loader import DataLoader

from graph.graph_dataset import GraphDataset
from ai_model.gat_model import GATModel


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

print(f"Using Device : {device}")

dataset = GraphDataset(num_graphs=5000).generate()

loader = DataLoader(
    dataset,
    batch_size=64,
    shuffle=True
)

model = GATModel().to(device)

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

criterion = torch.nn.CrossEntropyLoss()

epochs = 25

for epoch in range(epochs):

    model.train()

    total_loss = 0

    correct = 0

    total = 0

    for graph in loader:

        graph = graph.to(device)

        optimizer.zero_grad()

        prediction = model(graph)

        loss = criterion(
            prediction,
            graph.edge_label
        )

        loss.backward()

        optimizer.step()

        total_loss += loss.item()

        predicted = prediction.argmax(dim=1)

        correct += (
            predicted == graph.edge_label
        ).sum().item()

        total += graph.edge_label.size(0)

    accuracy = 100 * correct / total

    print(
        f"Epoch {epoch+1:02d}/{epochs} | "
        f"Loss = {total_loss:.4f} | "
        f"Accuracy = {accuracy:.2f}%"
    )

os.makedirs("models", exist_ok=True)

torch.save(
    model.state_dict(),
    "models/gat_model.pth"
)

print("\nTraining Finished Successfully!")
print("Model Saved -> models/gat_model.pth")