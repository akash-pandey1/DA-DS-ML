# ============================================================
#      COMBINED: MATPLOTLIB + SEABORN MASTERCLASS
#      Real-World Projects | Instructor Notes | Advanced Tips
# ============================================================
#
# WHY COMBINE BOTH LIBRARIES?
# ----------------------------
# Matplotlib  → gives you FULL CONTROL over every detail
# Seaborn     → gives you BEAUTIFUL STATISTICS with less code
#
# The professional workflow:
#   1. Use Seaborn to plot the main chart (fast, pretty, statistical)
#   2. Use Matplotlib to customize/annotate/fine-tune the result
#      (because Seaborn returns Matplotlib axes objects!)
#
# MENTAL MODEL:
#   Seaborn builds the house → Matplotlib decorates it
#
# TOPICS COVERED:
#   Project 1 – Sales Dashboard (barplot + annotate + lines)
#   Project 2 – EDA Report (distribution + correlation + regression)
#   Project 3 – Time Series Analysis (lineplot + fill + events)
#   Project 4 – Interactive-Style Infographic (multi-chart layout)
#   Project 5 – Publication-Ready Figure (theme + export quality)
#   Bonus      – When to Use Which Library (decision guide)
# ============================================================

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
import seaborn as sns
import pandas as pd
import numpy as np

# Global style setting (applies to everything below)
sns.set_theme(style='whitegrid', palette='deep', font_scale=1.1)

# ──────────────────────────────────────────────────────────────
# PROJECT 1: SALES PERFORMANCE DASHBOARD
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   This project shows how Seaborn and Matplotlib work TOGETHER.
#   Seaborn draws the charts → Matplotlib adds annotations, reference
#   lines, and fine-tuned labels that Seaborn doesn't support directly.
#   This is the real-world workflow in data analyst jobs.

print("Project 1: Sales Performance Dashboard")

# Create synthetic sales data
np.random.seed(42)
quarters   = ['Q1', 'Q2', 'Q3', 'Q4']
products   = ['Laptop', 'Phone', 'Tablet', 'Watch']
sales_data = {
    'Quarter': quarters * 4,
    'Product': [p for p in products for _ in quarters],
    'Sales':   [120, 145, 132, 178,   # Laptop
                89,  102, 115, 98,    # Phone
                45,  52,  48,  61,    # Tablet
                30,  38,  42,  55],   # Watch
    'Target':  [130, 140, 140, 170,
                95,  95,  110, 100,
                50,  50,  50,  60,
                35,  35,  40,  50]
}
df_sales = pd.DataFrame(sales_data)
df_sales['Met Target'] = df_sales['Sales'] >= df_sales['Target']

# Build the layout
fig = plt.figure(figsize=(16, 10))
fig.patch.set_facecolor('#F8F9FA')     # light gray background for the entire figure

# TEACHER NOTE:
#   gridspec gives PRECISE control over layout — row/column sizes.
#   gridspec.GridSpec(rows, cols, ...) → define the overall grid
#   gs[row, col] → select which cell(s) each subplot occupies
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.4, wspace=0.35)
ax1 = fig.add_subplot(gs[0, :2])      # top-left: spans 2 columns
ax2 = fig.add_subplot(gs[0, 2])       # top-right: 1 column
ax3 = fig.add_subplot(gs[1, :])       # bottom: full width

# ── Chart 1: Grouped bar chart (Seaborn) + target line (Matplotlib) ──
sns.barplot(
    data=df_sales, x='Quarter', y='Sales', hue='Product',
    palette='Set2', ax=ax1, errorbar=None
)
ax1.set_title('Quarterly Sales by Product', fontsize=13, fontweight='bold', pad=10)
ax1.set_ylabel('Sales (₹ Thousands)')
ax1.set_xlabel('')
ax1.legend(title='Product', bbox_to_anchor=(1, 1), loc='upper left')

# Add a "Target" reference line using Matplotlib
avg_target = df_sales.groupby('Quarter')['Target'].mean().values
for i, target in enumerate(avg_target):
    ax1.hlines(target, i - 0.4, i + 0.4, colors='red', linewidths=2,
               linestyles='--', zorder=5)

