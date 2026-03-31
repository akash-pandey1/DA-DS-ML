# ============================================================
#         MATPLOTLIB TUTORIAL FOR DATA VISUALIZATION
#         Simple & Beginner-Friendly | With Teacher Notes
# ============================================================
#
# WHAT IS MATPLOTLIB?
# Matplotlib is a Python library used to draw charts and graphs.
# Think of it as "graph paper" for Python!
#
# HOW TO INSTALL:
#   Open your terminal and type:  pip install matplotlib numpy
#
# CHARTS WE WILL LEARN:
#   1. Line Plot    → shows trends (e.g. temperature over a week)
#   2. Bar Chart    → compares values (e.g. marks in subjects)
#   3. Pie Chart    → shows parts of a whole (e.g. budget breakdown)
#   4. Scatter Plot → shows relationship between two things
#   5. Histogram    → shows how data is spread out
#   6. Multiple Plots in one figure (Subplots)
# ============================================================

import matplotlib.pyplot as plt   # we import as 'plt' to save typing
import numpy as np                # numpy helps us create number lists easily


# ──────────────────────────────────────────────────────────────
# SECTION 1: LINE PLOT
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A line plot connects data points with a line.
#   Best for: showing how something CHANGES over time.
#   Example: daily temperature, monthly sales, exam scores over weeks.
#
# TEACHER NOTE:
#   Ask students: "When would a line chart be better than a bar chart?"
#   Answer: Use lines when data is continuous (time, temperature).
#           Use bars when comparing separate categories (subjects, cities).

print("--- 1. Line Plot ---")

# --- Simple student score data ---
weeks  = [1, 2, 3, 4, 5, 6]          # x-axis: week numbers
scores = [55, 60, 58, 70, 75, 80]    # y-axis: student's score each week

plt.figure(figsize=(7, 4))            # create a blank figure (7 wide, 4 tall in inches)

plt.plot(weeks, scores, color='blue', linewidth=2, marker='o', label='My Score')
# marker='o' puts a circle dot at each data point — helpful for students to see exact values

plt.title('My Weekly Exam Scores')   # always give your chart a title!
plt.xlabel('Week Number')            # label the x-axis
plt.ylabel('Score (out of 100)')     # label the y-axis
plt.legend()                         # shows what each line means
plt.grid(True)                       # adds a background grid — easier to read values

plt.tight_layout()                   # prevents labels from getting cut off
plt.savefig('01_line_plot.png')      # saves the chart as an image file
plt.show()                           # displays the chart on screen

# TEACHER NOTE:
#   The 3 most important things on ANY chart:
#     1. Title  → tells the reader what they're looking at
#     2. Axis labels → tells what the x and y values mean
#     3. Legend → explains what each line/color represents
#   Without these, a chart is confusing!
#
#   marker options: 'o' = circle, 's' = square, '^' = triangle, '*' = star
#   linestyle options: '-' = solid, '--' = dashed, ':' = dotted


# ──────────────────────────────────────────────────────────────
# SECTION 2: BAR CHART
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A bar chart uses rectangular bars to compare values across categories.
#   Best for: comparing things that are separate (not connected by time).
#   Example: marks in different subjects, sales in different cities.
#
# TEACHER NOTE:
#   Bar charts are the most common chart type students will encounter.
#   Emphasize: bars should START at zero, otherwise the chart is misleading!

print("--- 2. Bar Chart ---")

subjects = ['Math', 'Science', 'English', 'History', 'Art']
marks    = [85, 92, 78, 88, 95]

plt.figure(figsize=(7, 4))

# plt.bar(x_categories, y_values, color=...)
bars = plt.bar(subjects, marks, color=['red', 'green', 'blue', 'orange', 'purple'])

plt.title('Marks in Each Subject')
plt.xlabel('Subject')
plt.ylabel('Marks (out of 100)')
plt.ylim(0, 110)      # y-axis starts at 0 and goes to 110 (to leave room for labels)

# Add the number on top of each bar so it's easy to read
for i, mark in enumerate(marks):
    plt.text(i, mark + 1, str(mark), ha='center', fontweight='bold')
    # i = position on x-axis, mark+1 = just above the bar, str(mark) = the number to display

plt.tight_layout()
plt.savefig('02_bar_chart.png')
plt.show()

# TEACHER NOTE:
#   enumerate(marks) gives us both the index (i) and the value (mark)
#   at the same time — useful for loops like this.
#   ha='center' means the text is centered above the bar.
#   Try changing the colors to hex codes like '#FF6B6B' for more control.


