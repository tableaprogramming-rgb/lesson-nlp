# Module 09: Post-training & Alignment (Comprehensive)

## 1. Beyond Pretraining: Making Models Useful
A raw pretrained model (like GPT-3) is merely a "probability engine"—it will happily generate toxic text or follow bad instructions if that was in its training data. **Post-training** is the process of "aligning" the model with human values and utility.

## 2. Instructional SFT (Supervised Fine-Tuning)
The first step in alignment is training the model on a dataset of (Instruction, Response) pairs written by humans. This teaches the model that it should "answer" when asked a question, rather than just "continuing" the text.

## 3. RLHF: Reinforcement Learning from Human Feedback
RLHF uses human preferences to further refine the model (Ouyang et al., 2022).
1.  **Reward Model**: A second model is trained to predict which answer a human would like best.
2.  **Optimization (PPO)**: The main model is updated to maximize its score from the Reward Model.

## 4. DPO: Direct Preference Optimization
DPO (Rafailov et al., 2023) is a modern alternative to RLHF that is mathematically simpler and more stable. It eliminates the need for a separate reward model by directly optimizing the policy on preference data.

---

## References & Further Reading
1.  **Ouyang, L., et al. (2022)**. *Training language models to follow instructions with human feedback (InstructGPT)*. arXiv:2203.02155.
2.  **Rafailov, R., et al. (2023)**. *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*. arXiv:2305.18290.
3.  **Christiano, P. F., et al. (2017)**. *Deep reinforcement learning from human preferences*. NIPS.
4.  **Llama-3 Technical Report**. (2024). [https://ai.meta.com/blog/meta-llama-3/](https://ai.meta.com/blog/meta-llama-3/). (Detailed modern post-training pipeline).

---
> [!IMPORTANT]
> **The Parent Metaphor**: If Pretraining is like the model reading the entire library, Post-training is like a **parent/teacher** sitting down and saying: "Yes, you know those words, but here is how to be polite, helpful, and stick to the truth."