# Add legend entry for target line manually
red_patch = mpatches.Patch(color='red', label='Avg Target')
handles, labels = ax1.get_legend_handles_labels()
ax1.legend(handles=handles + [red_patch], labels=labels + ['Avg Target'],
           title='Product', bbox_to_anchor=(1, 1), loc='upper left', fontsize=9)

# TEACHER NOTE:
#   ax.hlines(y, xmin, xmax) → draws horizontal lines — Matplotlib feature
#   mpatches.Patch → creates a colored rectangle for the legend
#   We're MIXING Seaborn (barplot) with Matplotlib (hlines, mpatches)

# ── Chart 2: Donut chart — Target achievement ──
total_met     = df_sales['Met Target'].sum()
total_missed  = len(df_sales) - total_met
wedges, texts, autotexts = ax2.pie(
    [total_met, total_missed],
    labels=['Met Target', 'Missed Target'],
    colors=['#2ECC71', '#E74C3C'],
    autopct='%1.0f%%',
    startangle=90,
    pctdistance=0.7,
    wedgeprops=dict(width=0.55)     # width < 1 makes it a DONUT chart
)
for t in autotexts:
    t.set_fontsize(11)
    t.set_fontweight('bold')
ax2.set_title('Target Achievement\n(All Products, All Quarters)', fontsize=11, fontweight='bold')
ax2.text(0, 0, f'{total_met}/{len(df_sales)}', ha='center', va='center',
         fontsize=18, fontweight='bold', color='#2C3E50')

# TEACHER NOTE:
#   wedgeprops=dict(width=0.55) → the SECRET to a donut chart in matplotlib!
#   ax.text(0, 0, ...) places text in the CENTER of the donut.
#   This is a combination trick: pie chart data + matplotlib text overlay.

# ── Chart 3: Total annual sales per product (horizontal bar) ──
annual = df_sales.groupby('Product')['Sales'].sum().sort_values(ascending=True)
colors_bar = ['#E74C3C' if v < 300 else '#2ECC71' for v in annual.values]
bars = ax3.barh(annual.index, annual.values, color=colors_bar, edgecolor='white', height=0.5)
ax3.set_title('Annual Total Sales by Product (Green = >₹300K)', fontsize=12, fontweight='bold')
ax3.set_xlabel('Total Sales (₹ Thousands)')
ax3.set_xlim(0, max(annual.values) * 1.2)
# Value labels
for bar, val in zip(bars, annual.values):
    ax3.text(val + 3, bar.get_y() + bar.get_height()/2,
             f'₹{val}K', va='center', fontweight='bold', fontsize=11)

fig.suptitle('🏢 Annual Sales Performance Report', fontsize=16, fontweight='bold',
             y=1.01, color='#2C3E50')

plt.savefig('c01_sales_dashboard.png', dpi=150, bbox_inches='tight',
            facecolor=fig.get_facecolor())
plt.show()


# ──────────────────────────────────────────────────────────────
# PROJECT 2: EXPLORATORY DATA ANALYSIS (EDA) REPORT
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   EDA = Exploratory Data Analysis.
#   Before building any ML model or drawing conclusions, we EXPLORE the data.
#   This project shows a standard EDA workflow on the penguins dataset.
#   Steps: distribution → outliers → correlations → group comparisons

print("Project 2: EDA Report on Penguins Dataset")

penguins = sns.load_dataset('penguins').dropna()
num_cols  = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']

fig, axes = plt.subplots(2, 4, figsize=(18, 9))
fig.suptitle('EDA Report: Penguins Dataset', fontsize=15, fontweight='bold')

col_names = {
    'bill_length_mm':    'Bill Length (mm)',
    'bill_depth_mm':     'Bill Depth (mm)',
    'flipper_length_mm': 'Flipper Length (mm)',
    'body_mass_g':       'Body Mass (g)'
}

