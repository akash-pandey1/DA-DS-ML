# ============================================================
#         NUMPY TUTORIAL — INTERMEDIATE TO ADVANCED
#         Instructor Notes Included | Builds on Simple File
# ============================================================
#
# PREREQUISITES:
#   Complete 06_numpy_simple.py first!
#   You should already know: arrays, indexing, basic math, 2D arrays.
#
# WHAT WE COVER HERE:
#   1.  Broadcasting          → math between arrays of different shapes
#   2.  Reshaping & Stacking  → changing the structure of arrays
#   3.  Advanced Indexing     → fancy indexing, multi-condition filters
#   4.  Linear Algebra        → dot products, matrix operations
#   5.  Statistical Functions → percentiles, histogram bins, correlation
#   6.  String & Structured Arrays → non-numeric data in NumPy
#   7.  Performance           → why NumPy beats Python loops
#   8.  Real-World Project    → student grade analysis system
#
# TEACHER NOTE:
#   This file is for students who understand the basics and are
#   ready to see how NumPy is used in real data science workflows.
#   Every section connects to a practical use case.
# ============================================================

import numpy as np
import time                 # we'll use this to measure speed

print("NumPy version:", np.__version__)
print("=" * 55)


# ──────────────────────────────────────────────────────────────
# SECTION 1: BROADCASTING
# ──────────────────────────────────────────────────────────────
# WHAT IS BROADCASTING?
#   Broadcasting is NumPy's rule for doing math between arrays
#   of DIFFERENT shapes — without copying data.
#   Example: adding a single number to a 2D array, or adding
#   a 1D array to each row of a 2D array.
#
# TEACHER NOTE:
#   This is one of the most powerful (and confusing) NumPy concepts.
#   Start with the simplest case (scalar + array), then build up.
#   The golden rule: "NumPy stretches smaller arrays to match larger ones,
#   but only if the dimensions are compatible."

print("\n--- 1. Broadcasting ---")

# --- Case 1: Scalar + Array (simplest) ---
scores = np.array([60, 72, 85, 90, 78])
bonus  = 5                               # a single number (scalar)
print("Original scores:", scores)
print("After +5 bonus: ", scores + bonus)
# NumPy "broadcasts" the 5 to match the shape (5,) → adds to each element

# --- Case 2: 1D array added to each ROW of a 2D array ---
marks_2d = np.array([
    [70, 80, 65],    # Student 1: Math, Science, English
    [85, 75, 90],    # Student 2
    [60, 70, 55]     # Student 3
])
# Teacher grading policy: add [5, 3, 2] bonus marks to Math, Science, English
subject_bonus = np.array([5, 3, 2])   # shape (3,)

print("\nOriginal 2D marks:\n", marks_2d)
print("Subject bonus:", subject_bonus)
print("After bonus:\n", marks_2d + subject_bonus)
# subject_bonus is "broadcast" across all 3 rows automatically

# --- Case 3: Column vector changes each column ---
attendance_bonus = np.array([[2], [5], [0]])  # shape (3, 1) — one per student
print("\nAttendance bonus (per student):\n", attendance_bonus)
print("After attendance bonus:\n", marks_2d + attendance_bonus)
# Each student's bonus is added to ALL their subjects

# TEACHER NOTE:
#   Broadcasting rules (simplified):
#     1. Shapes are compared from the RIGHT side
#     2. Dimensions must either match OR one of them must be 1
#     shape (3,3) + shape (3,)  → OK  (3 matches 3)
#     shape (3,3) + shape (3,1) → OK  (1 gets stretched to 3)
#     shape (3,3) + shape (2,)  → ERROR (2 ≠ 3 and neither is 1)
#   Practical use: normalizing data (subtract mean, divide by std)
#                  is almost always done with broadcasting.


# ──────────────────────────────────────────────────────────────
# SECTION 2: RESHAPING & STACKING
# ──────────────────────────────────────────────────────────────
# WHY DO WE RESHAPE?
#   Sometimes data arrives in the wrong shape for our calculation.
#   Reshaping changes the dimensions WITHOUT changing the data.
#   Rule: the total number of elements must stay the same.
#   (3, 4) → 12 elements. Can reshape to (12,), (2,6), (4,3), (1,12) etc.
#
# TEACHER NOTE:
#   A very common reshape in machine learning:
#   Images are stored as (28, 28) pixel grids.
#   Before feeding to a model, we flatten to (784,) — reshape does this.

