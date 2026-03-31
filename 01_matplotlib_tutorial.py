# ============================================================
#         MATPLOTLIB TUTORIAL FOR DATA VISUALIZATION
#         Instructor Notes Included | Beginner to Intermediate
# ============================================================
#
# WHAT IS MATPLOTLIB?
# -------------------
# Matplotlib is the most widely used Python library for creating
# static, animated, and interactive plots. It gives you full
# control over every element of a figure.
#
# INSTALL: pip install matplotlib numpy
#
# TOPICS COVERED:
#   1. Line Plot
#   2. Bar Chart (Vertical & Horizontal)
#   3. Pie Chart
#   4. Scatter Plot
#   5. Histogram
#   6. Box Plot
#   7. Subplots (Multiple plots in one figure)
#   8. Customization (colors, labels, legends, styles)
# ============================================================

import matplotlib.pyplot as plt
import numpy as np

# ──────────────────────────────────────────────────────────────
# SECTION 1: LINE PLOT
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Line plots are best for showing TRENDS over time or continuous data.
#   Ask students: "When would you use a line chart vs a bar chart?"
#   Answer: Line = continuous/time data. Bar = categorical comparison.

print("Showing: 1. Line Plot")

x = np.linspace(0, 10, 100)        # 100 evenly spaced values from 0 to 10
y_sin = np.sin(x)                  # sine wave
y_cos = np.cos(x)                  # cosine wave

plt.figure(figsize=(8, 4))         # figure size in inches (width, height)
plt.plot(x, y_sin, color='blue', linewidth=2, linestyle='-', label='sin(x)')
plt.plot(x, y_cos, color='red',  linewidth=2, linestyle='--', label='cos(x)')