for i, col in enumerate(num_cols):

    # ── Row 1: Distribution by species (KDE + histogram) ──
    sns.histplot(
        data=penguins, x=col, hue='species',
        kde=True, alpha=0.4, bins=15,
        ax=axes[0, i], palette='Set2', legend=(i == 0)
    )
    axes[0, i].set_title(f'Distribution\n{col_names[col]}', fontsize=10)
    axes[0, i].set_xlabel('')
    if i == 0:
        axes[0, i].legend(title='Species', fontsize=8)

    # Add mean vertical lines per species
    for species, color in zip(['Adelie', 'Chinstrap', 'Gentoo'], ['#66C2A5', '#FC8D62', '#8DA0CB']):
        mean_val = penguins[penguins['species'] == species][col].mean()
        axes[0, i].axvline(mean_val, color=color, linestyle=':', linewidth=1.5)

    # ── Row 2: Boxplot per species ──
    sns.boxplot(
        data=penguins, x='species', y=col,
        palette='Set2', width=0.5,
        ax=axes[1, i], flierprops={'marker': 'o', 'markersize': 4}
    )
    axes[1, i].set_title(f'By Species\n{col_names[col]}', fontsize=10)
    axes[1, i].set_xlabel('')
    axes[1, i].set_ylabel('')

# TEACHER NOTE:
#   Row 1 (distributions) + Row 2 (boxplots) together tell the full story:
#   - Where is each species centered? (mean lines)
#   - How spread out are they? (boxplot width)
#   - Do they overlap? (overlapping distributions = harder to classify)

plt.tight_layout()
plt.savefig('c02_eda_report.png', dpi=150, bbox_inches='tight')
plt.show()


# ──────────────────────────────────────────────────────────────
# PROJECT 3: TIME SERIES ANALYSIS
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Time series = data collected over time (daily, monthly, yearly).
#   Key concepts to teach:
#     - Trend: overall direction over time
#     - Seasonality: repeating pattern (e.g., sales spike every December)
#     - Anomalies: unexpected spikes or drops
#   Matplotlib's fill_between and axvspan are key annotation tools.

print("Project 3: Time Series Analysis")

# Create monthly revenue data for 3 years
np.random.seed(10)
dates = pd.date_range(start='2021-01-01', end='2023-12-01', freq='MS')  # Monthly Start
trend = np.linspace(100, 180, len(dates))
seasonal = 20 * np.sin(2 * np.pi * np.arange(len(dates)) / 12)
noise = np.random.normal(0, 8, len(dates))
revenue = trend + seasonal + noise

df_time = pd.DataFrame({'Date': dates, 'Revenue': revenue})
df_time['MA3'] = df_time['Revenue'].rolling(window=3).mean()   # 3-month moving average

fig, ax = plt.subplots(figsize=(14, 6))

# Plot actual revenue (Matplotlib)
ax.plot(df_time['Date'], df_time['Revenue'],
        color='#3498DB', linewidth=1.2, alpha=0.6, label='Monthly Revenue')

# Plot 3-month moving average (smoother trend)
ax.plot(df_time['Date'], df_time['MA3'],
        color='#E74C3C', linewidth=2.5, label='3-Month Moving Avg')

# Shaded area between min/max (confidence band style)
ax.fill_between(df_time['Date'], df_time['Revenue'] - 10, df_time['Revenue'] + 10,
                alpha=0.15, color='#3498DB', label='±10 Range Band')

# Highlight Q4 (Oct-Dec) each year — seasonal peak
for year in [2021, 2022, 2023]:
    ax.axvspan(pd.Timestamp(f'{year}-10-01'), pd.Timestamp(f'{year}-12-31'),
               alpha=0.12, color='gold', label='Q4 (Oct–Dec)' if year == 2021 else '')

# Annotate a specific anomaly point
min_idx = df_time['Revenue'].idxmin()
ax.annotate(
    f"Dip: ₹{df_time.loc[min_idx, 'Revenue']:.0f}K",
    xy=(df_time.loc[min_idx, 'Date'], df_time.loc[min_idx, 'Revenue']),
    xytext=(df_time.loc[min_idx, 'Date'] + pd.DateOffset(months=3),
            df_time.loc[min_idx, 'Revenue'] + 25),
    arrowprops=dict(arrowstyle='->', color='black', lw=1.5),
    fontsize=10, color='black',
    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', edgecolor='gray')
)

