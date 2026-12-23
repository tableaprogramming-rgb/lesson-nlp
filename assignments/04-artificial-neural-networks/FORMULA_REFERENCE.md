# ANN Simulation - Formula Reference Guide

Keep this guide open while working on your spreadsheet! All formulas are shown for Excel/Google Sheets.

---

## 📊 Data Preparation Formulas

### Normalization (Scale to 0-1)
```
=VALUE_IN_ROW / MAX($COLUMN_WITH_ALL_VALUES)
```

**Example:** Normalize sepal length in cell A2 where all sepal lengths are in A2:A21
```
=A2/MAX($A$2:$A$21)
```

### One-Hot Encoding (for categorical output)
```
=IF(TARGET_CLASS=CLASS_NAME, 1, 0)
```

**Example:** Column for Setosa (class = 0)
```
=IF(F2=0, 1, 0)
```

---

## 🧠 Network Architecture Formulas

### Initialize Random Weights
```
=RAND()*2-1
```
This gives random values between -1 and 1. Adjust as needed:
- For smaller initial values: `=RAND()*0.1-0.05` → Range: -0.05 to 0.05
- For larger initial values: `=RAND()*2-1` → Range: -1 to 1

### Initialize Zero Biases (optional)
```
=0
```
Or small random values like weights.

---

## 🔄 Forward Propagation Formulas

### Hidden Layer Activation (z_hidden)
```
=SUMPRODUCT(INPUT_RANGE, WEIGHT_ROW) + BIAS_VALUE
```

**Example:** First hidden neuron with inputs A2:D2, weights in Weights_H1!A1:A4, bias in Bias_H1!A1
```
=SUMPRODUCT($A$2:$D$2, Weights_H1!$A$1:$A$4) + Bias_H1!A1
```

### Apply Activation Function (ReLU)
```
=MAX(0, Z_VALUE)
```

**Example:** If z_hidden is in cell E2:
```
=MAX(0, E2)
```

### Output Layer Pre-Activation (z_output)
```
=SUMPRODUCT(HIDDEN_ACTIVATION_RANGE, WEIGHT_ROW) + BIAS_VALUE
```

**Example:** First output neuron with hidden activations H2:M2, weights in Weights_H2!A1:A8, bias in Bias_H2!A1
```
=SUMPRODUCT($H$2:$M$2, Weights_H2!$A$1:$A$8) + Bias_H2!A1
```

### Get Prediction (Argmax - find max index)
```
=MATCH(MAX(OUTPUT_RANGE), OUTPUT_RANGE, 0) - 1
```

**Example:** If outputs are in O2:Q2:
```
=MATCH(MAX(O2:Q2), O2:Q2, 0) - 1
```
This returns 0, 1, or 2 (subtract 1 because MATCH is 1-indexed)

---

## 📐 Loss Calculation Formulas

### Mean Squared Error (MSE)
```
=AVERAGE((PREDICTED_RANGE - ACTUAL_RANGE)^2)
```

**Example:** If predictions are in O2:Q2 and actuals are in R2:T2:
```
=AVERAGE((O2:Q2 - R2:T2)^2)
```

### Average Loss for All Samples in an Epoch
```
=AVERAGE(LOSS_COLUMN_FOR_ALL_SAMPLES)
```

**Example:** If individual sample losses are in column U, rows 2-21:
```
=AVERAGE(U2:U21)
```

---

## 🔙 Backpropagation Formulas

### Output Layer Error (δ_output)
```
=PREDICTED_OUTPUT - ACTUAL_OUTPUT
```

**Example:** If prediction is O2 and actual is R2:
```
=O2-R2
```

### Hidden Layer Error (δ_hidden)
```
=SUMPRODUCT(OUTPUT_ERROR_RANGE, WEIGHTS_H2_COLUMN) × RELU_DERIVATIVE
```

For simplicity (without ReLU derivative), use:
```
=SUMPRODUCT(OUTPUT_ERROR_RANGE, WEIGHTS_H2_COLUMN)
```

**Example:** First hidden neuron error where output errors are V2:X2, weights_H2 column A is in Weights_H2!$A$1:$A$8:
```
=SUMPRODUCT($V$2:$X$2, Weights_H2!$A$1:$A$8)
```

---

## ⚖️ Weight Update Formulas

### Update Weights (Gradient Descent)
```
=OLD_WEIGHT - (LEARNING_RATE × DELTA × ACTIVATION)
```