# Labels and Titles — ALWAYS add these in real charts!
plt.title('Line Plot: Sine and Cosine Waves', fontsize=14, fontweight='bold')
plt.xlabel('X values (0 to 10)')
plt.ylabel('Y values (-1 to 1)')
plt.legend()                        # shows the label= text we set above
plt.grid(True, alpha=0.3)           # subtle grid, alpha controls transparency
plt.tight_layout()
plt.savefig('01_line_plot.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   Key parameters to highlight:
#     linestyle = '-' (solid), '--' (dashed), ':' (dotted), '-.' (dash-dot)
#     color     = named colors, hex codes (#FF5733), or RGB tuples
#     alpha     = transparency (0=invisible, 1=fully opaque)
#     linewidth = thickness of the line


# ──────────────────────────────────────────────────────────────
# SECTION 2: BAR CHART (VERTICAL & HORIZONTAL)
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Bar charts compare quantities across CATEGORIES.
#   Vertical bars = plt.bar()   → good for most comparisons
#   Horizontal bars = plt.barh() → better when category names are long

print("Showing: 2. Bar Chart")

subjects = ['Math', 'Science', 'English', 'History', 'Art']
scores   = [85, 92, 78, 88, 95]
colors   = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']

fig, axes = plt.subplots(1, 2, figsize=(12, 5))  # 1 row, 2 columns

# --- Vertical Bar ---
axes[0].bar(subjects, scores, color=colors, edgecolor='black', linewidth=0.8)
axes[0].set_title('Student Scores by Subject', fontweight='bold')
axes[0].set_xlabel('Subjects')
axes[0].set_ylabel('Score (out of 100)')
axes[0].set_ylim(0, 110)            # Y axis from 0 to 110
# Add value labels ON TOP of each bar
for i, score in enumerate(scores):
    axes[0].text(i, score + 1, str(score), ha='center', va='bottom', fontweight='bold')

# --- Horizontal Bar ---
axes[1].barh(subjects, scores, color=colors, edgecolor='black', linewidth=0.8)
axes[1].set_title('Same Data — Horizontal Bars', fontweight='bold')
axes[1].set_xlabel('Score (out of 100)')
axes[1].set_xlim(0, 115)

plt.tight_layout()
plt.savefig('02_bar_chart.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   axes[0].text(x, y, "text") → adds text anywhere on the chart
#   ha = horizontal alignment: 'center', 'left', 'right'
#   va = vertical alignment:   'bottom', 'top', 'center'


# ──────────────────────────────────────────────────────────────
# SECTION 3: PIE CHART
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Pie charts show PROPORTIONS of a whole (should sum to 100%).
#   Warning: Avoid pie charts with more than 5-6 slices — they get cluttered.
#   Better alternative for many categories: use a bar chart.

print("Showing: 3. Pie Chart")

categories = ['Food', 'Rent', 'Transport', 'Entertainment', 'Savings']
expenses   = [30, 40, 10, 12, 8]       # percentages — should sum to 100
explode    = (0, 0.08, 0, 0, 0.08)     # "explode" (pull out) Rent and Savings slices
colors_pie = ['#FF9999', '#66B2FF', '#99FF99', '#FFCC99', '#FF99CC']

plt.figure(figsize=(7, 7))
wedges, texts, autotexts = plt.pie(
    expenses,
    labels=categories,
    explode=explode,
    colors=colors_pie,
    autopct='%1.1f%%',      # shows percentage like "30.0%"
    startangle=90,          # rotate so first slice starts at top
    shadow=True             # adds a subtle drop shadow
)

# Make percentage text bold
for autotext in autotexts:
    autotext.set_fontweight('bold')

plt.title('Monthly Budget Breakdown', fontsize=14, fontweight='bold')
plt.savefig('03_pie_chart.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   explode = tuple with a value for each slice
#   0 = normal position, 0.1 = pulled out slightly
#   autopct formats the percentage label on each slice


# ──────────────────────────────────────────────────────────────
# SECTION 4: SCATTER PLOT
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Scatter plots show the RELATIONSHIP between two numeric variables.
#   Ask students: "What does a cluster of points in the top-right mean?"
#   It means both X and Y values are high → positive correlation.

print("Showing: 4. Scatter Plot")

np.random.seed(42)                      # seed = reproducible random numbers
study_hours = np.random.uniform(1, 10, 50)
exam_scores = study_hours * 8 + np.random.normal(0, 5, 50)   # score ≈ hours × 8 + noise

# Color points by score (colormap)
plt.figure(figsize=(8, 5))
scatter = plt.scatter(
    study_hours, exam_scores,
    c=exam_scores,          # color determined by exam_scores value
    cmap='RdYlGn',          # colormap: Red=low, Yellow=mid, Green=high
    s=80,                   # size of each dot (in points²)
    alpha=0.7,
    edgecolors='black',
    linewidths=0.5
)

plt.colorbar(scatter, label='Exam Score')  # adds a color legend bar
plt.title('Study Hours vs Exam Scores', fontsize=14, fontweight='bold')
plt.xlabel('Hours Studied per Week')
plt.ylabel('Exam Score (%)')
plt.grid(True, alpha=0.3)

# Add a TREND LINE using numpy polyfit
m, b = np.polyfit(study_hours, exam_scores, 1)   # 1 = linear (degree 1)
x_line = np.linspace(1, 10, 100)
plt.plot(x_line, m * x_line + b, 'r--', linewidth=2, label=f'Trend: y={m:.1f}x+{b:.1f}')
plt.legend()

plt.tight_layout()
plt.savefig('04_scatter_plot.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   np.polyfit(x, y, degree) → fits a polynomial; degree=1 is a straight line
#   It returns slope (m) and intercept (b) of y = mx + b
#   This is a great intro to the concept of linear regression!


# ──────────────────────────────────────────────────────────────
# SECTION 5: HISTOGRAM
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Histograms show the DISTRIBUTION of a single numeric variable.
#   The X-axis is divided into "bins" (ranges), and bars show how many
#   data points fall in each bin.
#   Common use: "Are marks normally distributed in the class?"

print("Showing: 5. Histogram")

np.random.seed(7)
class_marks = np.random.normal(loc=70, scale=12, size=200)  # mean=70, std=12

plt.figure(figsize=(8, 5))
n, bins, patches = plt.hist(
    class_marks,
    bins=20,                # number of bins (groups)
    color='steelblue',
    edgecolor='white',
    linewidth=0.8,
    alpha=0.85
)

# Color bars by height (high bars = more students)
max_n = max(n)
for patch, value in zip(patches, n):
    patch.set_facecolor(plt.cm.Blues(value / max_n + 0.2))

# Vertical lines for mean and median
mean_val   = np.mean(class_marks)
median_val = np.median(class_marks)
plt.axvline(mean_val,   color='red',    linestyle='--', linewidth=2, label=f'Mean: {mean_val:.1f}')
plt.axvline(median_val, color='orange', linestyle='-',  linewidth=2, label=f'Median: {median_val:.1f}')

plt.title('Distribution of Class Marks (n=200)', fontsize=14, fontweight='bold')
plt.xlabel('Marks (%)')
plt.ylabel('Number of Students')
plt.legend()
plt.grid(axis='y', alpha=0.3)       # grid only on Y axis

plt.tight_layout()
plt.savefig('05_histogram.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   plt.axvline(x) → draws a vertical line at x
#   plt.axhline(y) → draws a horizontal line at y
#   np.random.normal(mean, std, size) → generates normally distributed data
#   Discuss: "If mean > median, the data is right-skewed."


# ──────────────────────────────────────────────────────────────
# SECTION 6: BOX PLOT
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Box plots (aka box-and-whisker plots) summarize data using 5 statistics:
#     - Minimum, Q1 (25th percentile), Median (50th), Q3 (75th), Maximum
#   The box = IQR (Interquartile Range = Q3 - Q1)
#   Points outside whiskers = OUTLIERS
#   Great for comparing distributions across groups.

print("Showing: 6. Box Plot")

np.random.seed(21)
group_A = np.random.normal(75, 10, 60)    # Class A scores
group_B = np.random.normal(65, 15, 60)    # Class B scores
group_C = np.random.normal(80,  8, 60)    # Class C scores
group_C = np.append(group_C, [20, 110])   # manually add outliers

data   = [group_A, group_B, group_C]
labels = ['Class A', 'Class B', 'Class C']

plt.figure(figsize=(8, 5))
bp = plt.boxplot(
    data,
    labels=labels,
    patch_artist=True,          # fill boxes with color
    notch=False,                # notch=True shows confidence interval around median
    vert=True                   # vert=False makes horizontal boxes
)

# Color each box individually
box_colors = ['#AED6F1', '#A9DFBF', '#F9E79F']
for patch, color in zip(bp['boxes'], box_colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.8)

# Style median lines
for median in bp['medians']:
    median.set(color='darkred', linewidth=2.5)

plt.title('Score Distribution by Class (Box Plot)', fontsize=14, fontweight='bold')
plt.ylabel('Exam Score (%)')
plt.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('06_box_plot.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   "Fliers" in the boxplot dict = outlier points
#   IQR = Q3 - Q1; Whiskers typically extend 1.5 × IQR beyond the box
#   Ask students: "Which class has the most consistent scores?" (smallest box = Class C)


# ──────────────────────────────────────────────────────────────
# SECTION 7: SUBPLOTS — DASHBOARD LAYOUT
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   plt.subplots(rows, cols) creates a grid of plots.
#   This is essential for building dashboards or comparing multiple charts
#   side by side in one figure.

print("Showing: 7. Subplots Dashboard")

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle('📊 Student Performance Dashboard', fontsize=16, fontweight='bold', y=1.01)

# Plot 1: Line chart — Monthly performance
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
perf   = [65, 70, 68, 75, 80, 85]
axes[0, 0].plot(months, perf, 'o-', color='#2196F3', linewidth=2, markersize=7)
axes[0, 0].fill_between(months, perf, alpha=0.1, color='#2196F3')   # shaded area below
axes[0, 0].set_title('Monthly Progress')
axes[0, 0].set_ylabel('Average Score')
axes[0, 0].grid(True, alpha=0.3)

# Plot 2: Bar chart — Subject performance
subjects2 = ['Math', 'Sci', 'Eng', 'Art']
avg_scores = [78, 85, 72, 91]
axes[0, 1].bar(subjects2, avg_scores, color=['#FF5252','#4CAF50','#2196F3','#FF9800'])
axes[0, 1].set_title('Average Score by Subject')
axes[0, 1].set_ylabel('Score')
axes[0, 1].set_ylim(0, 105)
for i, v in enumerate(avg_scores):
    axes[0, 1].text(i, v + 1, str(v), ha='center', fontweight='bold')

# Plot 3: Histogram — Score distribution
scores_hist = np.random.normal(75, 10, 100)
axes[1, 0].hist(scores_hist, bins=15, color='#9C27B0', edgecolor='white', alpha=0.8)
axes[1, 0].set_title('Score Distribution')
axes[1, 0].set_xlabel('Score')
axes[1, 0].set_ylabel('Count')

# Plot 4: Pie chart — Pass/Fail ratio
axes[1, 1].pie([82, 18], labels=['Pass', 'Fail'], colors=['#4CAF50', '#FF5252'],
               autopct='%1.0f%%', startangle=90, explode=(0, 0.08))
axes[1, 1].set_title('Pass / Fail Ratio')

plt.tight_layout()
plt.savefig('07_subplots_dashboard.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   axes[row, col] → access specific subplot
#   fig.suptitle() → adds a super title above ALL subplots
#   fill_between(x, y) → shades the area under/between lines (great for emphasis)


# ──────────────────────────────────────────────────────────────
# SECTION 8: CUSTOMIZATION SHOWCASE
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Show students that matplotlib is highly customizable.
#   plt.style.available shows all built-in styles.
#   Styles: 'ggplot', 'seaborn', 'dark_background', 'fivethirtyeight', etc.

print("Showing: 8. Customization with Styles")

# Apply a built-in style
with plt.style.context('ggplot'):
    x = np.arange(0, 4 * np.pi, 0.1)
    fig, ax = plt.subplots(figsize=(9, 4))

    ax.plot(x, np.sin(x),   linewidth=2.5, label='sin(x)')
    ax.plot(x, np.cos(x),   linewidth=2.5, label='cos(x)')
    ax.plot(x, np.tan(x % np.pi - np.pi/2), linewidth=1.5, linestyle=':', label='tan(x) simplified')

    ax.set_title("Trig Functions — 'ggplot' Style", fontsize=14, fontweight='bold')
    ax.set_xlabel('x (radians)')
    ax.set_ylabel('y')
    ax.set_ylim(-2, 2)
    ax.legend(loc='upper right')

    plt.tight_layout()
    plt.savefig('08_styled_plot.png', dpi=150)
    plt.show()

# TEACHER NOTE:
#   with plt.style.context('stylename'): → applies style temporarily
#   Other useful styles to try:
#     'dark_background', 'fivethirtyeight', 'bmh', 'Solarize_Light2'
#   To list all: print(plt.style.available)


# ============================================================
# SUMMARY — KEY MATPLOTLIB CONCEPTS
# ============================================================
# Figure  → the entire canvas (plt.figure())
# Axes    → the individual plot area (axes = plt.subplot())
# Plot    → the actual chart (axes.plot(), axes.bar(), etc.)
#
# WORKFLOW:
#   1. Create figure + axes
#   2. Plot data
#   3. Add titles, labels, legend
#   4. Save (plt.savefig) or Show (plt.show)
#
# COMMON CHART → USE CASE:
#   Line      → Trends over time
#   Bar       → Comparing categories
#   Pie       → Part of a whole (use sparingly!)
#   Scatter   → Relationship between two variables
#   Histogram → Distribution of one variable
#   Box Plot  → Summary statistics + outliers
# ============================================================

print("\n✅ All Matplotlib plots saved as PNG files!")
print("Files: 01_line_plot.png, 02_bar_chart.png, 03_pie_chart.png,")
print("       04_scatter_plot.png, 05_histogram.png, 06_box_plot.png,")
print("       07_subplots_dashboard.png, 08_styled_plot.png")
