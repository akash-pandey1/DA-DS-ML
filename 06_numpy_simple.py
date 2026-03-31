# ============================================================
#         NUMPY TUTORIAL — SIMPLE & BEGINNER FRIENDLY
#         With Teacher Notes | No Prior Knowledge Needed
# ============================================================
#
# WHAT IS NUMPY?
# NumPy stands for "Numerical Python".
# It is a library that makes working with NUMBERS and LISTS
# much faster and easier than regular Python.
#
# Think of it like this:
#   Regular Python list → a basic school bag
#   NumPy array         → a smart organizer with built-in tools
#
# WHY DO WE NEED NUMPY?
#   1. Way FASTER than Python lists for math
#   2. Can do math on a whole list in ONE line (no loops needed!)
#   3. Used by almost every data science library (Pandas, Matplotlib, etc.)
#
# HOW TO INSTALL:
#   pip install numpy
#
# TOPICS COVERED:
#   1. Creating Arrays
#   2. Array Properties (shape, size, dtype)
#   3. Simple Math on Arrays
#   4. Indexing & Slicing (getting specific values)
#   5. Useful Array Functions (sum, mean, max, min, etc.)
#   6. 2D Arrays (like a table/grid)
#   7. Random Numbers
# ============================================================

import numpy as np    # we import numpy as 'np' to save typing

print("NumPy version:", np.__version__)
print("=" * 50)


# ──────────────────────────────────────────────────────────────
# SECTION 1: CREATING ARRAYS
# ──────────────────────────────────────────────────────────────
# WHAT IS AN ARRAY?
#   An array is like a Python list, but designed for math.
#   We use np.array() to create one from a regular list.
#
# TEACHER NOTE:
#   The key difference from a Python list:
#     Python list: [1, 2, 3]         → can hold mixed types (int, str, etc.)
#     NumPy array: np.array([1,2,3]) → all values must be the SAME type
#   This restriction is what makes NumPy so fast!
#   Show both side by side and compare.

print("\n--- 1. Creating Arrays ---")

# --- From a regular Python list ---
marks = np.array([85, 92, 78, 95, 88])
print("Array from list:", marks)
print("Type:", type(marks))         # shows it's a numpy ndarray

# --- Using built-in creation functions ---
zeros    = np.zeros(5)             # array of five 0s
ones     = np.ones(5)              # array of five 1s
counting = np.arange(1, 11)        # like range() → 1, 2, 3 ... 10
evenly   = np.linspace(0, 1, 5)    # 5 evenly spaced values between 0 and 1

print("\nnp.zeros(5)      →", zeros)
print("np.ones(5)       →", ones)
print("np.arange(1, 11) →", counting)
print("np.linspace(0,1,5) →", evenly)

# TEACHER NOTE:
#   np.arange(start, stop) → like Python's range(), stop is EXCLUDED
#   np.linspace(start, stop, n) → includes BOTH endpoints, gives exactly n values
#   These are the two most common ways to make number sequences.
#   np.linspace is great for plotting smooth curves (we use it in Matplotlib).


# ──────────────────────────────────────────────────────────────
# SECTION 2: ARRAY PROPERTIES
# ──────────────────────────────────────────────────────────────
# WHAT ARE PROPERTIES?
#   Every NumPy array has built-in information attached to it.
#   .shape → how many rows and columns it has
#   .size  → total number of elements
#   .dtype → what type of data it holds (int, float, etc.)
#
# TEACHER NOTE:
#   .shape is the most important property — students will use it constantly
#   in data science to check "how big is my data?"
#   Connect to real world: "A class of 30 students with 5 test scores each
#   would be shape (30, 5)"

print("\n--- 2. Array Properties ---")

scores = np.array([72, 85, 90, 68, 77, 95, 88])

print("Array:  ", scores)
print("Shape:  ", scores.shape)     # (7,) means 7 elements, 1 dimension
print("Size:   ", scores.size)      # total count of elements = 7
print("Dtype:  ", scores.dtype)     # int64 = 64-bit integers
print("Dimensions:", scores.ndim)   # 1 = one-dimensional array

# dtype examples
int_array   = np.array([1, 2, 3])          # integers → dtype: int64
float_array = np.array([1.0, 2.5, 3.7])   # floats   → dtype: float64
bool_array  = np.array([True, False, True])# booleans → dtype: bool