# ──────────────────────────────────────────────────────────────
# SECTION 3: PIE CHART
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A pie chart shows how a whole is divided into parts.
#   Best for: showing percentages that ADD UP to 100%.
#   Example: monthly budget, time spent on activities, election results.
#
# TEACHER NOTE:
#   Warning for students: Pie charts are misleading when there are
#   too many slices (more than 5-6). A bar chart is often clearer.
#   Good question to ask: "Do all these values add up to 100%?"

print("--- 3. Pie Chart ---")

categories = ['Food', 'Rent', 'Transport', 'Fun', 'Savings']
amounts    = [30, 40, 10, 12, 8]    # these add up to 100 (%)

plt.figure(figsize=(6, 6))

plt.pie(
    amounts,
    labels=categories,       # labels for each slice
    autopct='%1.0f%%',       # shows the percentage on each slice (e.g. "30%")
    startangle=90,           # rotate so the first slice starts at the top
    colors=['#FF9999', '#66B2FF', '#99FF99', '#FFCC99', '#FF99CC']
)

plt.title('Monthly Budget Breakdown')
plt.savefig('03_pie_chart.png')
plt.show()

# TEACHER NOTE:
#   autopct='%1.0f%%' → formats the percentage label
#     %1.0f = a number with 0 decimal places (e.g. "30" not "30.0")
#     %% = the percent sign (we use %% because % is a special character)
#   startangle=90 → makes the first slice start at the top (12 o'clock)


# ──────────────────────────────────────────────────────────────
# SECTION 4: SCATTER PLOT
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A scatter plot places dots on a chart — one dot per data point.
#   Best for: seeing if there is a RELATIONSHIP between two numbers.
#   Example: study hours vs exam score, height vs weight.
#
# TEACHER NOTE:
#   Introduce the concept of CORRELATION:
#     Positive: both go up together (study hours & score)
#     Negative: one goes up, other goes down (absences & score)
#     None: no pattern at all (shoe size & score)
#   Ask students to look at the dots and describe the pattern.

print("--- 4. Scatter Plot ---")

np.random.seed(5)   # random seed makes sure everyone gets the same "random" numbers

# Create fake student data: study hours and exam scores
study_hours = [2, 3, 4, 4, 5, 5, 6, 7, 7, 8, 8, 9, 10]
exam_scores = [45, 50, 55, 60, 62, 70, 68, 75, 80, 78, 85, 88, 92]

plt.figure(figsize=(7, 4))

plt.scatter(study_hours, exam_scores, color='green', s=80, edgecolors='black')
# s=80 → size of each dot (bigger = easier to see)
# edgecolors='black' → adds a black outline around each dot

plt.title('Study Hours vs Exam Score')
plt.xlabel('Hours Studied Per Day')
plt.ylabel('Exam Score (%)')
plt.grid(True, alpha=0.4)    # alpha=0.4 makes the grid lines slightly transparent

plt.tight_layout()
plt.savefig('04_scatter_plot.png')
plt.show()

# TEACHER NOTE:
#   The pattern here is clear: more study hours = higher score.
#   This is a POSITIVE CORRELATION.
#   In real life data, the pattern is never this perfect — there's always
#   some variation (noise), which is why we need statistics to confirm it.
#   Next step for advanced students: adding a trend line with np.polyfit().


# ──────────────────────────────────────────────────────────────
# SECTION 5: HISTOGRAM
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A histogram looks like a bar chart but is different:
#   - Bar chart compares SEPARATE categories (subjects, cities)
#   - Histogram shows the DISTRIBUTION of ONE number (how spread out it is)
#   The x-axis is split into ranges called "bins".
#   Each bar shows HOW MANY values fall in that range.
#
# TEACHER NOTE:
#   This is a common confusion point — histogram vs bar chart.
#   Use a real example: "Imagine 30 students' marks. How many scored 60-70?
#   How many scored 70-80? That's a histogram."
#   It answers: "Where are MOST of the values clustered?"

print("--- 5. Histogram ---")

np.random.seed(7)
# Simulate 50 students' marks (most cluster around 70, with some spread)
student_marks = np.random.normal(loc=70, scale=10, size=50)
# loc = mean (centre), scale = spread, size = number of students

plt.figure(figsize=(7, 4))

plt.hist(student_marks, bins=10, color='steelblue', edgecolor='white')
# bins=10 → divide the range into 10 groups

# Add a vertical line showing the average (mean)
average = np.mean(student_marks)
plt.axvline(average, color='red', linestyle='--', linewidth=2, label=f'Average: {average:.1f}')

plt.title('Distribution of Student Marks (50 Students)')
plt.xlabel('Marks (%)')
plt.ylabel('Number of Students')
plt.legend()

plt.tight_layout()
plt.savefig('05_histogram.png')
plt.show()

