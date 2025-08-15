# ---- Import libraries ----
import pandas as pd
import matplotlib.pyplot as plt

# ---- Load dataset ----
file_path = "Bigfoot.csv"   # مسیر فایل CSV
df = pd.read_csv(file_path)

# ---- Step 1: Data Cleaning ----

# 1. حذف رکوردهای تکراری
df_cleaned = df.drop_duplicates()

# 2. حذف سال‌های غیرمنطقی (قبل از 1900 یا بعد از 2025)
df_cleaned = df_cleaned[(df_cleaned['Year'] >= 1900) & (df_cleaned['Year'] <= 2025)]

# 3. حذف ردیف‌هایی که ستون Month مقدار خالی دارند
df_cleaned = df_cleaned.dropna(subset=['Month'])

# 4. یکسان‌سازی فرمت متن‌ها
df_cleaned['State'] = df_cleaned['State'].str.strip().str.title()
df_cleaned['Season'] = df_cleaned['Season'].str.strip().str.title()

# ---- Step 2: Basic Analysis ----

# گزارش‌ها بر اساس سال
reports_by_year = df_cleaned['Year'].value_counts().sort_index()

# گزارش‌ها بر اساس ایالت (۱۰ ایالت برتر)
reports_by_state = df_cleaned['State'].value_counts().head(10)

# گزارش‌ها بر اساس Class
reports_by_class = df_cleaned['Class'].value_counts()

# گزارش‌ها بر اساس فصل
reports_by_season = df_cleaned['Season'].value_counts()

# ---- Step 3: Visualization ----

# 1. نمودار تعداد گزارش‌ها بر اساس سال
plt.figure(figsize=(10,6))
plt.plot(reports_by_year.index, reports_by_year.values, marker='o')
plt.title('Number of Reports by Year')
plt.xlabel('Year')
plt.ylabel('Number of Reports')
plt.grid(True)
plt.show()

# 2. نمودار ۱۰ ایالت با بیشترین گزارش
plt.figure(figsize=(10,6))
reports_by_state.plot(kind='bar', color='skyblue')
plt.title('Top 10 States by Number of Reports')
plt.xlabel('State')
plt.ylabel('Number of Reports')
plt.xticks(rotation=45)
plt.show()

# 3. نمودار گزارش‌ها بر اساس Class
plt.figure(figsize=(6,6))
reports_by_class.plot(kind='bar', color='orange')
plt.title('Reports by Class')
plt.xlabel('Class')
plt.ylabel('Number of Reports')
plt.show()

# 4. نمودار درصد گزارش‌ها بر اساس فصل
plt.figure(figsize=(6,6))
reports_by_season.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Reports by Season')
plt.ylabel('')
plt.show()
