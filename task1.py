
import pandas as pd

# Load the dataset
df = pd.read_csv("data.csv/students.csv")

print("Pandas is working!")

# Display first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Dataset information
print("\nDataset information:")
df.info()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())
df = df.drop_duplicates()
df = df.dropna()
# Convert Age and Marks into integers
df["Age"] = df["Age"].astype(int)
df["Marks"] = df["Marks"].astype(int)
# Display cleaned dataset
print("\nCleaned dataset:")
print(df)

# Save cleaned dataset
df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Calculate marks
print("\nAverage Marks:")
print(df["Marks"].mean())

print("\nHighest Marks:")
print(df["Marks"].max())

print("\nLowest Marks:")
print(df["Marks"].min())

# Student with highest marks
print("\nStudent with highest marks:")
print(df.loc[df["Marks"].idxmax()])
