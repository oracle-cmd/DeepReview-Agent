import torch

model = MyModel().cuda()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=1
)

for data in loader:

    output = model(data)

    loss = criterion(output)

    loss.backward()

    optimizer.step()