# TEACHER NOTE:
#   ax.axvspan(xmin, xmax, ...) → shades a VERTICAL region (between two x values)
#   ax.axhspan(ymin, ymax, ...) → shades a HORIZONTAL region
#   ax.annotate(text, xy=point, xytext=label_pos, arrowprops=...) →
#       adds annotated arrows — critical for storytelling in charts!

ax.set_title('Monthly Revenue with Trend, Seasonality & Annotations\n(2021–2023)',
             fontsize=13, fontweight='bold')
ax.set_xlabel('Date')
ax.set_ylabel('Revenue (₹ Thousands)')
ax.legend(loc='upper left', fontsize=9)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('c03_time_series.png', dpi=150)
plt.show()


# ──────────────────────────────────────────────────────────────
# PROJECT 4: COMPARISON INFOGRAPHIC
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Here we mix 5 chart types in one figure like a magazine infographic.
#   Key skill: Choosing the RIGHT chart for each type of insight.
#   Tell students: "Every chart should answer ONE specific question."

print("Project 4: Multi-Chart Infographic")

tips = sns.load_dataset('tips')

fig = plt.figure(figsize=(18, 11))
fig.patch.set_facecolor('#1A1A2E')      # dark background
gs  = gridspec.GridSpec(2, 4, figure=fig, hspace=0.45, wspace=0.4)

title_kw = dict(fontsize=11, fontweight='bold', color='white', pad=8)
tick_kw  = dict(colors='#CCCCCC', labelsize=9)

axes_list = [
    fig.add_subplot(gs[0, 0]),     # violin
    fig.add_subplot(gs[0, 1:3]),   # scatter (wider)
    fig.add_subplot(gs[0, 3]),     # pie
    fig.add_subplot(gs[1, 0:2]),   # heatmap
    fig.add_subplot(gs[1, 2:]),    # bar
]

for ax in axes_list:
    ax.set_facecolor('#16213E')
    ax.tick_params(**tick_kw)
    ax.xaxis.label.set_color('#CCCCCC')
    ax.yaxis.label.set_color('#CCCCCC')
    for spine in ax.spines.values():
        spine.set_edgecolor('#444466')

# --- Violin plot ---
sns.violinplot(data=tips, x='day', y='tip', hue='sex', split=True,
               palette='Set2', inner='quart', ax=axes_list[0])
axes_list[0].set_title('Tip by Day & Gender', **title_kw)
axes_list[0].legend(fontsize=8, labelcolor='white', facecolor='#16213E')

# --- Scatter with regression ---
for sex, color in [('Male', '#3BCEAC'), ('Female', '#EE4266')]:
    subset = tips[tips['sex'] == sex]
    axes_list[1].scatter(subset['total_bill'], subset['tip'],
                         color=color, alpha=0.6, s=50, label=sex)
    m, b = np.polyfit(subset['total_bill'], subset['tip'], 1)
    x_r = np.linspace(subset['total_bill'].min(), subset['total_bill'].max(), 100)
    axes_list[1].plot(x_r, m*x_r + b, color=color, linewidth=2, linestyle='--')
axes_list[1].set_title('Total Bill vs Tip (with Regression Lines)', **title_kw)
axes_list[1].set_xlabel('Total Bill ($)')
axes_list[1].set_ylabel('Tip ($)')
axes_list[1].legend(fontsize=9, labelcolor='white', facecolor='#16213E')

# --- Donut pie ---
day_counts = tips['day'].value_counts()
colors_pie = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
axes_list[2].pie(day_counts.values, labels=day_counts.index, colors=colors_pie,
                 autopct='%1.0f%%', startangle=90, pctdistance=0.75,
                 wedgeprops=dict(width=0.55))
axes_list[2].set_title('Visits by Day', **title_kw)
centre_circle = plt.Circle((0, 0), 0.45, color='#16213E')
axes_list[2].add_patch(centre_circle)

