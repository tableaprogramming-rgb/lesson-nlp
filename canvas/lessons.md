# Lessons that needs to be added into canvas.
---
Lesson-2-Transformer-based models & tricks - https://youtu.be/yT84Y5zCnaA?si=-fhHsj6k0T-aN2aK

This lecture provides an in-depth look at Transformer-based models, focusing on advancements made since the original 2017 architecture, specifically regarding position embeddings, attention mechanisms, and model architectures like BERT.

1. Introduction & Recap (0:00:00 - 0:10:37)

Logistics regarding audio quality and final exam scheduling.
Recap of self-attention, queries, keys, and values.
Revisiting the Transformer architecture (Encoder-Decoder).
2. Position Embeddings (0:10:37 - 0:43:42)

Sinusoidal embeddings vs. learned embeddings (0:15:56).
Relative position biases, including T5 bias and ALiBi (0:25:56).
Rotary Position Embeddings (RoPE) explained (0:31:02).
3. Attention Tricks & Architecture Tweaks (0:43:42 - 1:02:42)

Layer Normalization techniques.
Sparse Attention and Sliding Window Attention (0:50:39).
Efficiency mechanisms: Multi-Query Attention (MQA) and Grouped-Query Attention (GQA) (0:55:38).
4. Transformer-Based Architectures (1:02:42 - 1:47:20)

Overview of the Transformer landscape.
BERT (Bidirectional Encoder Representations from Transformers) deep dive (1:11:38):
Masked Language Modeling (MLM) objective.
Next Sentence Prediction (NSP) objective.
BERT finetuning for downstream tasks (1:33:24).
Extensions and improvements of BERT.
---
Lesson-3-Large Language Models - https://youtu.be/Q5baLehv5So?si=jIqAKlHT38U7Z4YF
This lecture provides an introduction to Large Language Models (LLMs), covering their architecture, training techniques, and optimization strategies. Here is the outline of the video:

Introduction and Recap (00:00:00-00:03:43): A review of Transformer-based models, including encoder-decoder, encoder-only (like BERT), and decoder-only (like GPT) architectures.
LLM Definition (00:03:43-00:07:37): Defining modern LLMs as large, decoder-only models focused on text generation.
Mixture of Experts (MoE) (00:07:37-00:36:35): Explanation of MoE, covering dense vs. sparse models, how experts are integrated into Feed-Forward Networks (FFN), and the routing mechanism to choose experts for token processing.
Response Generation & Sampling (00:36:35-01:07:07): Detailed look at how models generate text, including:
Greedy decoding and beam search.
Sampling-based methods (Top-K, Top-P, Temperature).
Guided decoding for structured output (e.g., JSON).
Prompting Strategies (01:07:07-01:25:00): Techniques to improve model outputs:
Context length and the needle in a haystack problem.
In-context learning (Zero-shot vs. Few-shot).
Chain-of-thought and self-consistency.
Inference Optimizations (01:25:00-01:48:45): Techniques to speed up generation:
KV Cache.
PagedAttention and Multi-Layer Attention (MLA).
Speculative decoding using smaller draft models.
---
Lesson-4-LLM training- https://youtu.be/VlA_jt_3Qc4?si=ciiqvDCFXB7cIUN7

This lecture provides a comprehensive overview of LLM Training, covering the entire pipeline from pretraining to finetuning. Here is the outline:

Logistics & Recap: (0:00 - 6:54)

Midterm exam details for next week.
Recap of Mixture of Experts (MoE) and inference optimizations.
Pretraining: (7:19 - 24:40)

Understanding pretraining data and scale.
Defining compute units (FLOPs vs. FLOPS).
Scaling laws and the Chinchilla law.
Challenges: Cost, environment, and knowledge cutoff.
Training Optimizations & Hardware: (24:49 - 1:02:29)

Data Parallelism and ZeRO.
Model Parallelism.
Flash Attention (0:38:27).
Quantization (0:52:37) and Mixed precision training.
Supervised Finetuning (SFT) & Instruction Tuning: (1:02:31 - 1:37:52)

Moving from pretraining to finetuning.
Instruction tuning data composition (human vs. AI-generated).
Alignment and safety.
Parameter-Efficient Finetuning (PEFT): (1:37:53 - 1:47:27)

