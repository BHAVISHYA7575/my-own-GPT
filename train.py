import torch
import torch.nn as nn

with open('shakespeare.txt', 'r') as f:
    text = f.read()

from tokenizer import vocab, encode, decode

data = encode(text)
data = torch.tensor(data, dtype=torch.long)

n = int(0.9 * len(data))
train_data = data[:n]
val_data = data[n:]

block_size = 8
batch_size = 4

def get_batch(split):
    data = train_data if split == 'train' else val_data
    ix = torch.randint(len(data) - block_size, (batch_size,))
    x = torch.stack([data[i:i+block_size] for i in ix])
    y = torch.stack([data[i+1:i+block_size+1] for i in ix])
    return x, y

class GPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(len(vocab), 32)
        self.fc = nn.Linear(32, len(vocab))

    def forward(self, x, targets=None):
        x = self.embedding(x)
        logits = self.fc(x)
        if targets is None:
            loss = None
        else:
            logits = logits.view(-1, len(vocab))
            targets = targets.view(-1)
            loss = nn.functional.cross_entropy(logits, targets)
        return logits, loss

model = GPT()
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)

for steps in range(1000):
    xb, yb = get_batch('train')
    logits, loss = model(xb, yb)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if steps % 100 == 0:
        print(f"step {steps}: loss {loss.item():.4f}")

context = torch.zeros((1, 1), dtype=torch.long)
for _ in range(200):
    logits, loss = model(context)
    logits = logits[:, -1, :]
    probs = nn.functional.softmax(logits, dim=-1)
    next_token = torch.multinomial(probs, num_samples=1)
    context = torch.cat((context, next_token), dim=1)

print(''.join(decode(context[0].tolist())))