# --- Heatmap ---
pivot = tips.groupby(['day', 'time'])['tip'].mean().unstack()
sns.heatmap(pivot, annot=True, fmt='.2f', cmap='YlOrRd',
            ax=axes_list[3], linewidths=0.5, cbar_kws={'label': 'Avg Tip ($)'})
axes_list[3].set_title('Avg Tip by Day & Time', **title_kw)
axes_list[3].tick_params(colors='#CCCCCC')

# --- Horizontal bar chart ---
smoker_avg = tips.groupby(['day', 'smoker'])['tip'].mean().unstack()
smoker_avg.plot(kind='barh', ax=axes_list[4], color=['#E74C3C', '#2ECC71'],
                edgecolor='white', linewidth=0.5)
axes_list[4].set_title('Avg Tip: Smoker vs Non-Smoker by Day', **title_kw)
axes_list[4].set_xlabel('Average Tip ($)')
axes_list[4].legend(['Smoker', 'Non-Smoker'], fontsize=9,
                     labelcolor='white', facecolor='#16213E')

fig.suptitle('🍽️  Restaurant Tips — Data Visualization Infographic',
             fontsize=16, fontweight='bold', color='white', y=1.01)

plt.savefig('c04_infographic.png', dpi=150, bbox_inches='tight',
            facecolor=fig.get_facecolor())
plt.show()


# ──────────────────────────────────────────────────────────────
# PROJECT 5: PUBLICATION-READY FIGURE
# ──────────────────────────────────────────────────────────────
# TEACHER NOTE:
#   Academic papers, reports, and presentations need HIGH-QUALITY figures.
#   Tips for publication quality:
#     - Use vector-friendly fonts (no raster fonts)
#     - dpi=300 minimum (300–600 for print)
#     - Clean, minimal style (no chartjunk)
#     - Consistent colors (use a palette, not random colors)
#     - Always label units on axes
#     - Use tight_layout() to avoid clipping

print("Project 5: Publication-Ready Figure")

sns.set_theme(style='ticks', font='serif', font_scale=1.2)   # serif font for academic look

penguins = sns.load_dataset('penguins').dropna()

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# ── Left: Regression plot with species separation ──
for species, marker, color in zip(
    ['Adelie', 'Chinstrap', 'Gentoo'],
    ['o', 's', '^'],
    ['#E74C3C', '#3498DB', '#2ECC71']
):
    subset = penguins[penguins['species'] == species]
    axes[0].scatter(subset['flipper_length_mm'], subset['body_mass_g'],
                    label=species, color=color, marker=marker, s=60, alpha=0.7, edgecolors='k', linewidths=0.4)
    m, b = np.polyfit(subset['flipper_length_mm'], subset['body_mass_g'], 1)
    x_r = np.linspace(subset['flipper_length_mm'].min(), subset['flipper_length_mm'].max(), 100)
    axes[0].plot(x_r, m*x_r + b, color=color, linewidth=1.8, linestyle='--', alpha=0.8)

axes[0].set_xlabel('Flipper Length (mm)', fontsize=12)
axes[0].set_ylabel('Body Mass (g)', fontsize=12)
axes[0].set_title('(A) Flipper Length vs Body Mass by Species', fontsize=12, loc='left')
axes[0].legend(title='Species', frameon=True, fontsize=10)
sns.despine(ax=axes[0])   # removes top and right spines for clean academic look

# ── Right: Violin + strip overlay ──
sns.violinplot(data=penguins, x='species', y='culmen_length_mm' if 'culmen_length_mm' in penguins.columns else 'bill_length_mm',
               palette=['#E74C3C', '#3498DB', '#2ECC71'],
               inner=None, alpha=0.6, ax=axes[1])
sns.stripplot(data=penguins, x='species', y='culmen_length_mm' if 'culmen_length_mm' in penguins.columns else 'bill_length_mm',
              color='black', size=3, alpha=0.4, jitter=True, ax=axes[1])
axes[1].set_xlabel('Species', fontsize=12)
axes[1].set_ylabel('Bill Length (mm)', fontsize=12)
axes[1].set_title('(B) Bill Length Distribution by Species', fontsize=12, loc='left')
sns.despine(ax=axes[1])

