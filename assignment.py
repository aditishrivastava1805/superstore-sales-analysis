import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_excel(r"C:\Users\ADITI\Desktop\datascience\Superstore.csv.xlsx")
print(df.head())
df.head()
df.shape
df.columns
df.describe()
df['Category'].value_counts()
df['Region'].value_counts()
df.nunique()

# Sales by Category
df.groupby('Category')['Sales'].sum().plot(kind='bar')
plt.title("Total Sales by Category")
plt.show()

# Profit by Region
df.groupby('Region')['Profit'].sum().plot(kind='bar')
plt.title("Total Profit by Region")
plt.show()

# Sales distribution
df['Sales'].hist(bins=20)
plt.title("Sales Distribution")
plt.show()
