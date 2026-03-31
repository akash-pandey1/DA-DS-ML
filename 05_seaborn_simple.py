# ============================================================
#         SEABORN TUTORIAL FOR DATA VISUALIZATION
#         Simple & Beginner-Friendly | With Teacher Notes
# ============================================================
#
# WHAT IS SEABORN?
# Seaborn is a Python library that makes BEAUTIFUL charts
# with very little code. It is built on top of Matplotlib,
# so it uses the same plt.show() and plt.savefig() commands.
#
# THE BIG DIFFERENCE FROM MATPLOTLIB:
#   Matplotlib: you build everything manually (more control)
#   Seaborn:    you just say "make a chart from this table column"
#               and it handles colors, labels, and stats for you!
#
# HOW TO INSTALL:
#   pip install seaborn pandas matplotlib numpy
#
# CHARTS WE WILL LEARN:
#   1. Loading a built-in dataset (our data source)
#   2. Bar Plot      → compare averages across groups
#   3. Count Plot    → count how many rows per category
#   4. Histogram     → see how data is spread out
#   5. Box Plot      → see the range and outliers in data
#   6. Scatter Plot  → see the relationship between two numbers
#   7. Line Plot     → show trends over time
#   8. Heatmap       → see correlations in a color grid
# ============================================================

import seaborn as sns              # import seaborn as 'sns'
import matplotlib.pyplot as plt    # we still need this to show/save charts
import pandas as pd
import numpy as np

# Set a clean default style for all charts
sns.set_theme(style='whitegrid')
# style options: 'whitegrid', 'darkgrid', 'white', 'dark', 'ticks'
# 'whitegrid' is the most beginner-friendly — clean with grid lines


# ──────────────────────────────────────────────────────────────
# SECTION 1: LOADING A DATASET
# ──────────────────────────────────────────────────────────────
# WHAT IS A DATASET?
#   A dataset is a table of data — like an Excel sheet.
#   Seaborn comes with several FREE built-in datasets for practice.
#   We use the "tips" dataset — data from a restaurant about
#   customers, their bills, and the tips they left.
#
# TEACHER NOTE:
#   This is a great moment to show students what real-world data
#   looks like in a table. Run tips.head() and walk through each column.
#   Ask: "What questions could we answer with this data?"
#   Examples: "Do men or women tip more?", "Which day has biggest bills?"

print("--- Loading the Tips Dataset ---")

tips = sns.load_dataset('tips')
# This downloads a small CSV file from the internet (needs internet once)

print(f"Shape: {tips.shape[0]} rows and {tips.shape[1]} columns\n")
print(tips.head())   # shows the first 5 rows — like peeking at the table

# COLUMN GUIDE:
#   total_bill → the total amount of the restaurant bill (in dollars)
#   tip        → the tip the customer left (in dollars)
#   sex        → Male or Female (the customer)
#   smoker     → Yes or No (smoking section?)
#   day        → day of the week (Thur, Fri, Sat, Sun)
#   time       → Lunch or Dinner
#   size       → number of people at the table

# TEACHER NOTE:
#   In Seaborn, we always pass the DATAFRAME and COLUMN NAMES as strings.
#   Example: sns.barplot(data=tips, x='day', y='total_bill')
#   We don't extract the column first — Seaborn does that for us!


# ──────────────────────────────────────────────────────────────
# SECTION 2: BAR PLOT
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A bar plot shows the AVERAGE value of a number for each category.
#   The black line on top of each bar is the ERROR BAR —
#   it shows how much the values vary (we can ignore this for now).
#   Best for: "What is the average tip on each day of the week?"
#
# TEACHER NOTE:
#   The key advantage over matplotlib's bar chart:
#   Seaborn automatically CALCULATES the average for you!
#   In matplotlib you'd have to group and calculate averages manually.
#   Also point out hue= which splits each bar by a second category.

print("\n--- 2. Bar Plot ---")

plt.figure(figsize=(7, 4))

sns.barplot(
    data=tips,        # the dataset (our table)
    x='day',          # x-axis: which column to use for categories
    y='tip',          # y-axis: which number column to average
    hue='sex',        # split each bar by gender (colors them differently)
    palette='Set2'    # a nice color palette name
)