print("\nint_array dtype  :", int_array.dtype)
print("float_array dtype:", float_array.dtype)
print("bool_array dtype :", bool_array.dtype)

# TEACHER NOTE:
#   dtype matters because NumPy operations are type-specific.
#   If students mix int and float, NumPy automatically upgrades to float.
#   Example: np.array([1, 2, 3.0]) → dtype float64 (not int)
#   Ask: "Why does the computer care about the type?"
#   Answer: Integers use less memory and run faster than floats.


# ──────────────────────────────────────────────────────────────
# SECTION 3: SIMPLE MATH ON ARRAYS
# ──────────────────────────────────────────────────────────────
# THE BIG IDEA — VECTORIZED OPERATIONS:
#   With a regular Python list, to add 10 to every element
#   you need a for loop. With NumPy, you just write: array + 10
#   NumPy applies the operation to EVERY element automatically.
#   This is called "vectorization" — and it's MUCH faster!
#
# TEACHER NOTE:
#   This is the "aha moment" for most students.
#   Show the Python list version first, then the NumPy version.
#   The NumPy way is not just shorter — it's also ~100x faster
#   on large datasets (you can mention this for advanced students).

print("\n--- 3. Math on Arrays ---")

original = np.array([10, 20, 30, 40, 50])

print("Original:      ", original)
print("Add 5:         ", original + 5)      # adds 5 to EVERY element
print("Subtract 3:    ", original - 3)      # subtracts 3 from every element
print("Multiply by 2: ", original * 2)      # multiplies every element by 2
print("Divide by 10:  ", original / 10)     # divides every element by 10
print("Squared:       ", original ** 2)     # squares every element

print()

# --- Math between two arrays ---
a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print("a =", a)
print("b =", b)
print("a + b =", a + b)     # adds element by element: [11, 22, 33, 44]
print("a * b =", a * b)     # multiplies element by element: [10, 40, 90, 160]
print("b - a =", b - a)     # subtracts element by element: [9, 18, 27, 36]

# TEACHER NOTE:
#   When two arrays are combined (a + b), NumPy pairs them by POSITION:
#   first element + first element, second + second, etc.
#   This only works if both arrays have the SAME size!
#   If sizes differ, NumPy will raise an error.
#   This concept (element-wise operations) is the foundation of all
#   data science math — gradients, feature scaling, loss functions, etc.


# ──────────────────────────────────────────────────────────────
# SECTION 4: INDEXING & SLICING
# ──────────────────────────────────────────────────────────────
# WHAT IS INDEXING?
#   Getting a specific element from an array using its position number.
#   Position numbers start at 0, not 1!
#   This is the same as Python lists — NumPy follows the same rules.
#
# WHAT IS SLICING?
#   Getting a RANGE of elements using start:stop notation.
#   array[2:5] → elements at positions 2, 3, 4 (stop is EXCLUDED)
#
# TEACHER NOTE:
#   The hardest part for beginners is 0-based indexing.
#   Use a classroom analogy: "Row 0, Row 1, Row 2..."
#   A simple trick: "The index is how many steps from the START."

print("\n--- 4. Indexing & Slicing ---")

grades = np.array([55, 60, 72, 85, 90, 78, 95])
#  index:          [0   1   2   3   4   5   6 ]

print("Full array:       ", grades)
print("First element [0]:", grades[0])      # → 55
print("Third element [2]:", grades[2])      # → 72
print("Last element [-1]:", grades[-1])     # → 95  (negative = count from end)
print("Second-last [-2]: ", grades[-2])     # → 78

print()
# --- Slicing ---
print("First 3 [0:3]:    ", grades[0:3])    # → [55, 60, 72]
print("Middle [2:5]:     ", grades[2:5])    # → [72, 85, 90]
print("Last 2 [-2:]:     ", grades[-2:])    # → [78, 95]
print("Skip every 2nd [::2]:", grades[::2]) # → [55, 72, 90, 95]
print("Reversed [::-1]:  ", grades[::-1])   # → reverses the array

print()
# --- Boolean Indexing (filtering) ---
# Get only the grades that are above 75
above_75 = grades[grades > 75]
print("Grades above 75:", above_75)         # → [85, 90, 78, 95]