print("\n--- 2. Reshaping & Stacking ---")

flat = np.arange(1, 13)          # [1, 2, 3, ..., 12]
print("Original (flat):", flat)
print("Shape:", flat.shape)       # (12,)

grid_3x4 = flat.reshape(3, 4)    # turn into 3 rows × 4 columns
grid_2x6 = flat.reshape(2, 6)    # turn into 2 rows × 6 columns
flat_back = grid_3x4.flatten()   # flatten back to 1D

print("\nReshaped to (3, 4):\n", grid_3x4)
print("\nReshaped to (2, 6):\n", grid_2x6)
print("\nFlattened back:", flat_back)

# Shortcut: use -1 and let NumPy calculate one dimension automatically
auto = flat.reshape(4, -1)       # 4 rows, NumPy figures out columns = 3
print("\nReshape(4, -1) — NumPy calculates cols:\n", auto)

print()
# --- Stacking arrays together ---
class_a = np.array([85, 90, 78])
class_b = np.array([70, 65, 88])

# Vertical stack → stacks as rows (adds more rows)
vstack = np.vstack([class_a, class_b])
print("vstack (vertical):\n", vstack)     # shape: (2, 3)

# Horizontal stack → stacks side by side (adds more columns)
hstack = np.hstack([class_a, class_b])
print("hstack (horizontal):", hstack)     # shape: (6,)

# --- Adding a new dimension ---
row = np.array([1, 2, 3])
col = row[:, np.newaxis]             # np.newaxis adds a dimension
print("\nOriginal shape:", row.shape) # (3,)
print("After newaxis: ", col.shape)  # (3, 1)  ← now a column vector

# TEACHER NOTE:
#   reshape(-1, 1) and [:, np.newaxis] both convert a 1D array to a column vector.
#   This is essential in machine learning where sklearn expects shape (n_samples, n_features).
#   np.vstack is like adding rows to a spreadsheet.
#   np.hstack is like adding columns to a spreadsheet.


# ──────────────────────────────────────────────────────────────
# SECTION 3: ADVANCED INDEXING
# ──────────────────────────────────────────────────────────────
# WHAT IS FANCY INDEXING?
#   Instead of slicing with ranges (arr[2:5]), we can index
#   with a LIST of specific positions we want.
#   This lets us pick non-consecutive elements in any order.
#
# TEACHER NOTE:
#   This section builds directly on the simple file's indexing section.
#   Multi-condition filtering is used CONSTANTLY in data analysis —
#   it's essentially SQL WHERE clauses for arrays.

print("\n--- 3. Advanced Indexing ---")

test_scores = np.array([45, 82, 67, 91, 55, 73, 88, 60, 79, 95])
#   index:               0   1   2   3   4   5   6   7   8   9

# --- Fancy indexing: pick specific positions by index list ---
selected = test_scores[[1, 3, 6, 9]]      # get positions 1, 3, 6, 9
print("Fancy index [1,3,6,9]:", selected) # → [82, 91, 88, 95]

# --- Multi-condition filtering ---
# Find scores that are BOTH above 60 AND below 90
mid_range = test_scores[(test_scores > 60) & (test_scores < 90)]
print("Scores between 60 and 90:", mid_range)

# Find scores that are below 50 OR above 85
extreme = test_scores[(test_scores < 50) | (test_scores > 85)]
print("Scores below 50 or above 85:", extreme)

# --- np.where — conditional replacement ---
# Grade everyone: 'Pass' if ≥50, else 'Fail'
result = np.where(test_scores >= 50, 'Pass', 'Fail')
print("Pass/Fail:", result)

# Replace low scores with the minimum passing mark
adjusted = np.where(test_scores < 50, 50, test_scores)
print("Original:  ", test_scores)
print("Adjusted:  ", adjusted)   # scores below 50 become 50

# --- np.where to find indices that match a condition ---
top_indices = np.where(test_scores > 80)
print("Indices of scores > 80:", top_indices[0])    # np.where returns a tuple

