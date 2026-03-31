# Data Visualization Charts and Their Usage

This document explains the **common types of charts used in data analysis**, what they show, and when to use them.

---

## 1️⃣ Bar Chart / Column Chart
**Description:**
- Shows values for different categories.
- Bars can be vertical (column) or horizontal.

**Use Case:**
- Compare sales of products.
- Compare revenue by month.
- Compare number of customers per region.

**Example:**
```python
sns.barplot(x="Category", y="Revenue", data=df)
```

---

## 2️⃣ Count Plot
**Description:**
- Special bar chart for categorical data.
- Automatically counts how many times each category appears.

**Use Case:**
- Count how many customers bought each product.
- Count votes per candidate.

**Example:**
```python
sns.countplot(x="Product", data=df)
```

---

## 3️⃣ Line Chart
**Description:**
- Shows trends over time.
- Points are connected with lines.

**Use Case:**
- Monthly sales trend.
- Stock prices over time.
- Temperature changes over a week.

**Example:**
```python
sns.lineplot(x="Month", y="Revenue", data=df)
```

---

## 4️⃣ Pie Chart
**Description:**
- Shows parts of a whole.
- Each slice = percentage of total.

**Use Case:**
- Market share of companies.
- Percentage of sales per product category.

**Example:**
```python
df['Category'].value_counts().plot.pie(autopct="%1.1f%%")
```

---

## 5️⃣ Histogram
**Description:**
- Shows distribution of numeric data.
- Divides data into bins (ranges) and counts frequency.

**Use Case:**
- Age distribution of customers.
- Exam score distribution.
- Salary ranges of employees.

**Example:**
```python
sns.histplot(df["Age"], bins=10)
```

---

## 6️⃣ Scatter Plot
**Description:**
- Shows relationship between 2 numeric variables.
- Each point = one observation.

**Use Case:**
- Height vs Weight of people.
- Advertising spend vs Revenue.
- Temperature vs Ice cream sales.

**Example:**
```python
sns.scatterplot(x="Ad_Spend", y="Revenue", data=df)
```

---

## 7️⃣ Box Plot / Whisker Plot
**Description:**
- Shows distribution of data (median, quartiles, min, max).
- Can detect outliers.

**Use Case:**
- Salary distribution.
- Exam score distribution.
- Compare revenue across categories.

**Example:**
```python
sns.boxplot(x="Category", y="Revenue", data=df)
```

---

## 8️⃣ Area Chart
**Description:**
- Like a line chart but area under line is filled.
- Shows trend and cumulative value.

**Use Case:**
- Cumulative sales over months.
- Website traffic over time.

**Example:**
```python
df.groupby("Month")["Revenue"].sum().plot.area()
```

---

## 9️⃣ Stacked Bar Chart
**Description:**
- Shows composition of categories in each bar.
- Each bar is divided into segments.

**Use Case:**
- Sales of products broken down by region.
- Revenue from different categories each month.

---

## 10️⃣ Heatmap
**Description:**
- Visual representation of matrix/table.
- Colors represent intensity/value.

**Use Case:**
- Correlation between variables.
- Confusion matrix in ML.
- Sales performance across regions & months.

**Example:**
```python
sns.heatmap(df.corr(), annot=True)
```

---

## 🔹 Summary Table

| Chart Type | X-axis | Y-axis | Best For |
|-----------|--------|--------|-----------|
| Bar / Column | Category | Value | Compare categories |
| Count Plot | Category | Count | Count occurrences |
| Line | Time | Value | Trends over time |
| Pie | Category | % | Part of whole |
| Histogram | Numeric | Frequency | Distribution |
| Scatter | Numeric | Numeric | Relationship between 2 variables |
| Box | Category | Numeric | Distribution, outliers |
| Area | Time | Value | Trend & cumulative |
| Stacked Bar | Category | Value | Composition per category |
| Heatmap | Matrix | Matrix | Correlation or intensity |