LoRA (Low-Rank Adaptation) (1:37:53).
QLoRA (1:45:16).
---
Lesson-5-LLM Tuning- https://youtu.be/PmW_TMQ3l0I?si=XqadVWl6FC8ycXyX
This lecture focuses on LLM tuning, specifically moving beyond basic next-token prediction to align models with human preferences and improve their behavior.

Outline of the lecture:

Introduction to Preference Tuning: (0:00 - 0:11:31) Overview of why tuning is necessary after pre-training and supervised fine-tuning (SFT) to make models helpful, honest, and harmless.
Data Collection for Preferences: (0:11:31 - 0:17:43) Techniques for gathering data based on human feedback to determine which outputs are better than others.
RLHF Overview: (0:17:43 - 0:28:24) Introduction to Reinforcement Learning from Human Feedback (RLHF) and how it maps to traditional RL concepts (agent, environment, policy, reward).
Reward Modeling: (0:28:24 - 0:46:02) Detailed explanation of how to train a model to output a score based on the Bradley-Terry formulation for pairwise preferences.
Reinforcement Learning (PPO): (0:46:02 - 1:16:20) Implementing RL using Proximal Policy Optimization (PPO), including concepts like advantages, value functions, clipping, and KL-penalty to ensure training stability.
Challenges in RLHF: (1:16:20 - 1:22:43) Discussing common issues like on-policy vs. off-policy learning and the need for diversity in generated completions.
Best-of-N: (1:22:43 - 1:29:47) A simpler alternative to RL where multiple outputs are generated, scored by the reward model, and the highest-scoring one is selected.
Direct Preference Optimization (DPO): (1:29:47 - end) Introduction to DPO, a method to optimize model weights directly from preference data without needing a separate reward model or RL framework.
---
Lesson-6-LLM Reasoning-https://youtu.be/k5Fh-UgTuCo?si=3Ip7lYudUvn90toG

Here are the highlights of the Stanford CME295 lecture on LLM Reasoning, which focuses on how to make large language models better at complex problem-solving (00:00:00).

Reasoning Models Defined: (00:12:43) Reasoning models are designed to think through problems step-by-step rather than immediately generating a final answer. This is achieved through techniques like Chain of Thought (CoT), where the model outputs its reasoning steps before providing the final solution.
Evaluation Benchmarks: (00:27:49) To measure progress, models are tested on specific benchmarks:
Coding: Models must solve coding problems and pass automated test cases (e.g., HumanEval, Codeforces).
Mathematics: Models are tested on difficult math problems, including those from qualifying exams like AIM (00:31:17) and GSM8K (00:31:49).
Pass@k Metric: (00:32:04) A crucial metric for evaluating reasoning, Pass@k estimates the probability that at least one of k generated attempts at a problem succeeds. This accounts for the variance in model output at different temperatures (00:46:17).
Training via Reinforcement Learning (RL): (00:48:07) Reasoning capabilities are heavily improved by using RL to incentivize the model to produce correct, well-structured reasoning chains.
GRPO (Group Relative Policy Optimization): (00:57:44) This is the core algorithm discussed for training reasoning models. It compares the reward of a generated response against the average reward of other responses for the same prompt, rather than relying on a separate value function like PPO does (01:06:14).
DeepSeek R1 Recipe: (01:29:38) The lecture concludes with a look at the training pipeline of DeepSeek R1, which involves multiple stages:
Cold Start: Fine-tuning on a small set of high-quality reasoning data (01:31:27).
RL Training: Using verifiable rewards for correctness and formatting (01:32:29).
Distillation: Training smaller models by having them mimic the output of the larger reasoning model (01:43:30).
---
Lesson-7-Agentic LLMs-https://youtu.be/h-7S6HNq0Vg?si=fFcZcGjSaCV8flyl

This lecture provides a comprehensive overview of how to empower Large Language Models (LLMs) to interact with the outside world, moving beyond isolated reasoning to practical, agentic behaviors.

