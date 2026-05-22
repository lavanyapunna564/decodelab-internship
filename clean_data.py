import pandas as pd

# Load dataset
df = pd.read_csv("raw_data.csv")

print("Original Data:")
print(df)

# Fill missing values
df["Age"] = df["Age"].replace("twenty five", 25)
df["Age"] = df["Age"].fillna(23)

df["City"] = df["City"].fillna("Hyderabad")

# Fix salary column
df["Salary"] = df["Salary"].replace("thirty thousand", 30000)

# Remove duplicates
df = df.drop_duplicates()

# Fix names capitalization
df["Name"] = df["Name"].str.title()

# Convert date format
df["Join_Date"] = pd.to_datetime(df["Join_Date"], format='mixed', dayfirst=True)
df["Join_Date"] = df["Join_Date"].dt.strftime("%d-%m-%Y")

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned Data:")
print(df)

print("\nData cleaning completed successfully!")