**Example:** Weight for first hidden neuron from first input, old value in cell B2, learning_rate=0.1, delta in E2, activation (input) in A2:
```
=B2 - (0.1 × E2 × $A$2)
```

### Update Biases
```
=OLD_BIAS - (LEARNING_RATE × DELTA)
```

**Example:** First hidden bias, old value in Bias_H1!A1, learning_rate=0.1, delta in E2:
```
=Bias_H1!A1 - (0.1 × E2)
```

---

## 📈 Useful Helper Formulas

### Compare Prediction to Actual (Is it correct?)
```
=IF(PREDICTION=ACTUAL, "✓ Correct", "✗ Wrong")
```

**Example:**
```
=IF(PREDICTION=ACTUAL, "✓", "✗")
```

### Accuracy on Test Set
```
=(COUNT_OF_CORRECT / TOTAL_SAMPLES) × 100
```

**Example:** If correct count is in C25 and total is 10:
```
=(C25/10)*100
```

### Absolute Value (for error magnitude)
```
=ABS(VALUE)
```

### Sum a Range
```
=SUM(RANGE)
```

### Average a Range
```
=AVERAGE(RANGE)
```

---

## 🔢 Common Values to Try

| Parameter | Recommendation | Range to Experiment |
|-----------|-----------------|-------------------|
| Learning Rate | 0.1 | 0.01 to 0.5 |
| Hidden Neurons | 6-8 | 4 to 12 |
| Epochs | 5-10 | 3 to 20 |
| Batch Size | All samples | (use full batch) |
| Weight Init | RAND()*2-1 | Small random values |
| Bias Init | 0 | 0 or small random |

---

## 🐛 Debugging Checklist

### Loss isn't decreasing?
- [ ] Check learning rate (too high? too low?)
- [ ] Verify delta calculations
- [ ] Ensure weights are actually updating
- [ ] Check activation function application
- [ ] Verify data is normalized

### Predictions are always the same class?
- [ ] Check weight initialization (random? or all zeros?)
- [ ] Verify forward pass calculations
- [ ] Check that different inputs produce different z values
- [ ] Test with just 1 sample first

### Formula errors appearing?
- [ ] Check absolute vs. relative references ($ symbols)
- [ ] Verify range sizes match
- [ ] Check for typos in cell references
- [ ] Use SUMPRODUCT with matching vector sizes

---

## 📝 Template Snippets

### Epoch Header Row
```
Epoch # | Sample # | z_hidden | a_hidden | z_output | prediction | actual | delta_out | loss
```

### Weight Update Loop
For each epoch:
1. Forward pass (calculate z, a, output)
2. Calculate loss
3. Backward pass (calculate deltas)
4. Update weights: `new_weight = old_weight - (lr × delta × activation)`
5. Update bias: `new_bias = old_bias - (lr × delta)`
6. Record epoch loss

---

## 💡 Pro Formula Tips

### Copy formulas with absolute references
When you have: `=SUMPRODUCT($A$2:$D$2, Weights_H1!$A$1:$A$4)`
The `$` makes it absolute—it won't change when you copy. Use this for fixed ranges!

### Use SUMPRODUCT for dot products
```
=SUMPRODUCT(vector1, vector2)
```
Much easier than: `=A1*B1 + A2*B2 + A3*B3 + ...`

### Named Ranges (optional, for readability)
Instead of: `=SUMPRODUCT($A$2:$D$2, Weights_H1!$A$1:$A$4)`
You can name ranges and use: `=SUMPRODUCT(input_features, hidden_weights)`

---

## 🎯 Typical Layout Example

```
Row 1: Headers
Row 2: First sample
  Col A: Input1
  Col B: Input2
  Col C: Input3
  Col D: Input4
  Col E: z_hidden[0]
  Col F: a_hidden[0]
  Col G: z_hidden[1]
  ... continue for all hidden neurons
  Col N: z_output[0]
  Col O: z_output[1]
  Col P: z_output[2]
  Col Q: Prediction
  Col R: Actual
  Col S: Loss

Row 3+: More samples
```

---

## 📚 Reference Formula

### Matrix Multiplication in Spreadsheet
Instead of proper matrix multiplication (hard in spreadsheet), use:
```
Element_ij = SUMPRODUCT(row_i_of_A, column_j_of_B)
```

This is what you're doing with: `=SUMPRODUCT(inputs, weight_column) + bias`

---

Good luck! Keep this guide open and refer back to it often. 🚀
