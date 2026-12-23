# Module 04: Neural Architecture & Backpropagation (Comprehensive)

## 1. The Neural Shift in NLP
Before 2013, NLP relied heavily on the statistical methods discussed in Phase 1. The shift to **Neural Networks** allowed models to learn dense, continuous representations of language automatically, rather than relying on hand-crafted features.

## 2. The Multilayer Perceptron (MLP) for Text
The simplest neural architecture is the **Feed-forward Neural Network**. In NLP, we use this to map input vectors (embeddings) to output categories.
*   **Layer Structure**: Input Layer $\to$ Hidden Layer(s) $\to$ Output Layer.
*   **Activation Functions**: Non-linear functions like **ReLU** (Rectified Linear Unit) or **GELU** allow the network to learn complex, non-linear relationships in text.

## 3. Training via Backpropagation
**Backpropagation** is the algorithm used to calculate the gradient of the loss function with respect to the weights of the network (Rumelhart et al., 1986).
*   **Stochastic Gradient Descent (SGD)**: The process of updating weights to minimize the "Error" or "Loss."
*   **The Chain Rule**: The mathematical engine that allows gradients to flow backward from the output layer to the input.

## 4. Word Vectors as Parameters
In a neural NLP model, the word vectors (embeddings) themselves are **parameters** that are trained. They move and rotate in space until similar words Cluster together naturally.

---

## 5. Hands-On: From Theory to Tensors with PyTorch
So far, everything in this module has been on paper: the chain rule, gradient descent, the shape of an MLP. Now we build it for real. **PyTorch** is a library that does two things for us: it gives us **tensors** (arrays that remember every operation performed on them) and **autograd** (an engine that uses that memory to compute gradients automatically — i.e., it does backpropagation for you).

> Install once: `pip install torch`

### 5.1 Tensors: The Building Block
A tensor is the same idea as the matrices from Module 00 and the Document-Term Matrix from Module 02 — a grid of numbers — except PyTorch tracks its shape, dtype, and (optionally) its computation history.
*   `code/01_tensors.py` rebuilds a tiny embedding matrix as a tensor and projects it with matrix multiplication (`@`), the exact operation behind `Embedding x W_Q` that you'll meet again in Module 07 (Attention).

### 5.2 Autograd: Backpropagation You Don't Have to Hand-Code
Set `requires_grad=True` on a tensor and PyTorch silently builds a computation graph as you use it. Call `.backward()` on the final loss, and it walks that graph backward — the Chain Rule from Section 3, automated — filling in `.grad` on every tensor that led to the loss.
*   `code/02_autograd.py` fits `y = w*x + b` to a single data point by hand: compute loss, call `loss.backward()`, read off `w.grad` and `b.grad`, then nudge the weights. This loop — forward, backward, update — *is* Stochastic Gradient Descent, one manual step at a time.

### 5.3 nn.Module: Assembling the MLP
PyTorch's `nn.Module` lets you declare layers (`nn.Linear`) and wire them together in a `forward()` method — the Input → Hidden → Output structure from Section 2, now runnable. An **optimizer** (e.g. `torch.optim.SGD`) automates the "nudge every weight against its gradient" step from 5.2.
*   `code/03_mlp_training.py` rebuilds Module 03's Naive Bayes sentiment example as a tiny trained neural net: same 3-word vocabulary (`amazing`, `bad`, `the`), same test sentence, but the "probabilities" are now **learned weights** instead of hand-counted word frequencies. Compare the two predictions side by side — same task, two different mechanisms.

### 5.4 Why This Matters Next
Every architecture from here forward — RNNs (Module 05), Attention (Module 07), full GPT-2 (the spreadsheet assignment and its PyTorch follow-up) — is built from exactly these three pieces: tensors, autograd, and `nn.Module`. The spreadsheet assignment showed you the *math*; this module gives you the *tool* to actually run it.

---

## References & Further Reading
1.  **Rumelhart, D. E., et al. (1986)**. *Learning representations by back-propagating errors*. Nature, 323, 533-536. (The seminal paper on backpropagation).
2.  **Goldberg, Y. (2017)**. *Neural Network Methods in Natural Language Processing*. Morgan & Claypool. (The definitive technical guide for this transition).
3.  **Goodfellow, I., et al. (2016)**. *Deep Learning*. MIT Press. (Chapter 6: Deep Feedforward Networks).
4.  **Collobert, R., et al. (2011)**. *Natural Language Processing (Almost) from Scratch*. Journal of Machine Learning Research.
5.  **PyTorch Team**. *PyTorch: An Imperative Style, High-Performance Deep Learning Library* (NeurIPS 2019); official tutorials at [pytorch.org/tutorials](https://pytorch.org/tutorials/).

---
> [!IMPORTANT]
> **The Sculptor Metaphor**: Training a neural network is like a sculptor working with clay. Every mistake the network makes is like a "nudge" from the sculptor, refining the shape of the model until it perfectly captures the features of the language.