# TEACHER NOTE:
#   np.where(condition, value_if_true, value_if_false)
#   Think of it as a vectorized if-else — applies the condition to every element.
#   np.where(condition) with ONE argument returns indices where condition is True —
#   this is different from the 3-argument version!
#   & = AND,  | = OR,  ~ = NOT  (use these, not Python's 'and'/'or' with arrays)


# ──────────────────────────────────────────────────────────────
# SECTION 4: LINEAR ALGEBRA
# ──────────────────────────────────────────────────────────────
# WHY DO WE NEED THIS?
#   Linear algebra (vectors, matrices) is the mathematical backbone
#   of machine learning, computer graphics, and data science.
#   NumPy makes it easy with np.dot(), np.linalg, and the @ operator.
#
# TEACHER NOTE:
#   If students haven't done linear algebra yet, focus on:
#     - dot product = multiply matching elements and sum them up
#     - matrix multiplication = rows × columns
#   For advanced students: mention that neural networks are essentially
#   chains of matrix multiplications.

print("\n--- 4. Linear Algebra ---")

# --- Dot product of two 1D arrays (weighted average) ---
weights = np.array([0.3, 0.3, 0.4])         # weights for 3 exams (sum = 1.0)
exam_results = np.array([80, 75, 90])        # scores in 3 exams

weighted_avg = np.dot(weights, exam_results)  # = 0.3×80 + 0.3×75 + 0.4×90
print("Exam scores:", exam_results)
print("Weights:    ", weights)
print("Weighted average:", weighted_avg)

print()
# --- Matrix multiplication with @ operator ---
A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

product = A @ B            # @ is the matrix multiplication operator (Python 3.5+)
print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("A @ B:\n", product)

print()
# --- Common linear algebra operations ---
matrix = np.array([[4, 7],
                   [2, 6]])

print("Matrix:\n", matrix)
print("Transpose:\n", matrix.T)                         # swap rows and columns
print("Determinant:", np.linalg.det(matrix).round(2))   # scalar that describes the matrix
print("Inverse:\n", np.linalg.inv(matrix).round(3))     # A × A_inv = Identity matrix

# Eigenvalues and eigenvectors (advanced)
eigenvalues, eigenvectors = np.linalg.eig(matrix)
print("\nEigenvalues:", eigenvalues.round(3))

# TEACHER NOTE:
#   Transpose (.T) swaps rows and columns — used constantly in ML.
#   The @ operator (matrix multiply) was added in Python 3.5 specifically
#   because NumPy users needed it so often.
#   np.dot(A, B) and A @ B do the same thing for 2D arrays.
#   The @ operator is preferred in modern code — it's cleaner.


# ──────────────────────────────────────────────────────────────
# SECTION 5: STATISTICAL FUNCTIONS
# ──────────────────────────────────────────────────────────────
# WHAT WE COVER:
#   Beyond mean/median/std, NumPy has more statistical tools:
#   percentiles, variance, correlation, histogram counting.
#   These are used directly in data analysis and ML preprocessing.
#
# TEACHER NOTE:
#   Percentiles are the most practically useful concept here.
#   Connect to real life: "If you scored in the 90th percentile,
#   you scored higher than 90% of test takers."
#   Also introduce normalization — a critical ML preprocessing step.

print("\n--- 5. Statistical Functions ---")

np.random.seed(10)
data = np.random.normal(loc=70, scale=15, size=100)   # 100 exam scores
data = np.clip(data, 0, 100).round(1)

print(f"Dataset: 100 student scores")
print(f"Mean:    {np.mean(data):.2f}")
print(f"Median:  {np.median(data):.2f}")
print(f"Std Dev: {np.std(data):.2f}")
print(f"Variance:{np.var(data):.2f}")    # std squared

print()
# --- Percentiles ---
p25 = np.percentile(data, 25)    # Q1: 25% of students scored below this
p50 = np.percentile(data, 50)    # Q2: same as median
p75 = np.percentile(data, 75)    # Q3: 75% of students scored below this
p90 = np.percentile(data, 90)    # top 10% threshold

