
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load customer dataset
df = pd.read_csv("customer_data.csv")

# Display customer data
print("Customer Data:")
print(df)

# Dataset information
print("\nDataset Information:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Average customer age
print("\nAverage Customer Age:")
print(df["Age"].mean())

# Average annual income
print("\nAverage Annual Income:")
print(df["AnnualIncome"].mean())

# Average spending score
print("\nAverage Spending Score:")
print(df["SpendingScore"].mean())

# Total purchase amount
print("\nTotal Purchase Amount:")
print(df["PurchaseAmount"].sum())

# Gender distribution
print("\nCustomer Gender Distribution:")
print(df["Gender"].value_counts())

# Set chart style
sns.set_theme(style="whitegrid")

# Spending score by gender
sns.boxplot(data=df, x="Gender", y="SpendingScore")
plt.title("Spending Score by Gender")
plt.show()

# Annual income vs purchase amount
sns.scatterplot(
    data=df,
    x="AnnualIncome",
    y="PurchaseAmount",
    hue="Gender"
)
plt.title("Annual Income vs Purchase Amount")
plt.show()

# Customer age distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Age"], bins=6, edgecolor="black")
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.show()
