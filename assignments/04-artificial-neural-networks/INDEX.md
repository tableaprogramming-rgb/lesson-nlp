# Artificial Neural Network Simulation - Complete Assignment Package

## 📦 What's Included

This folder contains everything you need to complete the ANN simulation assignment using a spreadsheet.

### 📖 Documentation Files

| File | Purpose | Read Time | When to Use |
|------|---------|-----------|------------|
| **README.md** | Quick start guide and overview | 5 min | Start here! Navigation hub |
| **INSTRUCTIONS.html** | Complete step-by-step assignment guide | 20-30 min | Main assignment instructions (open in browser) |
| **FORMULA_REFERENCE.md** | All formulas you'll need for the spreadsheet | 10 min | Keep open while working |
| **STEP1_DATA_PREPARATION_WALKTHROUGH.md** | Detailed walkthrough of Step 1 with examples | 15 min | Before starting data preparation |
| **INDEX.md** | This file - overview of all materials | 2 min | Navigation and reference |

---

## 🚀 Quick Start Path

### For Students

1. **First (5 min):** Read `README.md` for overview
2. **Second (30 min):** Watch the 3 reference videos (links in INSTRUCTIONS.html)
3. **Third (15 min):** Read `STEP1_DATA_PREPARATION_WALKTHROUGH.md` before starting
4. **Main Work (2-3 hours):** Follow `INSTRUCTIONS.html` step-by-step
5. **Reference (ongoing):** Keep `FORMULA_REFERENCE.md` open while working
6. **Analysis (30+ min):** Complete the written reflection in your spreadsheet

### For Instructors

1. Review `INSTRUCTIONS.html` to understand assignment scope
2. Check grading rubric in INSTRUCTIONS.html (100-point scale)
3. Share all files with students via Canvas or LMS
4. Consider creating an example spreadsheet to show students

---

## 📋 Assignment Structure

### Learning Outcomes
Students will understand:
- Neural network architecture (layers, neurons, connections)
- Forward propagation (input → prediction)
- Loss calculation (measuring error)
- Backpropagation (error → weight updates)
- Training loops (epochs, learning rate, convergence)

### Assignment Sections (7 Steps)
1. **Data Preparation** - Normalize Iris features, encode classes
2. **Network Design** - Create weight matrices and biases
3. **Forward Propagation** - Make predictions
4. **Loss Calculation** - Measure errors
5. **Backpropagation** - Calculate deltas
6. **Weight Updates** - Learn via gradient descent
7. **Testing** - Evaluate on unseen data + written analysis

### Time Estimate
- Total assignment: **2.5-3.5 hours**
- Breakdown:
  - Data prep: 15 min
  - Network design: 10 min
  - Forward pass: 30 min
  - Loss: 15 min
  - Backprop: 45 min
  - Training loop: 30+ min
  - Testing: 20 min
  - Written analysis: 30+ min

---

## 📊 Deliverables

### Required Spreadsheet Sheets
Students must include these sheets in their submission:

1. **Raw Data** - Original Iris dataset (10-20 samples)
2. **Processed Data** - Normalized features + encoded classes
3. **Weights_H1** - Weight matrix (input → hidden)
4. **Bias_H1** - Bias vector (hidden layer)
5. **Weights_H2** - Weight matrix (hidden → output)
6. **Bias_H2** - Bias vector (output layer)
7. **Forward_Pass** - Forward propagation calculations
8. **Losses** - Loss tracking per epoch
9. **Test_Results** - Test set predictions
10. **Analysis** - Written reflection (300+ words)

### File Naming
```
ANN_Simulation_FirstName_LastName.xlsx
ANN_Simulation_FirstName_LastName.gsheet
```

---

## ⭐ Grading Rubric (100 points)

| Criteria | Points | Notes |
|----------|--------|-------|
| Data Preparation | 10 | Normalization + encoding correct |
| Network Architecture | 15 | Clear weights/biases, documented choices |
| Forward Propagation | 20 | Correct formulas, proper activations |
| Backpropagation | 20 | Correct deltas, weight updates working |
| Loss Tracking | 10 | Loss calculated correctly, shows learning |
| Testing & Accuracy | 10 | Test predictions computed; accuracy measured |
| Written Analysis | 15 | 300+ words, thoughtful, demonstrates understanding |

**Note:** Accuracy is NOT graded. Focus is on understanding the process.

---

## 🎯 Key Principles

### For Students

✅ **DO:**
- Start simple with 1 sample to test formulas
- Color-code your sheets (inputs, weights, activations, errors)
- Add cell comments explaining calculations
- Track loss over epochs
- Experiment with different learning rates
- Write a thoughtful analysis at the end