print(f"25th percentile (Q1): {p25:.1f}")
print(f"50th percentile (Q2): {p50:.1f}")
print(f"75th percentile (Q3): {p75:.1f}")
print(f"90th percentile:      {p90:.1f}")
print(f"IQR (Q3 - Q1):        {p75 - p25:.1f}")  # Interquartile Range

print()
# --- Normalization (Min-Max Scaling) ---
# Scales all values to the range [0, 1]
normalized = (data - np.min(data)) / (np.max(data) - np.min(data))
print(f"Original range: {np.min(data):.1f} – {np.max(data):.1f}")
print(f"Normalized range: {np.min(normalized):.2f} – {np.max(normalized):.2f}")

# --- Standardization (Z-score Scaling) ---
# Centers data at 0 with std = 1
standardized = (data - np.mean(data)) / np.std(data)
print(f"\nStandardized mean:    {np.mean(standardized):.4f}  (≈ 0)")
print(f"Standardized std dev: {np.std(standardized):.4f}   (≈ 1)")

print()
# --- Correlation between two arrays ---
study_hours = np.array([2, 3, 4, 5, 6, 7, 8, 9, 10, 4, 3, 6])
exam_marks  = np.array([45, 55, 60, 65, 72, 78, 85, 90, 92, 58, 50, 70])

corr_matrix = np.corrcoef(study_hours, exam_marks)
print(f"Correlation (study hours vs marks): {corr_matrix[0, 1]:.3f}")
# 0 to 1 = positive, 0 = no relation, -1 to 0 = negative

# TEACHER NOTE:
#   Normalization (0 to 1) and Standardization (mean=0, std=1) are
#   CRITICAL steps in machine learning before training any model.
#   Without these, features with larger scales dominate the model.
#   Example: "Age (0–80)" vs "Salary (10000–200000)" — salary would
#   completely overpower age without scaling.
#   np.corrcoef returns a 2x2 MATRIX; [0,1] or [1,0] gives the correlation.


# ──────────────────────────────────────────────────────────────
# SECTION 6: WORKING WITH MISSING VALUES (NaN)
# ──────────────────────────────────────────────────────────────
# WHAT IS NaN?
#   NaN stands for "Not a Number" — it represents a MISSING value.
#   In real datasets, some values are always missing (student absent,
#   sensor malfunction, survey question skipped, etc.)
#   Regular functions like np.mean() return NaN if any NaN is present!
#   NumPy has "nan-safe" versions that ignore missing values.
#
# TEACHER NOTE:
#   This is where real-world data differs from textbook data.
#   Always check for NaN before analysis — it causes silent errors.
#   Pandas handles NaN more gracefully, but NumPy nan-functions are
#   still useful to know.

print("\n--- 6. Handling Missing Values (NaN) ---")

scores_with_missing = np.array([85, np.nan, 72, 90, np.nan, 78, 88])
print("Scores with missing values:", scores_with_missing)

# Regular functions fail silently
print("\nnp.mean() with NaN: ", np.mean(scores_with_missing))   # returns NaN!

# nan-safe versions ignore the NaN values
print("np.nanmean():       ", np.nanmean(scores_with_missing).round(2))
print("np.nansum():        ", np.nansum(scores_with_missing))
print("np.nanmax():        ", np.nanmax(scores_with_missing))
print("np.nanmin():        ", np.nanmin(scores_with_missing))

# --- Finding and handling NaN ---
nan_mask = np.isnan(scores_with_missing)
print("\nWhere is NaN?:   ", nan_mask)
print("Count of NaN:    ", np.sum(nan_mask))

# Replace NaN with the mean of the other values
mean_score = np.nanmean(scores_with_missing)
filled = np.where(np.isnan(scores_with_missing), mean_score, scores_with_missing)
print("After filling NaN with mean:", filled.round(1))

# TEACHER NOTE:
#   np.isnan() returns a boolean array — True where the value is NaN.
#   The pattern: np.where(np.isnan(arr), replacement, arr) is the
#   standard NumPy way to fill missing values (called "imputation").
#   In Pandas: df.fillna(df.mean()) does the same thing more elegantly.