plt.title('Average Tip by Day and Gender')
plt.xlabel('Day of Week')
plt.ylabel('Average Tip ($)')
plt.legend(title='Gender')

plt.tight_layout()
plt.savefig('s01_bar_plot.png')
plt.show()

# TEACHER NOTE:
#   hue='sex' is one of Seaborn's most powerful features!
#   It automatically splits the data by a category and color-codes it.
#   Without hue: one bar per day.
#   With hue='sex': two bars per day (Male and Female), with a legend.
#   Try changing hue='sex' to hue='smoker' and see what happens!
#
#   palette options: 'Set1', 'Set2', 'pastel', 'muted', 'deep', 'colorblind'
#   'colorblind' is best for presentations — accessible to all viewers.


# ──────────────────────────────────────────────────────────────
# SECTION 3: COUNT PLOT
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A count plot counts HOW MANY ROWS belong to each category.
#   It's like asking: "How many customers came on each day?"
#   No calculation needed — it just counts automatically.
#   Best for: understanding how data is distributed across categories.
#
# TEACHER NOTE:
#   Difference between barplot and countplot:
#   barplot  → averages a NUMBER column (e.g. average tip)
#   countplot→ counts ROWS in each category (e.g. how many customers)
#   Ask students: "On which day did the restaurant serve the most customers?"

print("\n--- 3. Count Plot ---")

plt.figure(figsize=(7, 4))

sns.countplot(
    data=tips,
    x='day',
    hue='time',       # split by Lunch or Dinner
    palette='pastel',
    order=['Thur', 'Fri', 'Sat', 'Sun']   # control the order of bars
)

plt.title('Number of Customers per Day (Lunch vs Dinner)')
plt.xlabel('Day')
plt.ylabel('Number of Customers')
plt.legend(title='Time')

plt.tight_layout()
plt.savefig('s02_count_plot.png')
plt.show()

# TEACHER NOTE:
#   order=['Thur', 'Fri', 'Sat', 'Sun'] controls the LEFT-to-RIGHT order
#   of bars. Without this, Seaborn might sort them alphabetically.
#   This is useful when there's a natural order (days of week, months, etc.)


# ──────────────────────────────────────────────────────────────
# SECTION 4: HISTOGRAM (histplot)
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A histogram shows how a single number is SPREAD out.
#   The x-axis is divided into ranges (bins).
#   The height of each bar = how many values fall in that range.
#   Best for: "What is the most common bill amount?"
#
# TEACHER NOTE:
#   Seaborn's histplot is better than matplotlib's hist() because:
#   - You can overlay a smooth curve (kde=True) with one parameter
#   - You can split by category using hue=
#   - It works directly with a DataFrame column name (no need to extract)

print("\n--- 4. Histogram ---")

plt.figure(figsize=(7, 4))

sns.histplot(
    data=tips,
    x='total_bill',    # the number column we want to study
    bins=15,           # divide the range into 15 groups
    kde=True,          # kde=True adds a smooth curve on top
    color='steelblue'
)

plt.title('Distribution of Total Bill Amounts')
plt.xlabel('Total Bill ($)')
plt.ylabel('Number of Customers')

plt.tight_layout()
plt.savefig('s03_histogram.png')
plt.show()

# TEACHER NOTE:
#   The smooth curve added by kde=True is called a KDE curve
#   (Kernel Density Estimate). It's just a smoothed version of the histogram.
#   Useful for seeing the overall shape: is it bell-shaped? Skewed right?
#   Ask: "What is the most common bill amount?" (look at the peak of the curve)
#   Now try adding hue='sex' to see if men and women spend differently!


# ──────────────────────────────────────────────────────────────
# SECTION 5: BOX PLOT
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A box plot shows a SUMMARY of a number for each group.
#   It shows 5 things at once:
#     - The MIDDLE line = median (the middle value)
#     - The BOX = where the middle 50% of data lives
#     - The WHISKERS = the full range (excluding outliers)
#     - Individual DOTS beyond whiskers = outliers (unusual values)
#   Best for: "How do bill amounts differ by day? Are there any surprises?"
#
# TEACHER NOTE:
#   Box plots can be confusing at first. Use this analogy:
#   Imagine 100 students sorted by height.
#   The box covers students 25 to 75 (the "middle group").
#   The line in the middle is student 50 (the median).
#   Dots outside = students unusually tall or short.