# TEACHER NOTE:
#   np.random.normal(70, 10, 50) creates data that forms a "bell curve"
#   This is called NORMAL DISTRIBUTION — very common in real world data
#   (heights, exam scores, measurement errors all tend to follow this pattern).
#   plt.axvline() draws a vertical reference line — useful for showing
#   the mean, a target value, or a threshold.


# ──────────────────────────────────────────────────────────────
# SECTION 6: SUBPLOTS (MULTIPLE CHARTS IN ONE FIGURE)
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   Sometimes you want to show multiple charts SIDE BY SIDE
#   in one image — like a mini dashboard.
#   plt.subplots(rows, cols) creates a grid of chart areas.
#
# TEACHER NOTE:
#   Think of subplots like a table of charts.
#   subplots(2, 2) = 2 rows × 2 columns = 4 chart spaces.
#   You access each space using axes[row, column] — just like a grid!
#   Row and column numbers START AT 0 (not 1).

print("--- 6. Subplots ---")

fig, axes = plt.subplots(2, 2, figsize=(10, 7))
fig.suptitle('Student Report Card Dashboard', fontsize=14, fontweight='bold')
# fig.suptitle = "super title" — one big title for the whole figure

# ── Top-left [0,0]: Line chart — weekly progress ──
weeks2 = ['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5']
scores2 = [60, 65, 63, 72, 78]
axes[0, 0].plot(weeks2, scores2, 'o-', color='blue', linewidth=2)
axes[0, 0].set_title('Weekly Progress')
axes[0, 0].set_ylabel('Score')
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].tick_params(axis='x', rotation=20)   # rotate x labels so they don't overlap

# ── Top-right [0,1]: Bar chart — subject scores ──
subj = ['Math', 'Sci', 'Eng', 'Art']
scr  = [78, 85, 72, 91]
axes[0, 1].bar(subj, scr, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
axes[0, 1].set_title('Scores by Subject')
axes[0, 1].set_ylabel('Score')
axes[0, 1].set_ylim(0, 105)
for i, v in enumerate(scr):
    axes[0, 1].text(i, v + 1, str(v), ha='center', fontweight='bold')

# ── Bottom-left [1,0]: Histogram — test score distribution ──
test_scores = np.random.normal(75, 10, 80)
axes[1, 0].hist(test_scores, bins=12, color='purple', edgecolor='white', alpha=0.8)
axes[1, 0].set_title('Score Distribution (Class)')
axes[1, 0].set_xlabel('Score')
axes[1, 0].set_ylabel('No. of Students')

# ── Bottom-right [1,1]: Pie chart — pass/fail ──
axes[1, 1].pie(
    [78, 22],
    labels=['Pass', 'Fail'],
    colors=['#4CAF50', '#FF5252'],
    autopct='%1.0f%%',
    startangle=90
)
axes[1, 1].set_title('Pass / Fail Ratio')

plt.tight_layout()   # automatically adjusts spacing so nothing overlaps
plt.savefig('06_subplots_dashboard.png')
plt.show()

# TEACHER NOTE:
#   axes[0, 0] = top-left     axes[0, 1] = top-right
#   axes[1, 0] = bottom-left  axes[1, 1] = bottom-right
#   Each axes object works just like a normal plt chart —
#   just replace plt.title() with axes[r,c].set_title(), etc.
#   tick_params(rotation=20) tilts x-axis labels to prevent overlap.


# ============================================================
# QUICK REFERENCE SUMMARY
# ============================================================
#
#  plt.figure(figsize=(w, h))     → create a blank canvas
#  plt.plot(x, y)                 → line chart
#  plt.bar(x, y)                  → bar chart
#  plt.pie(values, labels=...)    → pie chart
#  plt.scatter(x, y)              → scatter plot
#  plt.hist(data, bins=N)         → histogram
#  plt.subplots(rows, cols)       → multiple charts in one figure
#
#  LABELS (add to EVERY chart!):
#  plt.title('...')               → chart title
#  plt.xlabel('...')              → x-axis label
#  plt.ylabel('...')              → y-axis label
#  plt.legend()                   → shows color/line labels
#  plt.grid(True)                 → background grid
#
#  SAVE & SHOW:
#  plt.tight_layout()             → fixes overlapping labels
#  plt.savefig('name.png')        → save as image file
#  plt.show()                     → display the chart
#
#  WHICH CHART TO USE?
#  Line      → data over time (temperature, stock prices)
#  Bar       → comparing categories (subjects, countries)
#  Pie       → parts of a whole (budget, survey results)
#  Scatter   → relationship between two numbers
#  Histogram → how spread out one number is (marks, heights)
# ============================================================

print("\nDone! Check these files:")
print("  01_line_plot.png")
print("  02_bar_chart.png")
print("  03_pie_chart.png")
print("  04_scatter_plot.png")
print("  05_histogram.png")
print("  06_subplots_dashboard.png")
