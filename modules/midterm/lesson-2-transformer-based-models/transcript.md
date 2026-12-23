# Module 08: Pretraining & Transfer Learning (Comprehensive)

## 1. The "ImageNet Moment" for NLP
For decades, NLP models were trained from scratch for every task. In 2018, the field shifted to **Pretraining and Fine-tuning**—capturing general language knowledge from massive corpora and then specializing it for a specific task.

## 2. Major Architectures
The Transformer split into two main lineages:

### 2.1 BERT: The Encoder (Devlin et al., 2018)
*   **Full Name**: Bidirectional Encoder Representations from Transformers.
*   **Objective**: **Masked Language Modeling (MLM)**. The model "guesses" hidden words.
*   **Strength**: Understanding context (NLU - Natural Language Understanding).

### 2.2 GPT: The Decoder (Radford et al., 2018)
*   **Full Name**: Generative Pre-trained Transformer.
*   **Objective**: **Auto-regressive Modeling**. The model predicts the *next* word.
*   **Strength**: Generation (NLG - Natural Language Generation).

## 3. Transfer Learning Logic (ULMFit)
Fast.ai's **ULMFit** (Howard & Ruder, 2018) was one of the first successful applications of transfer learning to text, proving that a model pretrained on Wikipedia could be fine-tuned on a tiny dataset with state-of-the-art results.

---

## References & Further Reading
1.  **Devlin, J., et al. (2018)**. *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*. arXiv:1810.04805.
2.  **Radford, A., et al. (2018)**. *Improving Language Understanding by Generative Pre-Training*. OpenAI Technical Report. (The first GPT paper).
3.  **Howard, J., & Ruder, S. (2018)**. *Universal Language Model Fine-tuning for Text Classification*. ACL.
4.  **Peters, M. E., et al. (2018)**. *Deep contextualized word representations (ELMo)*. NAACL.

---
> [!TIP]
> **The Education Metaphor**: Pretraining is like **K-12 education**. You learn general reading, writing, and logic. Fine-tuning is like **Medical School**. You take that general knowledge and specialize in one specific, difficult task.