# ──────────────────────────────────────────────────────────────
# SECTION 7: PERFORMANCE — NUMPY VS PYTHON LOOPS
# ──────────────────────────────────────────────────────────────
# WHY IS NUMPY FASTER?
#   Python loops are slow because Python checks the type of each
#   value on every iteration. NumPy skips this by storing all values
#   as the SAME type in contiguous memory — much faster to process.
#
# TEACHER NOTE:
#   This section is a great "wow moment" — students can see the speed
#   difference with their own eyes. Run it and show the output.
#   On 1 million numbers, NumPy is typically 100–300× faster.

print("\n--- 7. Performance: NumPy vs Python Loops ---")

N = 1_000_000    # one million numbers

# --- Python list approach ---
python_list = list(range(N))

start = time.time()
python_result = sum([x * 2 for x in python_list])
python_time   = time.time() - start

# --- NumPy array approach ---
numpy_array = np.arange(N)

start = time.time()
numpy_result = np.sum(numpy_array * 2)
numpy_time   = time.time() - start

print(f"Python loop result: {python_result:,}")
print(f"NumPy result:       {numpy_result:,}")
print(f"\nPython time: {python_time:.4f} seconds")
print(f"NumPy time:  {numpy_time:.4f} seconds")
speedup = python_time / numpy_time if numpy_time > 0 else float('inf')
print(f"NumPy is ~{speedup:.0f}× faster!")

# TEACHER NOTE:
#   The speedup varies by machine (50x to 300x is typical).
#   Key insight: "When you write arr * 2, the loop still happens —
#   but it happens inside NumPy's C code, not Python's interpreter."
#   This is called "vectorized computation" and it's the reason
#   NumPy is the foundation of ALL scientific Python.


# ──────────────────────────────────────────────────────────────
# SECTION 8: REAL-WORLD PROJECT — GRADE ANALYSIS SYSTEM
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   This section brings everything together in one realistic project.
#   We simulate a school grade analysis — a task any data analyst might do.
#   Walk students through this step by step, asking them to predict
#   each output before running it.

print("\n--- 8. Real-World Project: Grade Analysis System ---")
print("=" * 55)

np.random.seed(99)

# --- Setup: 5 classes, 30 students each, 4 subjects ---
n_students  = 30
n_subjects  = 4
n_classes   = 5
subject_names = ['Math', 'Science', 'English', 'History']
class_names   = ['Class A', 'Class B', 'Class C', 'Class D', 'Class E']

# Generate all grades as a 3D array: (classes, students, subjects)
all_grades = np.random.normal(
    loc=70, scale=12,
    size=(n_classes, n_students, n_subjects)
)
all_grades = np.clip(all_grades, 0, 100).round(0).astype(int)

print(f"Data shape: {all_grades.shape}")
print(f"  → {n_classes} classes × {n_students} students × {n_subjects} subjects\n")

# --- School-level statistics ---
print("SCHOOL-WIDE STATISTICS")
print("-" * 40)
overall_mean = np.mean(all_grades)
overall_std  = np.std(all_grades)
print(f"Overall Average: {overall_mean:.1f}")
print(f"Overall Std Dev: {overall_std:.1f}")
print(f"Highest Score:   {np.max(all_grades)}")
print(f"Lowest Score:    {np.min(all_grades)}")

# --- Subject averages across the whole school ---
print("\nSUBJECT AVERAGES (all classes)")
print("-" * 40)
# all_grades shape: (5, 30, 4)
# mean over axis 0 (classes) and axis 1 (students) → one value per subject
subject_avg = np.mean(all_grades, axis=(0, 1))
for name, avg in zip(subject_names, subject_avg):
    bar = '█' * int(avg / 5)    # simple text bar chart
    print(f"  {name:<10}: {avg:5.1f}  {bar}")

# --- Class averages ---
print("\nCLASS AVERAGES (all subjects combined)")
print("-" * 40)
class_avg = np.mean(all_grades, axis=(1, 2))   # mean over students and subjects
for name, avg in zip(class_names, class_avg):
    bar = '█' * int(avg / 5)
    print(f"  {name}: {avg:.1f}  {bar}")
best_class = class_names[np.argmax(class_avg)]
print(f"\n  🏆 Best performing class: {best_class}")