print("\n--- 5. Box Plot ---")

plt.figure(figsize=(7, 4))

sns.boxplot(
    data=tips,
    x='day',
    y='total_bill',
    hue='time',         # split by Lunch or Dinner
    palette='Set3',
    order=['Thur', 'Fri', 'Sat', 'Sun']
)

plt.title('Bill Amount by Day (Lunch vs Dinner)')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.legend(title='Time')

plt.tight_layout()
plt.savefig('s04_box_plot.png')
plt.show()

# TEACHER NOTE:
#   Ask students to compare the boxes:
#   "Which day has the HIGHEST median bill?" (look at middle line height)
#   "Which day has the MOST VARIATION in bills?" (tallest box = most spread)
#   "Can you spot any outlier dots?" (individual circles beyond the whiskers)
#   These questions build the habit of READING charts, not just making them.


# ──────────────────────────────────────────────────────────────
# SECTION 6: SCATTER PLOT (scatterplot)
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A scatter plot places one dot per row of data.
#   x position = one number, y position = another number.
#   Best for: "Is there a relationship between bill amount and tip?"
#   If dots go from bottom-left to top-right → POSITIVE relationship.
#   If dots go from top-left to bottom-right → NEGATIVE relationship.
#
# TEACHER NOTE:
#   Seaborn's scatterplot is more powerful than matplotlib's scatter()
#   because you can encode a THIRD variable using color (hue)
#   and even a FOURTH using dot shape (style) — all in one line!

print("\n--- 6. Scatter Plot ---")

plt.figure(figsize=(7, 5))

sns.scatterplot(
    data=tips,
    x='total_bill',    # x-axis: bill amount
    y='tip',           # y-axis: tip amount
    hue='sex',         # color of dot = gender
    style='smoker',    # shape of dot = smoker or not
    size='size',       # dot size = number of people at table
    sizes=(30, 200),   # min and max dot size in pixels
    alpha=0.8,         # slightly transparent so overlapping dots are visible
    palette='Set1'
)

plt.title('Bill Amount vs Tip\n(color=Gender, shape=Smoker, size=Party Size)')
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip ($)')

plt.tight_layout()
plt.savefig('s05_scatter_plot.png')
plt.show()

# TEACHER NOTE:
#   This one chart encodes 5 variables (x, y, color, shape, size)!
#   This is called "multi-dimensional encoding" — a key data viz skill.
#   However, warn students: more than 3-4 encodings becomes confusing.
#   For beginners, just use x, y, and hue first.
#   Ask: "Do larger bills tend to get larger tips?" (yes — positive trend)


# ──────────────────────────────────────────────────────────────
# SECTION 7: LINE PLOT (lineplot)
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A line plot shows how a number changes over time or sequence.
#   Seaborn's lineplot automatically calculates the AVERAGE per point
#   and adds a shaded confidence band around it.
#   Best for: "How did the number of airline passengers change each month?"
#
# TEACHER NOTE:
#   We switch to the 'flights' dataset here — monthly passenger counts
#   from 1949 to 1960. It's a classic time series dataset.
#   The shaded area = confidence interval (how uncertain the average is).
#   For beginners: just say "the shaded area shows the range of values".

print("\n--- 7. Line Plot ---")

flights = sns.load_dataset('flights')
# flights columns: year, month, passengers

# Order months correctly Jan→Dec
month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

plt.figure(figsize=(9, 4))

sns.lineplot(
    data=flights,
    x='month',
    y='passengers',
    hue='year',        # a separate line for each year
    palette='viridis', # 'viridis' is a smooth color scale (dark=early years, bright=later)
    legend=False       # too many years = legend gets crowded, so we hide it
)

plt.title('Monthly Airline Passengers by Year (1949–1960)')
plt.xlabel('Month')
plt.ylabel('Number of Passengers')
plt.xticks(ticks=range(12), labels=month_order)  # set month labels on x-axis

plt.tight_layout()
plt.savefig('s06_line_plot.png')
plt.show()

