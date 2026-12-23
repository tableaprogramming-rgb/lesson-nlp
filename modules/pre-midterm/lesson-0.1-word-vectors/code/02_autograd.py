import torch

# Backpropagation, by hand, is "apply the chain rule to every weight."
# Autograd is PyTorch doing that bookkeeping for you. requires_grad=True
# tells PyTorch: "track every operation on this tensor, I'll need gradients."
w = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)

# A toy example: we want w*x + b to predict y, for a single data point.
x = torch.tensor(3.0)
y_true = torch.tensor(10.0)

y_pred = w * x + b
loss = (y_pred - y_true) ** 2
print(f"Before training: w={w.item()}, b={b.item()}, loss={loss.item()}")

# This one call walks the computation backward (output -> loss -> w, b)
# and fills in w.grad / b.grad with d(loss)/dw and d(loss)/db.
loss.backward()
print(f"Gradient w.r.t. w: {w.grad.item()}")
print(f"Gradient w.r.t. b: {b.grad.item()}")

# Manual gradient descent: nudge w and b a little against their gradient.
# This loop is what optimizer.step() does for you in 03_mlp_training.py.
learning_rate = 0.01
for step in range(50):
    y_pred = w * x + b
    loss = (y_pred - y_true) ** 2

    # Gradients accumulate by default, so clear them before each backward().
    if w.grad is not None:
        w.grad.zero_()
        b.grad.zero_()

    loss.backward()

    with torch.no_grad():  # don't track this update itself as part of the graph
        w -= learning_rate * w.grad
        b -= learning_rate * b.grad

    if step % 10 == 0:
        print(f"step {step}: w={w.item():.3f}, b={b.item():.3f}, loss={loss.item():.4f}")

print(f"\nAfter training: w={w.item():.3f}, b={b.item():.3f} (target: w*3+b = 10)")