Key Highlights
Retrieval-Augmented Generation (RAG) Overview (0:06:38): Learn how to connect LLMs to evolving, external knowledge bases to access up-to-date information, crucial for overcoming knowledge cut-offs.
Advanced Retrieval Techniques (0:27:39):
Utilizing semantic similarity search with bi-encoders and SBERT (0:27:39).
Implementing heuristic search using BM25 for keyword-matching (0:34:25).
Employing HyDE (Hypothetical Document Embeddings) and contextual retrieval to improve query-document matching (0:37:54).
Performance Optimization (0:41:00): Techniques like prompt caching are introduced to reduce costs and latency when dealing with large contexts (0:41:00).
Re-ranking (0:45:24): Improving retrieval precision by using cross-encoders to re-rank the top candidates (0:45:24).
Evaluation Metrics (0:47:49): Understanding how to measure retrieval quality using NDCG (Normalized Discounted Cumulative Gain) and MRR (Mean Reciprocal Rank) (0:47:49).
Function Calling & Tool Selection (0:59:22):
Enabling LLMs to structure output to interact with APIs (0:59:22).
Strategies for tool selection and routing to manage large sets of available tools (1:26:22).
Agentic Workflows (1:31:56):
Introduction to autonomous agents using the ReAct framework (Reasoning + Acting) (1:31:56).
Safety and Closing Thoughts (1:42:16): Critical discussions on inference safeguards, safety classifiers, and ethical considerations in deploying autonomous agents (1:42:16).
---
Lesson-8-LLM Evaluation-https://youtu.be/8fNP4N46RRo?si=aieNLPuzaHRgOOGT
This lecture focuses on LLM evaluation, emphasizing its crucial role in measuring performance to determine improvements. Here are the key highlights:

LLM-as-a-Judge (28:08): Utilizing an LLM to evaluate the outputs of another LLM, providing both a score and a rationale for the evaluation.
Biases in Evaluation (38:47): Understanding and mitigating common pitfalls in automated evaluation, including position bias, verbosity bias, and self-enhancement bias.
Factuality Evaluation (54:06): A structured approach to assessing factual accuracy by breaking text into individual facts, checking them against a knowledge base, and aggregating the results.
Agent Evaluation (1:00:15): Evaluating agentic workflows, specifically focusing on failure modes in tool calling, such as incorrect tool selection, incorrect arguments, and execution errors.
Industry Benchmarks (1:23:50): Overview of standardized tests used to profile model capabilities:
Knowledge: MMLU (1:25:12)
Reasoning: AIME (1:31:28) and PIQA (1:30:57)
Coding: SWE-bench (1:33:57)
Safety: HarmBench (1:36:15)
Agents: Tau-Bench (1:40:51)
---
Lesson-9-Current Trends-https://youtu.be/Q86qzJ1K1Ss?si=Xzs3Wyjnm9zL5SwA

This final lecture of the course provides a comprehensive recap of the foundational concepts of Transformers and Large Language Models, explores current trending topics in AI research, and discusses the future direction of the field. Here are the key highlights:

Course Recap & Foundational Concepts (0:00:00 - 0:48:57):

Transformers (0:01:12): Reviewed the core architecture, focusing on tokenization, long-range dependencies, and the mechanism of self-attention (query, key, value).
LLM Training & Efficiency (0:11:17 - 0:24:09): Discussed scaling laws, the rule of thumb for training tokens based on model parameters, and optimization techniques like Flash Attention for hardware efficiency.
Tuning & Reasoning (0:24:09 - 0:38:37): Covered fine-tuning, RLHF, and advanced reasoning capabilities using algorithms like GRPO (Group Relative Policy Optimization) to teach models to generate reasoning chains.
Agentic Workflows (0:38:37): Highlighted RAG (Retrieval-Augmented Generation) for accessing external knowledge and tool calling for interacting with outside systems.
Evaluation (0:44:09): Discussed benchmarks covering knowledge, reasoning, coding, and safety, along with common biases like position and verbosity bias.
Trending Topics in 2025 (0:48:57 - 1:23:38):

Vision Transformers (ViT) (0:48:57): Explored how the transformer architecture is adapted for non-text inputs like images by dividing them into patches.
Multimodal LLMs (1:04:02): Discussed models that can understand and answer questions about images, linking vision patches with text tokens.
Diffusion-based LLMs (1:04:02): Introduced the concept of diffusion for text generation, using masking instead of noising, to improve decoding speed and facilitate fill-in-the-middle coding tasks.
Closing Thoughts & Future Outlook (1:23:38 - 1:50:16):

Cross-Pollination (1:23:38): Discussed how architectures and techniques are shared between text and image modalities.
Future Challenges (1:46:45): Highlighted open questions regarding continuous learning, hallucinations, safety, and interpretability.
Resources for Staying Updated (1:47:46): Recommended following academic papers on arXiv, checking implementation codebases, and engaging with the community on platforms like Twitter/X and YouTube.

---