# --- Identify failing students (average < 50) ---
print("\nFAILING STUDENTS (average below 50)")
print("-" * 40)
student_avgs = np.mean(all_grades, axis=2)    # shape: (5, 30) — avg per student
fail_count_total = 0
for c, class_name in enumerate(class_names):
    failing = np.where(student_avgs[c] < 50)[0]
    fail_count_total += len(failing)
    if len(failing) > 0:
        print(f"  {class_name}: {len(failing)} student(s) at risk → Students {failing + 1}")
    else:
        print(f"  {class_name}: ✅ No failing students")
print(f"\n  Total at-risk students: {fail_count_total}")

# --- Top scorer in each class ---
print("\nTOP SCORER PER CLASS")
print("-" * 40)
for c, class_name in enumerate(class_names):
    top_idx = np.argmax(student_avgs[c])
    top_avg = student_avgs[c][top_idx]
    print(f"  {class_name}: Student {top_idx + 1} — Average {top_avg:.1f}")

# --- Grade distribution (letter grades) ---
print("\nSCHOOL-WIDE GRADE DISTRIBUTION")
print("-" * 40)
flat_scores = all_grades.flatten()
grade_A = np.sum(flat_scores >= 80)
grade_B = np.sum((flat_scores >= 65) & (flat_scores < 80))
grade_C = np.sum((flat_scores >= 50) & (flat_scores < 65))
grade_D = np.sum(flat_scores < 50)
total   = flat_scores.size

print(f"  A (80–100): {grade_A:4d} scores  ({grade_A/total*100:.1f}%)")
print(f"  B (65–79):  {grade_B:4d} scores  ({grade_B/total*100:.1f}%)")
print(f"  C (50–64):  {grade_C:4d} scores  ({grade_C/total*100:.1f}%)")
print(f"  D (0–49):   {grade_D:4d} scores  ({grade_D/total*100:.1f}%)")

# TEACHER NOTE:
#   This project uses 3D arrays — a new concept.
#   axis=(0, 1) means "collapse both the class and student dimensions".
#   .flatten() turns any N-dimensional array into a 1D array.
#   This kind of analysis (school-wide, per-class, per-student) is exactly
#   what data analysts do in education technology companies.
#   Ask students: "How would you find the subject with the MOST failures?"


# ============================================================
# ADVANCED NUMPY CHEAT SHEET
# ============================================================
#
# BROADCASTING:
#   arr + 5              → scalar to every element
#   arr_2d + arr_1d      → 1D applied to each row
#   arr_2d + col_vector  → column vector applied to each column
#
# RESHAPING:
#   arr.reshape(r, c)    → change to r rows, c columns
#   arr.reshape(4, -1)   → NumPy calculates the missing dimension
#   arr.flatten()        → collapse to 1D
#   arr[:, np.newaxis]   → add a new column dimension
#   np.vstack([a, b])    → stack as rows
#   np.hstack([a, b])    → stack side by side
#
# ADVANCED INDEXING:
#   arr[[0, 2, 5]]           → fancy indexing by list of indices
#   arr[(arr>60) & (arr<90)] → multi-condition filter
#   np.where(cond, a, b)     → element-wise if-else
#   np.where(cond)           → indices where condition is True
#
# LINEAR ALGEBRA:
#   np.dot(a, b)  or  a @ b  → dot product / matrix multiplication
#   matrix.T                 → transpose
#   np.linalg.inv(matrix)    → inverse
#   np.linalg.det(matrix)    → determinant
#   np.linalg.eig(matrix)    → eigenvalues and eigenvectors
#
# STATISTICS:
#   np.percentile(arr, 25)          → Q1
#   np.var(arr)                     → variance
#   np.corrcoef(a, b)[0,1]         → correlation
#   (arr - arr.min()) / (arr.max() - arr.min())  → normalize 0–1
#   (arr - arr.mean()) / arr.std()               → standardize
#
# NaN HANDLING:
#   np.isnan(arr)       → boolean mask of NaN positions
#   np.nanmean(arr)     → mean ignoring NaN
#   np.nansum / nanmax / nanmin / nanstd → nan-safe versions
#
# 3D ARRAYS:
#   arr.shape = (pages, rows, cols)
#   np.mean(arr, axis=(0,1)) → mean over first two dimensions
#   arr.flatten()            → always gives a 1D result
# ============================================================

print("\n✅ Advanced NumPy Tutorial Complete!")