# TEACHER NOTE:
#   Boolean indexing is incredibly powerful — it's how data filtering works
#   in Pandas too (df[df['score'] > 75]).
#   Explain step by step:
#     Step 1: grades > 75 → [False, False, False, True, True, True, True]
#     Step 2: NumPy picks only the True positions → [85, 90, 78, 95]
#   This is the foundation of data filtering in all of data science!


# ──────────────────────────────────────────────────────────────
# SECTION 5: USEFUL ARRAY FUNCTIONS
# ──────────────────────────────────────────────────────────────
# WHAT ARE THESE?
#   NumPy has many built-in math functions that work on whole arrays.
#   These are the ones students will use most often in data analysis.
#
# TEACHER NOTE:
#   Show students that these are the same stats they calculate by hand
#   in maths class — mean, median, standard deviation — but NumPy does
#   them in one function call on thousands of values instantly.

print("\n--- 5. Useful Array Functions ---")

data = np.array([72, 85, 90, 68, 77, 95, 88, 60, 73, 82])
print("Data:", data)
print()

print("Sum:      ", np.sum(data))            # total of all values
print("Mean:     ", np.mean(data))           # average
print("Median:   ", np.median(data))         # middle value when sorted
print("Min:      ", np.min(data))            # smallest value
print("Max:      ", np.max(data))            # largest value
print("Std Dev:  ", np.std(data).round(2))   # how spread out the values are
print()
print("Index of Min:", np.argmin(data))      # POSITION of the smallest value
print("Index of Max:", np.argmax(data))      # POSITION of the largest value
print()
print("Sorted:   ", np.sort(data))           # returns a sorted copy
print("Rounded:  ", np.round(data / 3, 2))  # rounds each value to 2 decimals
print("Cumulative Sum:", np.cumsum(data))    # running total

# TEACHER NOTE:
#   np.argmin() and np.argmax() return the INDEX, not the value.
#   Example: if max is at position 5, argmax() returns 5.
#   You then use data[5] to get the actual value.
#
#   Standard deviation (.std) measures how SPREAD OUT data is.
#   Low std = values are close together (consistent)
#   High std = values are far apart (inconsistent)
#   Connect to real life: "A class where everyone scores 75-85 has low std.
#   A class where scores range from 40-100 has high std."


# ──────────────────────────────────────────────────────────────
# SECTION 6: 2D ARRAYS (TABLES / GRIDS)
# ──────────────────────────────────────────────────────────────
# WHAT IS A 2D ARRAY?
#   A 2D array is like a table with ROWS and COLUMNS.
#   Think of it like an Excel spreadsheet with numbers.
#   Shape (3, 4) means 3 rows and 4 columns.
#
# TEACHER NOTE:
#   Connect to something students already know: a marks spreadsheet.
#   "Each row = one student. Each column = one subject."
#   This is exactly how Pandas DataFrames store data internally!

print("\n--- 6. 2D Arrays ---")

# 3 students, 4 subject scores each
marks_2d = np.array([
    [85, 90, 78, 92],    # Student 1: Math, Science, English, History
    [70, 65, 88, 75],    # Student 2
    [95, 88, 91, 85]     # Student 3
])

print("2D Array (3 students × 4 subjects):")
print(marks_2d)
print()
print("Shape:", marks_2d.shape)    # (3, 4) → 3 rows, 4 columns
print("Size: ", marks_2d.size)     # 12 total values

print()
# --- Accessing elements: [row, column] ---
print("Student 1, Subject 2 [0,1]:", marks_2d[0, 1])   # → 90
print("Student 3, Subject 4 [2,3]:", marks_2d[2, 3])   # → 85

print()
# --- Getting a whole row or column ---
print("All of Student 2 (row 1):    ", marks_2d[1])         # → [70, 65, 88, 75]
print("All Science scores (col 1):  ", marks_2d[:, 1])      # → [90, 65, 88]
# [:, 1] means "all rows, column 1"

print()
# --- Math on rows and columns ---
print("Average per student (axis=1):", np.mean(marks_2d, axis=1).round(1))
print("Average per subject (axis=0):", np.mean(marks_2d, axis=0).round(1))
# axis=1 → calculate ACROSS columns (gives one result per row)
# axis=0 → calculate ACROSS rows    (gives one result per column)

