# Step 1: Data Preparation - Detailed Walkthrough

This guide walks you through Step 1 with concrete examples so you know exactly what to do.

---

## What You'll Do

1. Download Iris dataset
2. Create a spreadsheet with sheets for raw and processed data
3. Normalize the 4 features (sepal length, sepal width, petal length, petal width)
4. Encode the 3 classes (Setosa, Versicolor, Virginica) as numbers
5. Select 10-20 samples for training

**Time:** 15 minutes
**Files You'll Create:** 1 spreadsheet with 2 sheets minimum

---

## Part 1: Download the Dataset

### Option A: From Kaggle (Recommended)
1. Go to [Kaggle Iris Dataset](https://www.kaggle.com/datasets/himanshunakrani/iris-dataset)
2. Click **"Download"** button (top right)
3. Extract the ZIP file
4. You'll see: `Iris.csv` (or similar filename)

### Option B: Use This Sample Data
If you can't download, copy-paste this into your spreadsheet (first 20 rows):

```
Sepal Length | Sepal Width | Petal Length | Petal Width | Class
5.1          | 3.5         | 1.4          | 0.2         | Setosa
4.9          | 3.0         | 1.4          | 0.2         | Setosa
4.7          | 3.2         | 1.3          | 0.2         | Setosa
7.0          | 3.2         | 4.7          | 1.4         | Versicolor
6.4          | 3.2         | 4.5          | 1.5         | Versicolor
6.9          | 3.1         | 4.9          | 1.5         | Versicolor
6.3          | 3.3         | 6.0          | 2.5         | Virginica
5.8          | 2.7         | 5.1          | 1.9         | Virginica
7.1          | 3.0         | 5.9          | 2.1         | Virginica
```

---

## Part 2: Create Your Spreadsheet

### File Naming
Create a new Google Sheet or Excel file:
```
ANN_Simulation_FirstName_LastName.xlsx
ANN_Simulation_FirstName_LastName.gsheet
```

### Create 2 Sheets

**Sheet 1: "Raw Data"**
This is your original, unmodified data.

**Sheet 2: "Processed Data"**
This is where you'll put normalized values and encoded classes.

---

## Part 3: Set Up Raw Data Sheet

Your "Raw Data" sheet should look like this:

```
Row 1 (Header): | Sepal_Length | Sepal_Width | Petal_Length | Petal_Width | Class
Row 2 (Data):   | 5.1          | 3.5         | 1.4          | 0.2         | Setosa
Row 3:          | 4.9          | 3.0         | 1.4          | 0.2         | Setosa
Row 4:          | 4.7          | 3.2         | 1.3          | 0.2         | Setosa
...
Row 21:         | [your data]  | [data]      | [data]       | [data]      | [class]
```

### What You Actually Do:

1. **Open Google Sheets** (sheets.google.com) or **Excel**
2. **Create Sheet 1** named "Raw Data"
3. In Row 1, type headers:
   - Cell A1: `Sepal_Length`
   - Cell B1: `Sepal_Width`
   - Cell C1: `Petal_Length`
   - Cell D1: `Petal_Width`
   - Cell E1: `Class`

4. **Copy 15-20 samples** from the Iris CSV and paste them into rows 2-20

5. Your first few rows should look like this (in Excel/Sheets):

| A | B | C | D | E |
|---|---|---|---|---|
| Sepal_Length | Sepal_Width | Petal_Length | Petal_Width | Class |
| 5.1 | 3.5 | 1.4 | 0.2 | Setosa |
| 4.9 | 3.0 | 1.4 | 0.2 | Setosa |
| 4.7 | 3.2 | 1.3 | 0.2 | Setosa |

---

## Part 4: Set Up Processed Data Sheet

Now you'll create the "Processed Data" sheet with normalized values and encoded classes.

### Headers for Processed Data

Create headers in columns A-H:

| A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|
| Sepal_Length_Norm | Sepal_Width_Norm | Petal_Length_Norm | Petal_Width_Norm | Class_Encoded | Setosa_1Hot | Versicolor_1Hot | Virginica_1Hot |

Let me explain each:
- **Columns A-D:** Normalized version of the 4 features (values 0-1)
- **Column E:** Encoded class as number (0, 1, or 2)
- **Columns F-H:** One-hot encoding (for use as network targets)

---

## Part 5: Normalize the Features

### What is Normalization?

**Before:** Sepal Length ranges from 4.3 to 7.9
**After:** Normalized values range from 0 to 1

**Formula:**
```
Normalized_Value = Original_Value / MAX_VALUE_IN_COLUMN
```

### Example: Normalizing Sepal Length

| Row | Original | MAX | Normalized |
|-----|----------|-----|------------|
| 2 | 5.1 | 7.9 | 5.1/7.9 = 0.646 |
| 3 | 4.9 | 7.9 | 4.9/7.9 = 0.620 |
| 4 | 4.7 | 7.9 | 4.7/7.9 = 0.595 |

### Steps to Normalize in Your Spreadsheet:

1. **Go to Processed Data sheet**
2. **Click cell A2** (first normalized Sepal_Length)
3. **Type this formula:**
   ```
   =Raw_Data!A2/MAX(Raw_Data!$A$2:$A$21)
   ```

   Breaking it down:
   - `Raw_Data!A2` → Get original value from Raw Data sheet, row 2
   - `MAX(Raw_Data!$A$2:$A$21)` → Find the maximum value in that column
   - The `$` signs make it "absolute" so it won't change when you copy the formula

4. **Press Enter**
5. **Copy this formula down** to rows 3-21 (all your data rows)
6. **Repeat for columns B, C, D** (Sepal_Width, Petal_Length, Petal_Width)

### What It Should Look Like:

```
Raw Data (columns A-D):    →    Processed Data (columns A-D):
5.1, 3.5, 1.4, 0.2              0.646, 1.000, 0.227, 0.042
4.9, 3.0, 1.4, 0.2              0.620, 0.857, 0.227, 0.042
7.9, 4.4, 6.9, 2.5              1.000, 1.000, 1.000, 1.000  ← Max values!
```

---

## Part 6: Encode the Classes

Classes in the Iris dataset are text: "Setosa", "Versicolor", "Virginica"
Neural networks need numbers instead.

### Encoding Scheme

```
Setosa     → 0
Versicolor → 1
Virginica  → 2
```

### Simple Encoding (Column E)

1. **Click cell E2** (first encoded class)
2. **Type this formula:**
   ```
   =IF(Raw_Data!E2="Setosa", 0, IF(Raw_Data!E2="Versicolor", 1, 2))
   ```

   This says: "If class is Setosa, put 0. Otherwise, if it's Versicolor, put 1. Otherwise, put 2."

3. **Press Enter**
4. **Copy down to rows 3-21**

### What It Should Look Like:

```
Raw Data (Column E):    →    Processed Data (Column E):
Setosa                        0
Setosa                        0
Versicolor                    1
Versicolor                    1
Virginica                     2
Virginica                     2
```

---

## Part 7: One-Hot Encoding (Optional, but Recommended)

One-hot encoding is better for neural networks. It uses 3 columns instead of 1.

**Example:**
```
Setosa     → [1, 0, 0]
Versicolor → [0, 1, 0]
Virginica  → [0, 0, 1]
```

### Formula for Column F (Setosa_1Hot):
```
=IF(Raw_Data!E2="Setosa", 1, 0)
```

### Formula for Column G (Versicolor_1Hot):
```
=IF(Raw_Data!E2="Versicolor", 1, 0)
```

### Formula for Column H (Virginica_1Hot):
```
=IF(Raw_Data!E2="Virginica", 1, 0)
```

### What It Should Look Like:

```
Raw Data:    →    One-Hot Encoding:
Setosa           1 | 0 | 0
Setosa           1 | 0 | 0
Versicolor       0 | 1 | 0
Versicolor       0 | 1 | 0
Virginica        0 | 0 | 1
Virginica        0 | 0 | 1
```

---

## Part 8: Final Check

Your **Processed Data** sheet should now look like this:

| A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|
| Sepal_Length_Norm | Sepal_Width_Norm | Petal_Length_Norm | Petal_Width_Norm | Class_Encoded | Setosa_1Hot | Versicolor_1Hot | Virginica_1Hot |
| 0.646 | 1.000 | 0.227 | 0.042 | 0 | 1 | 0 | 0 |
| 0.620 | 0.857 | 0.227 | 0.042 | 0 | 1 | 0 | 0 |
| 0.595 | 0.914 | 0.211 | 0.042 | 0 | 1 | 0 | 0 |
| ... | ... | ... | ... | ... | ... | ... | ... |

### Validation Checklist:
- [ ] All normalized values are between 0 and 1
- [ ] Classes are encoded as 0, 1, or 2
- [ ] One-hot encoding has exactly one `1` per row
- [ ] 15-20 rows of data (3 from each class if possible)
- [ ] No error messages in cells

---

## Part 9: Save Your Work

1. **Name the file:** `ANN_Simulation_FirstName_LastName.xlsx`
2. **Save to your computer** (or keep it in Google Drive)
3. **Create a backup** (copy the file)

You now have clean, normalized data ready for the neural network simulation!

---

## Common Mistakes to Avoid

❌ **Mistake 1:** Forgetting the `$` signs in the MAX formula
```
=Raw_Data!A2/MAX(Raw_Data!A$2:$A$21)  ← Wrong
=Raw_Data!A2/MAX(Raw_Data!$A$2:$A$21) ← Correct
```

❌ **Mistake 2:** Using class text instead of encoding
```
Setosa ← Wrong (keep this in Raw Data only)
0 ← Correct (use in Processed Data)
```

❌ **Mistake 3:** One-hot encoding with multiple 1s per row
```
1 | 1 | 0 ← Wrong (should have exactly one 1)
1 | 0 | 0 ← Correct
```

---

## Next Steps

Once Step 1 is complete:
1. ✅ You have normalized features (0-1 range)
2. ✅ You have encoded classes (numbers)
3. ✅ You're ready for **Step 2: Network Design**

In Step 2, you'll create the weight matrices and biases that form your neural network.

**Questions?** Review the INSTRUCTIONS.html or ask your teacher!

---

Great job! You've completed data preparation. This is a crucial first step. 🎉