# TEACHER NOTE:
#   The lines get BRIGHTER as years increase (viridis palette).
#   Ask students: "What pattern do you notice?"
#   1. Every year, passengers peak in SUMMER (Jul–Aug) → seasonality
#   2. Every year, the OVERALL number is higher than the year before → trend
#   These two concepts (trend + seasonality) are fundamental in data analysis.


# ──────────────────────────────────────────────────────────────
# SECTION 8: HEATMAP
# ──────────────────────────────────────────────────────────────
# WHAT IS IT?
#   A heatmap uses COLOR to represent numbers in a grid (table).
#   Darker or warmer colors = higher values.
#   Most common use: showing a CORRELATION TABLE.
#   Correlation = how strongly two numbers move together (-1 to +1).
#     +1 = when one goes up, the other always goes up too
#      0 = no relationship
#     -1 = when one goes up, the other always goes down
#
# TEACHER NOTE:
#   Before showing this, explain correlation with a relatable example:
#   "If we measure students' height and weight, they tend to go up together.
#    That's a positive correlation (close to +1)."
#   "If we measure study hours and number of errors, more study = fewer errors.
#    That's a negative correlation (close to -1)."

print("\n--- 8. Heatmap ---")

# First, calculate the correlation between all numeric columns in tips
corr = tips[['total_bill', 'tip', 'size']].corr()
# .corr() creates a table where each cell = correlation between two columns

print("\nCorrelation Table:")
print(corr.round(2))   # round to 2 decimal places for readability

plt.figure(figsize=(5, 4))

sns.heatmap(
    corr,
    annot=True,          # annot=True → show the number inside each cell
    fmt='.2f',           # format numbers to 2 decimal places
    cmap='coolwarm',     # color map: blue=negative, white=zero, red=positive
    vmin=-1, vmax=1,     # fix the color scale from -1 to +1
    linewidths=0.5       # thin lines between cells
)

plt.title('Correlation Between Bill, Tip, and Party Size')

plt.tight_layout()
plt.savefig('s07_heatmap.png')
plt.show()

# TEACHER NOTE:
#   The diagonal is always 1.0 — a number always perfectly correlates with itself.
#   Ask students: "Which two columns have the strongest connection?" 
#   Answer: total_bill and tip (≈0.68) — bigger bills get bigger tips.
#   Ask: "Does party size strongly affect the tip?" 
#   Answer: Not much (≈0.49) — weaker relationship.
#   This chart is used a LOT in machine learning to pick useful features!


# ============================================================
# SEABORN QUICK REFERENCE SUMMARY
# ============================================================
#
# IMPORT:
#   import seaborn as sns
#   import matplotlib.pyplot as plt
#   sns.set_theme(style='whitegrid')   ← set global style
#
# LOAD DATA:
#   tips     = sns.load_dataset('tips')
#   flights  = sns.load_dataset('flights')
#   penguins = sns.load_dataset('penguins')
#   iris     = sns.load_dataset('iris')
#
# CHART TYPES:
#   sns.barplot(data=df, x='cat_col', y='num_col')     → avg per category
#   sns.countplot(data=df, x='cat_col')                → count rows per category
#   sns.histplot(data=df, x='num_col', kde=True)       → distribution
#   sns.boxplot(data=df, x='cat_col', y='num_col')     → range + outliers
#   sns.scatterplot(data=df, x='num1', y='num2')       → relationship
#   sns.lineplot(data=df, x='time_col', y='num_col')   → trend over time
#   sns.heatmap(corr_table, annot=True, cmap='coolwarm') → correlation grid
#
# USEFUL PARAMETERS (work in most chart types):
#   hue='column'      → color-code by a category
#   palette='Set2'    → choose a color scheme
#   order=[...]       → control the order of categories
#
# ALWAYS END WITH:
#   plt.title('...')
#   plt.xlabel('...')
#   plt.ylabel('...')
#   plt.tight_layout()
#   plt.savefig('name.png')
#   plt.show()
# ============================================================

print("\nDone! Check these files:")
print("  s01_bar_plot.png")
print("  s02_count_plot.png")
print("  s03_histogram.png")
print("  s04_box_plot.png")
print("  s05_scatter_plot.png")
print("  s06_line_plot.png")
print("  s07_heatmap.png")
