# Module 05: RNNs & GRUs (Comprehensive)

## 1. Processing Language as a Sequence
Human language is inherently sequential; the meaning of a word depends on the words that came before it. **Recurrent Neural Networks (RNNs)** were designed to handle this by maintaining a "hidden state" that acts as a memory of the past.

## 2. The Recurrent Architecture
Unlike feed-forward networks, RNNs process data one step at a time, feeding the output of the previous step back into the current step.
*   **The Equation**: $h_t = f(W x_t + U h_{t-1} + b)$.
*   **Limitation**: RNNs suffer from **Vanishing Gradients** (Pascanu et al., 2013). As the sequence gets longer, the model "forgets" the beginning of the sentence.

## 3. Gated Architectures: LSTMs & GRUs
To solve the vanishing gradient problem, "Gated" units were introduced to control the flow of information.
*   **Long Short-Term Memory (LSTM)**: Uses three gates (Forget, Input, Output) to manage memory (Hochreiter & Schmidhuber, 1997).
*   **Gated Recurrent Unit (GRU)**: A simplified version of the LSTM that combines gates, often performing just as well with fewer parameters (Cho et al., 2014).

## 4. Bi-directional Models
Information doesn't just flow forward. A **Bi-directional RNN** processes the sentence from left-to-right AND right-to-left, allowing the model to know what comes *after* a word when interpreting it.

---

## References & Further Reading
1.  **Hochreiter, S., & Schmidhuber, J. (1997)**. *Long Short-Term Memory*. Neural Computation. (The breakthrough paper for LSTMs).
2.  **Cho, K., et al. (2014)**. *Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation*. EMNLP. (Introduction of the GRU).
3.  **Pascanu, R., et al. (2013)**. *On the difficulty of training recurrent neural networks*. ICML. (Formalizing the vanishing gradient problem).
4.  **Elman, J. L. (1990)**. *Finding Structure in Time*. Cognitive Science, 14, 179-211. (Foundational work on simple recurrent networks).

---
> [!TIP]
> **The Post-It Note Metaphor**: RNNs are like reading a book and keeping one Post-It note in your hand. Every time you read a new word, you update the note. But by the time you reach page 50, you've run out of space on the note to remember page 1!
