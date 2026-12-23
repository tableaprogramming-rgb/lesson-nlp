import torch
import torch.nn as nn

# Same 3-word vocabulary as Module 03's Naive Bayes example (amazing/bad/the),
# but now each sentence becomes a feature vector of word counts, and a real
# neural net learns the weights instead of us hand-coding probabilities.
vocab = ["amazing", "bad", "the"]


def to_features(sentence):
    words = sentence.split()
    return torch.tensor([float(words.count(w)) for w in vocab])


# label 1 = positive sentiment, 0 = negative sentiment
training_data = [
    ("the amazing amazing", 1),
    ("amazing the", 1),
    ("bad bad the", 0),
    ("bad the", 0),
]

X = torch.stack([to_features(sentence) for sentence, _ in training_data])
y = torch.tensor([[float(label)] for _, label in training_data])


# A Multilayer Perceptron: Input (3 word counts) -> Hidden (4 neurons) -> Output (1 probability)
class SentimentMLP(nn.Module):
    def __init__(self):
        super().__init__()
        self.hidden = nn.Linear(3, 4)
        self.output = nn.Linear(4, 1)

    def forward(self, x):
        x = torch.relu(self.hidden(x))
        x = torch.sigmoid(self.output(x))
        return x


model = SentimentMLP()
loss_fn = nn.BCELoss()  # Binary Cross-Entropy: standard loss for yes/no predictions
optimizer = torch.optim.SGD(model.parameters(), lr=0.5)

# The training loop: this is Backpropagation + Stochastic Gradient Descent,
# the two concepts from this module's lecture, now running on real tensors.
for epoch in range(200):
    predictions = model(X)
    loss = loss_fn(predictions, y)

    optimizer.zero_grad()  # clear old gradients
    loss.backward()        # compute new gradients (the chain rule, automated)
    optimizer.step()       # nudge every weight against its gradient

    if epoch % 50 == 0:
        print(f"epoch {epoch}: loss={loss.item():.4f}")

# Compare against Module 03's Naive Bayes call on the same sentence.
test_sentence = "the amazing amazing amazing"
test_features = to_features(test_sentence)
prediction = model(test_features).item()

print(f"\nSentence: '{test_sentence}'")
print(f"Model's predicted probability of POSITIVE: {prediction:.3f}")
print("Prediction:", "POSITIVE" if prediction > 0.5 else "NEGATIVE")
print("(Module 03's Naive Bayes reached the same verdict from word probabilities,")
print(" not learned weights — same task, two different mechanisms.)")
