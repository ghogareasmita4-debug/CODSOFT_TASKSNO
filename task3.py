
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("cleaned_students.csv")

# Set dashboard style
sns.set_theme(style="whitegrid")

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Dashboard title
fig.suptitle("Student Performance Dashboard", fontsize=16)

# Chart 1: Student Marks
sns.barplot(data=df, x="Name", y="Marks", ax=axes[0, 0])
axes[0, 0].set_title("Student Marks")

# Chart 2: Marks Distribution
sns.histplot(data=df, x="Marks", bins=5, ax=axes[0, 1])
axes[0, 1].set_title("Distribution of Marks")

# Chart 3: Age Distribution
sns.countplot(data=df, x="Age", ax=axes[1, 0])
axes[1, 0].set_title("Number of Students by Age")

# Chart 4: Age vs Marks
sns.scatterplot(data=df, x="Age", y="Marks", hue="Name",
                s=100, ax=axes[1, 1])
axes[1, 1].set_title("Age vs Marks")

# Adjust dashboard layout
plt.tight_layout()

# Display dashboard
plt.show()

# Display summary
print("Student Performance Summary")
print("---------------------------")
print("Total Students:", len(df))
print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
