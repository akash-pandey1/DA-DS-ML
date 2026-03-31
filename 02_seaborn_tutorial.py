# ============================================================
#         SEABORN TUTORIAL FOR DATA VISUALIZATION
#         Instructor Notes Included | Beginner to Intermediate
# ============================================================
#
# WHAT IS SEABORN?
# ----------------
# Seaborn is built ON TOP of Matplotlib and makes beautiful
# statistical visualizations with much less code.
# It works seamlessly with Pandas DataFrames.
#
# KEY ADVANTAGE OVER MATPLOTLIB:
#   - Beautiful default styles
#   - Built-in statistical features (confidence intervals, regression lines)
#   - Direct DataFrame support (just pass column names as strings)
#   - Much cleaner syntax for complex charts
#
# INSTALL: pip install seaborn pandas numpy matplotlib
#
# TOPICS COVERED:
#   1. Dataset Loading & Quick Overview
#   2. Distribution Plots (histplot, kdeplot, rugplot)
#   3. Categorical Plots (barplot, boxplot, violinplot, stripplot)
#   4. Relationship Plots (scatterplot, lineplot, regplot)
#   5. Heatmap
#   6. Pair Plot
#   7. FacetGrid — Small Multiples
#   8. Themes & Color Palettes
# ============================================================

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ──────────────────────────────────────────────────────────────
# SECTION 1: LOADING DATASETS
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Seaborn has several built-in datasets — perfect for teaching.
#   sns.load_dataset('name') downloads a CSV from GitHub.
#   Common datasets:
#     'tips'    → restaurant tips data (244 rows)
#     'iris'    → flower measurements (150 rows) — classic ML dataset
#     'titanic' → passenger survival data (891 rows)
#     'penguins'→ penguin measurements by species
#     'flights' → monthly flight passengers (1949–1960)

print("Loading datasets...")
tips     = sns.load_dataset('tips')       # bill_total, tip, sex, smoker, day, time, size
iris     = sns.load_dataset('iris')       # sepal/petal length & width, species
penguins = sns.load_dataset('penguins').dropna()  # drop rows with missing values

print(f"Tips dataset: {tips.shape[0]} rows, {tips.shape[1]} columns")
print(tips.head(3))
print("\nColumn types:\n", tips.dtypes)

# TEACHER NOTE:
#   .shape → (rows, columns)
#   .head(n) → first n rows
#   .dtypes → data type of each column
#   Point out: 'sex', 'smoker', 'day', 'time' are CATEGORICAL
#              'total_bill', 'tip', 'size' are NUMERIC
#   This distinction matters for choosing the right chart!


# ──────────────────────────────────────────────────────────────
# SECTION 2: DISTRIBUTION PLOTS
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Distribution plots show how values are SPREAD across a dataset.
#   histplot → histogram (bins of counts)
#   kdeplot  → smooth density curve (Kernel Density Estimate)
#   rugplot  → tiny tick marks showing individual data points

print("\nShowing: 2. Distribution Plots")

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
fig.suptitle('Distribution Plots — Total Bill Amount', fontsize=14, fontweight='bold')

# --- histplot ---
sns.histplot(
    data=tips, x='total_bill',
    bins=20, kde=True,          # kde=True overlays a density curve on the histogram
    color='steelblue', ax=axes[0]
)
axes[0].set_title('histplot (bins + KDE curve)')
axes[0].set_xlabel('Total Bill ($)')

# --- kdeplot ---
sns.kdeplot(
    data=tips, x='total_bill',
    hue='sex',                  # separate curve for each gender — color coded!
    fill=True, alpha=0.4,       # fill the area under the curve
    ax=axes[1]
)
axes[1].set_title('kdeplot (split by Sex)')
axes[1].set_xlabel('Total Bill ($)')

# --- combined: histplot + rugplot ---
sns.histplot(data=tips, x='total_bill', bins=15, color='coral', alpha=0.7, ax=axes[2])
sns.rugplot(data=tips, x='total_bill', color='darkred', height=0.05, ax=axes[2])
axes[2].set_title('histplot + rugplot')
axes[2].set_xlabel('Total Bill ($)')

