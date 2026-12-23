# Artificial Neural Network Simulation Assignment

## 📖 Overview

In this assignment, you'll **manually simulate** how an artificial neural network learns using a spreadsheet. You'll implement forward propagation, backpropagation, and weight updates step-by-step using the Iris dataset.

**Focus:** Understanding the *flow* of data and learning, not achieving high accuracy.

## 🎯 Quick Start

### 1. Watch the Videos First (Required!)
Watch these videos to understand the concepts before you start:
- [Neural Networks Fundamentals](https://www.youtube.com/watch?v=NPDcVImm9fg&list=PL_MEvh1PoBvvfL5zoIyR5Un93FGptdvtJ&index=11) - Architecture basics
- [Forward Propagation Explained](https://www.youtube.com/watch?v=t3VBY9OisCo&t=284s) - How data flows forward
- [Backpropagation Deep Dive](https://www.youtube.com/watch?v=fjfZZ6S1ad4&list=PLDs5gxU1J5CIt5kIiQLC3RBOAKnUAo412) - How weights update

### 2. Get Your Tools Ready
- **Spreadsheet:** Google Sheets or Excel
- **Dataset:** Download the [Iris Dataset from Kaggle](https://www.kaggle.com/datasets/himanshunakrani/iris-dataset)

### 3. Follow the Detailed Instructions
Open **INSTRUCTIONS.html** in your browser for step-by-step guidance with examples.

## 📋 What's Included

| File | Purpose |
|------|---------|
| `INSTRUCTIONS.html` | Complete step-by-step assignment guide (open in browser) |
| `README.md` | This file - quick navigation |
| `TEMPLATE_STARTER.xlsx` | Optional: Partially filled template to get you started |

## 📊 Assignment Sections

1. **Data Preparation** (15 min) - Normalize Iris features
2. **Network Design** (10 min) - Create weight and bias matrices
3. **Forward Pass** (30 min) - Predict outputs from inputs
4. **Loss Calculation** (15 min) - Measure prediction error
5. **Backpropagation** (45 min) - Update weights based on error
6. **Training Loop** (30+ min) - Repeat for multiple epochs
7. **Testing** (20 min) - Evaluate on unseen data

**Total Time:** 2.5-3.5 hours

## 🎓 Learning Outcomes

✅ Understand neural network architecture (input, hidden, output layers)
✅ Grasp forward propagation (how predictions are made)
✅ Master backpropagation (how networks learn)
✅ Appreciate why GPUs are needed for real training
✅ Build intuition about hyperparameters (learning rate, epochs, etc.)

## ⚠️ Important Notes

- **Accuracy is NOT graded.** Your 10-20 sample network won't be highly accurate, and that's expected!
- **Understanding matters.** Explain your thinking in the written analysis.
- **Experiments count.** Try different learning rates, neuron counts, and epochs.

## 📤 What to Submit

1. **Spreadsheet file** named `ANN_Simulation_FirstName_LastName.xlsx`
2. **Written analysis** (300+ words) reflecting on your learning

### Required Spreadsheet Sheets:
- Raw Data
- Processed Data (normalized + encoded)
- Weights_H1, Bias_H1, Weights_H2, Bias_H2
- Forward_Pass
- Losses
- Test_Results
- Analysis

## ❓ Common Questions

**Q: Do I need to use all 150 samples?**
A: No! Start with 10-20 samples. The point is understanding, not scale.

**Q: My loss isn't decreasing. What's wrong?**
A: Check: (1) Learning rate, (2) Weight initialization, (3) Formula errors, (4) All weights updating.

**Q: Can I use Python instead?**
A: No - this assignment requires the spreadsheet to make the invisible calculations visible.

## 🔗 Resources

- [INSTRUCTIONS.html](INSTRUCTIONS.html) - Full detailed guide
- [Iris Dataset](https://www.kaggle.com/datasets/himanshunakrani/iris-dataset)
- YouTube References in instructions

## 💡 Pro Tips

1. **Start simple:** Test your formulas with just 1 sample first
2. **Color-code sheets:** Different colors for inputs, weights, activations, errors
3. **Document cells:** Add comments explaining calculations
4. **Track loss:** Create a graph showing loss decreasing over epochs
5. **Experiment:** Try 2-3 different learning rates and document the results

## 📞 Need Help?

- Check the FAQ section in INSTRUCTIONS.html
- Review the video references - they explain the concepts visually
- Look at your formulas carefully - most issues are typos or wrong references
- Ask in class or office hours!

---

**Ready to begin?** Open **INSTRUCTIONS.html** and start with Step 1: Data Preparation.

Good luck! 🚀
