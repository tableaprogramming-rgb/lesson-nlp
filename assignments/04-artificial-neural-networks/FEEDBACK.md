# Assignment Review: Artificial Neural Network Simulation

**File Reviewed:** `INSTRUCTIONS.html`
**Date:** March 23, 2026

---

## Overall Assessment

> [!TIP]
> The assignment is **well-structured and pedagogically sound**. The scaffolding (video companions, FAQ, tips) demonstrates strong instructional design. A few technical corrections are needed before distribution.

---

## 🔴 Errors to Fix

### 1. MSE Calculation Example (Step 4)

The worked example contains an arithmetic error.

**Current (Incorrect):**
> Loss = ((0.1−0)² + (0.8−1)² + (0.2−0)²) / 3 = **0.0367**

**Correct:**
| Term | Calculation | Result |
|------|------------|--------|
| (0.1 − 0)² | 0.01 | 0.01 |
| (0.8 − 1)² | (−0.2)² | 0.04 |
| (0.2 − 0)² | 0.04 | 0.04 |
| **Sum** | | **0.09** |
| **MSE (÷3)** | | **0.03** |

> [!CAUTION]
> Students will use this example to verify their own spreadsheet formulas. An incorrect reference answer will cause cascading confusion during debugging.

---

### 2. Weight Update Example Missing `activation` Term (Step 5)

The formula states:
```
new_weight = old_weight - (learning_rate × δ × activation)
```

But the worked example omits `activation`:
```
new_weight = 0.5 - (0.1 × 0.1) = 0.49
```

**Fix:** Either include all three terms (e.g., `0.5 - (0.1 × 0.1 × 0.8) = 0.492`) or explicitly state "assuming activation = 1.0."

---

### 3. Weight Initialization Range Mismatch (Step 2)

- **Text says:** "between −0.5 and 0.5"
- **Formula gives:** `=RAND()*2-1` → range (−1, 1)

**Fix:** Change formula to `=RAND()-0.5` **or** update the text to say "between −1 and 1."

---

### 4. Misleading Sheet Names: `Weights_H2` / `Bias_H2` (Step 2)

The network has **one hidden layer**, so `H2` implies a second hidden layer. These sheets hold **hidden → output** weights.

**Suggested rename:**
| Current | Suggested |
|---------|-----------|
| `Weights_H2` | `Weights_Out` or `Weights_HO` |
| `Bias_H2` | `Bias_Out` or `Bias_HO` |

---

### 5. Missing Reference File: `FORMULA_REFERENCE.md` (FAQ)

The FAQ states:
> *"The FORMULA_REFERENCE.md file has all the translations you need!"*

This file is never introduced or provided. Either **create and distribute it**, or **remove the reference**.

---

## 🟡 Suggestions for Improvement

### Terminology: "3-Layer Network"

Some textbooks don't count the input layer as a "layer." To avoid ambiguity, consider saying:

> *"a network with an input layer, **one hidden layer**, and an output layer"*

### Output Activation & Loss Pairing

The instructions use **ReLU** (hidden) + **raw outputs** (output) + **MSE** (loss). For multi-class classification with one-hot targets, the standard pairing would be **softmax + cross-entropy**. The current simplified approach is fine for a learning simulation — but adding a brief note explaining this simplification would strengthen the material. The FAQ partially addresses this but it could be more explicit in the main instructions.

### δ_output Simplification

`δ_output = predicted - actual` is presented as the error signal. Technically, the MSE gradient is `2(predicted − actual)/n`. The simplified form works in practice (the constant is absorbed by the learning rate), but a footnote acknowledging this would benefit advanced students.

---

## ✅ What Works Well

| Aspect | Comment |
|--------|---------|
| **Architecture choice** | 4 → 6-8 → 3 is appropriate for Iris |
| **Normalization** | Max-scaling is simple and valid |
| **Video-to-step mapping** | Excellent scaffolding; reduces cognitive load |
| **FAQ section** | Anticipates real student struggles |
| **Grading rubric** | Correctly emphasizes process over accuracy |
| **"Accuracy is NOT graded" note** | Sets appropriate expectations and reduces anxiety |
| **Practical tips** | Color-coding, cell comments, start-with-one-sample advice — all excellent |

---

## Summary of Required Changes

| # | Issue | Severity | Location |
|---|-------|----------|----------|
| 1 | MSE example: 0.0367 → 0.03 | 🔴 Error | Step 4 |
| 2 | Weight update example missing activation | 🔴 Error | Step 5 |
| 3 | RAND formula vs stated range mismatch | 🔴 Error | Step 2 |
| 4 | `Weights_H2`/`Bias_H2` naming confusion | 🟡 Confusing | Step 2 |
| 5 | `FORMULA_REFERENCE.md` referenced but missing | 🟡 Missing | FAQ |
| 6 | "3-layer network" ambiguity | 🟢 Minor | Step 2 |
| 7 | Simplified gradient note | 🟢 Minor | Step 5 |