plt.tight_layout()
plt.savefig('s01_distribution_plots.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   hue='column' → one of Seaborn's most powerful features!
#   It automatically splits data by a category and color-codes everything.
#   fill=True in kdeplot fills the area under the curve.
#   rugplot ticks help show actual data density (useful for small datasets).


# ──────────────────────────────────────────────────────────────
# SECTION 3: CATEGORICAL PLOTS
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   These plots compare a NUMERIC variable across CATEGORIES.
#   barplot   → shows mean (with confidence interval bar!)
#   boxplot   → shows median + IQR + outliers
#   violinplot→ like boxplot but shows full distribution shape
#   stripplot → shows all individual data points as dots

print("Showing: 3. Categorical Plots")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Categorical Plots — Tips Dataset', fontsize=14, fontweight='bold')

# --- barplot ---
sns.barplot(
    data=tips, x='day', y='tip',
    hue='sex',                   # split bars by gender within each day
    palette='Set2',              # color palette name
    capsize=0.1,                 # adds caps to error bars
    ax=axes[0, 0]
)
axes[0, 0].set_title('barplot: Avg Tip by Day & Gender\n(error bars = 95% confidence interval)')
axes[0, 0].set_xlabel('Day of Week')
axes[0, 0].set_ylabel('Average Tip ($)')

# TEACHER NOTE:
#   The BLACK ERROR BARS on seaborn barplots are confidence intervals (CI).
#   95% CI means: "we are 95% confident the true mean falls in this range."
#   This is much more informative than a basic matplotlib bar chart!
#   You can set errorbar=None to remove them, or errorbar='sd' for std dev.

# --- boxplot ---
sns.boxplot(
    data=tips, x='day', y='total_bill',
    hue='time',                  # split by Lunch/Dinner
    palette='Pastel1',
    ax=axes[0, 1]
)
axes[0, 1].set_title('boxplot: Bill by Day & Time (Lunch/Dinner)')
axes[0, 1].set_xlabel('Day')
axes[0, 1].set_ylabel('Total Bill ($)')

# --- violinplot ---
sns.violinplot(
    data=tips, x='day', y='tip',
    hue='sex',
    split=True,                  # split=True: half violin for each hue on same body
    palette='muted',
    inner='quart',               # inner='quart' shows quartile lines inside
    ax=axes[1, 0]
)
axes[1, 0].set_title('violinplot: Tip Distribution (split by Gender)')
axes[1, 0].set_xlabel('Day')
axes[1, 0].set_ylabel('Tip ($)')

# TEACHER NOTE:
#   Violin plots combine boxplot statistics with KDE curves.
#   Wide violin = many data points there; narrow = fewer data points.
#   split=True is elegant: shows male/female on the same violin body!

# --- stripplot (with box underneath) ---
sns.boxplot(data=tips, x='day', y='tip', color='lightgray', width=0.5, ax=axes[1, 1])
sns.stripplot(
    data=tips, x='day', y='tip',
    hue='smoker',
    dodge=True,                  # separate strips for each hue value
    size=5, alpha=0.7,
    palette='Set1',
    ax=axes[1, 1]
)
axes[1, 1].set_title('boxplot + stripplot: Every Data Point Shown')
axes[1, 1].set_xlabel('Day')
axes[1, 1].set_ylabel('Tip ($)')

plt.tight_layout()
plt.savefig('s02_categorical_plots.png', dpi=150)
plt.show()


# ──────────────────────────────────────────────────────────────
# SECTION 4: RELATIONSHIP PLOTS
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   These explore relationships between TWO numeric variables.
#   scatterplot → dots, with optional size and color encodings
#   regplot     → scatter + regression (trend) line
#   lineplot    → line chart with confidence interval band

print("Showing: 4. Relationship Plots")

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('Relationship Plots', fontsize=14, fontweight='bold')

# --- scatterplot ---
sns.scatterplot(
    data=tips, x='total_bill', y='tip',
    hue='time',                  # color by lunch/dinner
    style='sex',                 # shape by gender (circles vs crosses)
    size='size',                 # dot size by party size
    sizes=(30, 200),             # min and max dot size in pixels
    alpha=0.8,
    palette='deep',
    ax=axes[0]
)
axes[0].set_title('scatterplot\n(color=Time, shape=Sex, size=Party Size)')
axes[0].set_xlabel('Total Bill ($)')
axes[0].set_ylabel('Tip ($)')

# TEACHER NOTE:
#   This is called "multi-dimensional encoding":
#   One chart conveys 5 variables: x, y, color, shape, size
#   This is powerful but don't overdo it — 3-4 encodings max is usually best.

# --- regplot (regression plot) ---
sns.regplot(
    data=tips, x='total_bill', y='tip',
    scatter_kws={'alpha': 0.5, 'color': 'coral'},   # style the scatter dots
    line_kws={'color': 'darkred', 'linewidth': 2},  # style the regression line
    ci=95,                                           # confidence interval %
    ax=axes[1]
)
axes[1].set_title('regplot: Scatter + Regression Line\n(shaded = 95% CI)')
axes[1].set_xlabel('Total Bill ($)')
axes[1].set_ylabel('Tip ($)')

# TEACHER NOTE:
#   regplot adds a LINEAR REGRESSION line automatically.
#   The shaded band is the confidence interval — wider = less certain.
#   Key insight: "As the bill increases, the tip tends to increase too."
#   That's a POSITIVE CORRELATION.

# --- lineplot with confidence band ---
flights = sns.load_dataset('flights')
flights_pivot = flights.pivot(index='month', columns='year', values='passengers')
monthly_avg = flights.groupby('month')['passengers'].mean().reset_index()

month_order = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
sns.lineplot(
    data=flights, x='month', y='passengers',
    estimator='mean',            # plot the mean per month
    errorbar='ci',               # shaded band = confidence interval
    color='steelblue',
    linewidth=2.5,
    order=month_order,
    ax=axes[2]
)
axes[2].set_title('lineplot: Monthly Avg Passengers\n(shaded = 95% CI across years)')
axes[2].set_xlabel('Month')
axes[2].set_ylabel('Average Passengers')
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('s03_relationship_plots.png', dpi=150)
plt.show()


# ──────────────────────────────────────────────────────────────
# SECTION 5: HEATMAP
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Heatmaps use COLOR INTENSITY to represent values in a matrix.
#   Most common use: CORRELATION MATRIX
#   Correlation goes from -1 to +1:
#     +1 = perfect positive correlation (both go up together)
#      0 = no correlation
#     -1 = perfect negative correlation (one goes up, other goes down)

print("Showing: 5. Heatmap")

corr_matrix = tips[['total_bill', 'tip', 'size']].corr()  # correlation of numeric columns

plt.figure(figsize=(6, 5))
sns.heatmap(
    corr_matrix,
    annot=True,             # show numbers inside each cell
    fmt='.2f',              # format as 2 decimal places
    cmap='coolwarm',        # colormap: blue=negative, red=positive correlation
    vmin=-1, vmax=1,        # fix color scale from -1 to +1
    linewidths=0.5,         # gridlines between cells
    linecolor='white',
    square=True             # make cells square-shaped
)
plt.title('Correlation Heatmap — Tips Dataset\n(+1=strong positive, -1=strong negative)', fontsize=12)
plt.tight_layout()
plt.savefig('s04_heatmap.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   Ask students: "Which two variables have the strongest correlation?"
#   Answer: total_bill and tip (≈0.68) — bigger bills = bigger tips.
#   Also useful for feature selection in machine learning!


# ──────────────────────────────────────────────────────────────
# SECTION 6: PAIR PLOT
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   A pair plot creates a GRID of scatter plots for every pair of columns.
#   The diagonal shows the distribution of each individual variable.
#   Incredibly useful for EXPLORING a new dataset quickly.
#   It's the "EDA in one line" trick!

print("Showing: 6. Pair Plot (may take a moment...)")

pair_plot = sns.pairplot(
    penguins[['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'species']],
    hue='species',          # color by penguin species
    diag_kind='kde',        # diagonal: KDE instead of histogram
    plot_kws={'alpha': 0.6},
    palette='Set2'
)
pair_plot.figure.suptitle('Pair Plot — Penguin Dataset\n(by Species)', y=1.02, fontsize=13, fontweight='bold')
plt.savefig('s05_pairplot.png', dpi=120, bbox_inches='tight')
plt.show()

# TEACHER NOTE:
#   The 3 species (Adelie, Chinstrap, Gentoo) form CLUSTERS in some plots.
#   Ask: "Which two variables best separate the species?"
#   (flipper_length_mm vs body_mass_g shows clear clusters.)
#   This is the foundation of CLASSIFICATION in machine learning!


# ──────────────────────────────────────────────────────────────
# SECTION 7: FACETGRID — SMALL MULTIPLES
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   FacetGrid creates multiple small charts (one per category),
#   all using the same scale so comparisons are fair.
#   This technique is called "small multiples" in data journalism.

print("Showing: 7. FacetGrid")

g = sns.FacetGrid(
    tips,
    col='time',             # columns: Lunch | Dinner
    row='sex',              # rows: Male | Female
    hue='smoker',           # color: Smoker | Non-smoker
    height=3.5,
    aspect=1.2,
    palette='Set1'
)
g.map(sns.scatterplot, 'total_bill', 'tip', alpha=0.7)
g.add_legend()
g.set_axis_labels('Total Bill ($)', 'Tip ($)')
g.set_titles(col_template='{col_name}', row_template='{row_name}')
g.figure.suptitle('FacetGrid: Bill vs Tip\n(rows=Gender, cols=Time, color=Smoker)', y=1.03, fontsize=13)

plt.savefig('s06_facetgrid.png', dpi=150, bbox_inches='tight')
plt.show()

# TEACHER NOTE:
#   4 charts (2 rows × 2 cols) each show a different segment.
#   Same axes scales make it fair to compare across charts.
#   g.map(plot_type, x_col, y_col) → applies that chart type to each facet.


# ──────────────────────────────────────────────────────────────
# SECTION 8: THEMES & PALETTES
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Seaborn has built-in themes and palettes to control global style.
#   Themes:    'darkgrid', 'whitegrid', 'dark', 'white', 'ticks'
#   Palettes:  'deep', 'muted', 'bright', 'pastel', 'dark', 'colorblind'
#   Always prefer 'colorblind' palette for accessible charts!

print("Showing: 8. Themes & Color Palettes")

themes = ['darkgrid', 'whitegrid', 'white', 'ticks']
fig, axes = plt.subplots(1, 4, figsize=(16, 4))
fig.suptitle("Seaborn Themes Comparison", fontsize=14, fontweight='bold')

sample = tips.sample(50, random_state=1)

for ax, theme in zip(axes, themes):
    with sns.axes_style(theme):
        inner_ax = ax  # use the existing axis
    sns.scatterplot(data=sample, x='total_bill', y='tip', ax=ax,
                    hue='sex', palette='Set1', legend=(theme == 'darkgrid'))
    ax.set_title(f"'{theme}'")
    ax.set_xlabel('Bill ($)')
    ax.set_ylabel('Tip ($)' if theme == 'darkgrid' else '')

plt.tight_layout()
plt.savefig('s07_themes.png', dpi=150)
plt.show()

# Show color palettes
print("\nColor Palette Showcase:")
palettes = ['deep', 'muted', 'pastel', 'bright', 'colorblind', 'Set2']
fig, axes = plt.subplots(len(palettes), 1, figsize=(10, 6))
fig.suptitle('Seaborn Color Palettes', fontsize=14, fontweight='bold')

for ax, palette_name in zip(axes, palettes):
    pal = sns.color_palette(palette_name, 6)
    sns.palplot(pal)  # this creates a new figure, so we'll use a workaround
    for i, color in enumerate(pal):
        ax.add_patch(plt.Rectangle((i, 0), 1, 1, color=color))
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.set_xticks([])
    ax.set_ylabel(palette_name, rotation=0, labelpad=70, va='center', fontsize=10)

plt.tight_layout()
plt.savefig('s08_palettes.png', dpi=150)
plt.show()

# TEACHER NOTE:
#   'colorblind' palette is important for accessibility.
#   About 8% of males have color blindness (usually red-green).
#   Using colorblind-safe palettes ensures everyone can read your charts.
#   sns.set_theme(style='whitegrid', palette='colorblind') → set globally.


# ============================================================
# SEABORN QUICK REFERENCE CHEAT SHEET
# ============================================================
#
# DISTRIBUTION (single variable):
#   sns.histplot(data, x='col', kde=True)
#   sns.kdeplot(data, x='col', hue='cat_col')
#
# CATEGORICAL (numeric vs category):
#   sns.barplot(data, x='cat', y='num', hue='cat2')
#   sns.boxplot(data, x='cat', y='num')
#   sns.violinplot(data, x='cat', y='num', split=True)
#   sns.stripplot(data, x='cat', y='num')
#
# RELATIONSHIPS (numeric vs numeric):
#   sns.scatterplot(data, x='num1', y='num2', hue='cat')
#   sns.regplot(data, x='num1', y='num2')
#   sns.lineplot(data, x='col', y='col')
#
# MATRIX:
#   sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')
#
# MULTI-VARIABLE:
#   sns.pairplot(data, hue='cat_col')
#
# GLOBAL SETTINGS:
#   sns.set_theme(style='whitegrid', palette='colorblind', font_scale=1.2)
#
# ============================================================

print("\n✅ All Seaborn plots saved!")
print("Files: s01_distribution_plots.png through s08_palettes.png")