# TEACHER NOTE:
#   The axis parameter confuses many students.
#   Simple way to explain:
#     axis=0 → collapse the ROWS → result has one value per COLUMN
#     axis=1 → collapse the COLS → result has one value per ROW
#   Visual analogy: axis=0 squashes the table vertically (↓), 
#                   axis=1 squashes it horizontally (→).


# ──────────────────────────────────────────────────────────────
# SECTION 7: RANDOM NUMBERS
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   NumPy can generate random numbers — very useful for:
#   - Creating practice data (fake student scores, temperatures, etc.)
#   - Simulations (rolling a dice 1000 times)
#   - Machine learning (random weight initialization)
#
# TEACHER NOTE:
#   Introduce np.random.seed() — it makes "random" results repeatable.
#   "If we both use seed(42), we'll get the EXACT same random numbers."
#   This is important for reproducibility in science and ML.

print("\n--- 7. Random Numbers ---")

np.random.seed(42)    # setting a seed makes results reproducible

# --- Different random functions ---
rand_float  = np.random.rand(5)             # 5 random floats between 0 and 1
rand_int    = np.random.randint(1, 101, 10) # 10 random integers between 1 and 100
rand_normal = np.random.normal(70, 10, 8)   # 8 values with mean=70, spread=10

print("Random floats (0–1):    ", rand_float.round(3))
print("Random integers (1–100):", rand_int)
print("Normal distribution:    ", rand_normal.round(1))

print()
# --- Practical example: simulate 30 students' exam scores ---
np.random.seed(7)
class_scores = np.random.normal(loc=72, scale=12, size=30)
class_scores = np.clip(class_scores, 0, 100)   # no score below 0 or above 100
class_scores = class_scores.round(0).astype(int)

print("Simulated class scores (30 students):")
print(class_scores)
print(f"\nClass Average: {np.mean(class_scores):.1f}")
print(f"Highest Score: {np.max(class_scores)}")
print(f"Lowest Score:  {np.min(class_scores)}")
print(f"Passed (≥40):  {np.sum(class_scores >= 40)} out of 30")

# TEACHER NOTE:
#   np.random.normal(mean, std, size) → generates a "bell curve" dataset
#   np.clip(array, min, max) → limits values to a valid range
#   np.sum(condition) → counts how many values match the condition
#     (True = 1, False = 0, so summing booleans gives a count)
#   This simulation technique is called Monte Carlo simulation in statistics!


# ============================================================
# QUICK REFERENCE SUMMARY
# ============================================================
#
# CREATE ARRAYS:
#   np.array([1, 2, 3])           → from a Python list
#   np.zeros(n)                   → n zeros
#   np.ones(n)                    → n ones
#   np.arange(start, stop)        → like range()
#   np.linspace(start, stop, n)   → n evenly spaced values
#
# ARRAY INFO:
#   arr.shape   → dimensions (rows, cols)
#   arr.size    → total number of elements
#   arr.dtype   → data type (int64, float64, etc.)
#
# MATH:
#   arr + 5, arr * 2, arr ** 2    → math on every element
#   a + b, a * b                  → element-wise between two arrays
#
# SLICING:
#   arr[0]       → first element
#   arr[-1]      → last element
#   arr[2:5]     → elements at positions 2, 3, 4
#   arr[arr > 5] → only elements greater than 5 (filtering)
#
# 2D ARRAYS:
#   arr[row, col]   → single element
#   arr[1]          → entire row 1
#   arr[:, 2]       → entire column 2
#   np.mean(arr, axis=0) → mean per column
#   np.mean(arr, axis=1) → mean per row
#
# STATISTICS:
#   np.sum / np.mean / np.median / np.min / np.max / np.std
#   np.argmin / np.argmax  → index of min/max
#   np.sort                → sorted copy
#
# RANDOM:
#   np.random.seed(n)              → make results reproducible
#   np.random.rand(n)              → floats between 0 and 1
#   np.random.randint(low, high, n)→ random integers
#   np.random.normal(mean, std, n) → bell curve data
# ============================================================

print("\n✅ NumPy Simple Tutorial Complete!")
