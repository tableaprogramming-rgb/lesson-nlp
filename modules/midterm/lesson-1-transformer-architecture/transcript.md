# Module 07: Attention & Transformers (Comprehensive)

## 1. The Death of Recurrence
While RNNs were the standard for years, they struggled with long-range dependencies and were incredibly slow to train because they couldn't be parallelized. The **Transformer** architecture (Vaswani et al., 2017) changed everything by replacing recurrence with **Attention**.

## 2. The Attention Mechanism
Attention allows the model to "look" at all other words in a sentence simultaneously to decide which ones are relevant to the current word.

### 2.1 Scale Dot-Product Attention
The model calculates a score using three vectors for every word:
*   **Query (Q)**: What I am looking for.
*   **Key (K)**: What I have to offer.
*   **Value (V)**: What I actually contain.
*   **Formula**: $\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$.

### 2.2 Multi-Head Attention
Instead of looking at the sentence once, the model uses "Multiple Heads" to look at it from different perspectives (e.g., one head for syntax, one for semantic relationships).

## 3. The Transformer Architecture
The Transformer is an **Encoder-Decoder** structure:
*   **Positional Encoding**: Since there is no recurrence, the model doesn't know the order of words. We add "Positional Encodings" (sine/cosine waves) to the input to give it a sense of time.
*   **Self-Attention**: Every word in the encoder looks at every other word.
*   **Cross-Attention**: The decoder looks at the encoded representation of the input.

---

## References & Further Reading
1.  **Vaswani, A., et al. (2017)**. *Attention Is All You Need*. NIPS. (The birth of the Transformer and modern AI).
2.  **Bahdanau, D., et al. (2014)**. *Neural Machine Translation by Jointly Learning to Align and Translate*. ICLR. (The original introduction of the attention mechanism).
3.  **Alammar, J. (2018)**. *The Illustrated Transformer*. [https://jalammar.github.io/illustrated-transformer/](https://jalammar.github.io/illustrated-transformer/). (The gold standard for visual learning of Transformers).
4.  **Hugging Face**. *NLP Course: The Transformer Architecture*. [https://huggingface.co/learn/nlp-course/](https://huggingface.co/learn/nlp-course/)

---
> [!IMPORTANT]
> **The Spotlight Metaphor**: RNNs were like reading with a flashlight—you only see the word right in front of you. Transformers are like walking into a room and turning on the **floodlights**. You see everything at once, instantly knowing which objects are important.