❌ **DON'T:**
- Worry about achieving high accuracy (your small network won't!)
- Skip the written analysis (it's 15% of grade)
- Use Python (this assignment requires hands-on spreadsheet work)
- Copy formulas without understanding them

### For Instructors

✅ **DO:**
- Encourage experimentation with hyperparameters
- Emphasize understanding over accuracy
- Review written analyses carefully (shows real learning)
- Offer extra credit for additional experiments

❌ **DON'T:**
- Penalize low accuracy (it's expected!)
- Make students use all 150 samples (10-20 is ideal)
- Require perfect mathematical notation (practical understanding matters)

---

## 🔗 Resource Links

### Required Video References
1. [Neural Networks Fundamentals](https://www.youtube.com/watch?v=NPDcVImm9fg&list=PL_MEvh1PoBvvfL5zoIyR5Un93FGptdvtJ&index=11)
2. [Forward Propagation Explained](https://www.youtube.com/watch?v=t3VBY9OisCo&t=284s)
3. [Backpropagation Deep Dive](https://www.youtube.com/watch?v=fjfZZ6S1ad4&list=PLDs5gxU1J5CIt5kIiQLC3RBOAKnUAo412)

### Dataset
- [Iris Dataset on Kaggle](https://www.kaggle.com/datasets/himanshunakrani/iris-dataset)

### Spreadsheet Tools
- [Google Sheets](https://sheets.google.com) (free, recommended)
- Microsoft Excel (desktop or online)
- LibreOffice Calc (free, open source)

---

## ❓ FAQ for Instructors

**Q: Can students use Python instead?**
A: No. The assignment's value comes from manual calculation, making invisible processes visible.

**Q: Should I provide a template?**
A: Optional! Some instructors create a partially-filled template; others prefer students start from scratch.

**Q: How do I help students who are struggling?**
A: Check: (1) Data preparation correct? (2) Weight initialization random? (3) Learning rate reasonable? (4) Formulas have typos?

**Q: What if a student gets zero accuracy?**
A: That's fine! Check if forward pass logic is correct. Accuracy isn't graded; understanding is.

**Q: Can groups do this together?**
A: Each student should complete their own spreadsheet, but group discussion during office hours is fine.

---

## 📧 Instructor Notes

### Canvas LMS Integration
All files are written to work seamlessly with Canvas:
- `INSTRUCTIONS.html` is Canvas-ready (copy-paste into HTML editor)
- No external dependencies or plugins required
- Links and formatting will render correctly

### Customization Ideas
1. **Difficulty increase:** Require more epochs or larger networks
2. **Difficulty decrease:** Provide a partially-filled template
3. **Extension:** Compare different learning rates in a table
4. **Real-world:** Compare neural network to scikit-learn SVM on same data

### Assessment Tips
- Look for thoughtful analysis more than accuracy
- Check that loss decreases (indicates learning)
- Verify all sheets are present and organized
- Appreciate documentation and cell comments
- Reward students who experiment with hyperparameters

---

## 📞 Troubleshooting Guide

### Common Student Issues

**Loss isn't decreasing:**
→ Check learning rate (0.1 is good starting point)
→ Verify weight initialization is random, not all zeros
→ Test forward pass with 1 sample first

**All predictions are the same class:**
→ Check that different inputs produce different z values
→ Verify activation functions are applied
→ Test with simpler data first

**Formulas have errors:**
→ Check absolute references ($A$1) vs. relative (A1)
→ Verify range sizes match (SUMPRODUCT needs same-sized vectors)
→ Look for typos in cell references

**Accuracy is zero:**
→ That's okay! Focus on loss decreasing
→ Check predictions are computed correctly
→ Verify one-hot encoding is correct

---

## 📊 Sample Timeline

### Suggested Pacing (if this is a week-long assignment)

| Day | Activity | Time |
|-----|----------|------|
| Day 1 | Watch videos + read instructions | 45 min |
| Day 1-2 | Data preparation + network design | 30 min |
| Day 2-3 | Forward pass implementation | 45 min |
| Day 3 | Backprop + weight updates | 1 hour |
| Day 3-4 | Training loop (5-10 epochs) | 45 min |
| Day 4-5 | Testing + written analysis | 1 hour |
| Day 5 | Final review + submission | 30 min |

**Total:** ~5 hours of work

---

## 🎓 Learning Value

By completing this assignment, students will:

1. **Internalize the learning process** - See how networks improve through iteration
2. **Understand weight updates** - Grasp why learning rate matters
3. **Appreciate computational complexity** - Experience why we use GPUs
4. **Build mathematical intuition** - Formulas become concrete
5. **Gain confidence** - "I built a neural network" is powerful!
6. **Prepare for frameworks** - TensorFlow/PyTorch will make more sense

---

## 📝 Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | Mar 23, 2026 | Initial release - Complete assignment package |

---

## 📦 File Checklist

Before distributing to students, verify:

- [ ] README.md - Quick start guide
- [ ] INSTRUCTIONS.html - Main assignment (Canvas-ready)
- [ ] FORMULA_REFERENCE.md - Formula cheat sheet
- [ ] STEP1_DATA_PREPARATION_WALKTHROUGH.md - Detailed example
- [ ] INDEX.md - This file (overview)

All files should be in: `/assignments/04-artificial-neural-networks/`

---

## 🚀 Getting Started

**For Students:** Start with `README.md` → Watch videos → Follow `INSTRUCTIONS.html`

**For Instructors:** Review `INSTRUCTIONS.html` → Check grading rubric → Share files via Canvas

Good luck! 🎓