# TEACHER NOTE:
#   sns.despine() → removes the top and right axis borders (spines).
#   This is standard in scientific/academic figures!
#   (A), (B) labels → standard academic multi-panel figure labeling.
#   'loc=left' in set_title → left-aligns the title.

plt.tight_layout()
plt.savefig('c05_publication_figure.png', dpi=300, bbox_inches='tight')   # 300 dpi for print quality
plt.show()

print("Publication figure saved at 300 DPI — print ready!")


# ──────────────────────────────────────────────────────────────
# BONUS: DECISION GUIDE — WHICH LIBRARY TO USE?
# ──────────────────────────────────────────────────────────────

print("""
╔══════════════════════════════════════════════════════════════╗
║          DECISION GUIDE: MATPLOTLIB vs SEABORN              ║
╠══════════════════════════════════════════════════════════════╣
║ USE MATPLOTLIB WHEN:          USE SEABORN WHEN:             ║
║  • You need pixel-perfect      • Working with Pandas         ║
║    control over every detail   • Need stats (CI, KDE, etc.) ║
║  • Custom annotations          • Quick EDA exploration      ║
║  • Subplots with complex        • Need beautiful defaults    ║
║    layouts (gridspec)           • Categorical comparisons   ║
║  • Animations                  • Heatmaps / pair plots      ║
║  • Non-statistical charts      • hue / style / size params  ║
╠══════════════════════════════════════════════════════════════╣
║ COMBINE WHEN:                                               ║
║  • Use seaborn for the chart, matplotlib for annotation     ║
║  • seaborn returns ax objects → matplotlib methods work!   ║
║  • Professional dashboards and reports                      ║
╠══════════════════════════════════════════════════════════════╣
║ CHART TYPE → BEST TOOL:                                     ║
║  Line chart     → matplotlib (plt.plot)                     ║
║  Bar chart      → seaborn (sns.barplot with CI) or plt.bar  ║
║  Histogram      → seaborn (sns.histplot with kde=True)      ║
║  Box plot       → seaborn (sns.boxplot, prettier defaults)  ║
║  Violin plot    → seaborn only                              ║
║  Scatter        → seaborn (hue/style/size features)         ║
║  Heatmap        → seaborn (sns.heatmap)                     ║
║  Pie/Donut      → matplotlib (plt.pie)                      ║
║  Pair plot      → seaborn (sns.pairplot)                    ║
║  Regression     → seaborn (sns.regplot) or scatter+polyfit  ║
║  Time series    → matplotlib (better date handling)         ║
║  Subplots grid  → matplotlib gridspec                       ║
╚══════════════════════════════════════════════════════════════╝
""")


# ============================================================
# FINAL TEACHING SUMMARY
# ============================================================
# MATPLOTLIB KEY OBJECTS:
#   Figure → the full canvas    (plt.figure() or plt.subplots())
#   Axes   → one plot panel     (ax = fig.add_subplot())
#   Artist → every drawn element (lines, text, patches, etc.)
#
# SEABORN KEY CONCEPT: DATA-CENTRIC API
#   sns.barplot(data=df, x='col1', y='col2', hue='col3')
#   You pass the DATAFRAME and COLUMN NAMES — seaborn handles the rest!
#
# BOTH LIBRARIES OUTPUT: matplotlib Axes objects
#   → so you can always use ax.set_title(), ax.annotate(), etc.
#      after any seaborn call!
#
# QUALITY CHECKLIST FOR EVERY CHART:
#   ✅ Title that answers "what is this chart showing?"
#   ✅ Axis labels with units (not just variable names)
#   ✅ Legend (if multiple categories/series)
#   ✅ Appropriate scale (does Y-axis start at 0? Should it?)
#   ✅ Source label for real data
#   ✅ Color-blind safe palette for presentations
# ============================================================

print("\n✅ All combined projects saved!")
print("Files: c01_sales_dashboard.png, c02_eda_report.png,")
print("       c03_time_series.png, c04_infographic.png,")
print("       c05_publication_figure.png")
