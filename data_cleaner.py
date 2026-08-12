import pandas as pd

# Load the messy data
df = pd.read_csv("messy_data.csv")

print("Original data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing email addresses
df["Email"] = df["Email"].fillna("Not Provided")

# Fill missing ages with the average age
df["Age"] = df["Age"].fillna(df["Age"].mean()).round().astype(int)

# Standardize names and cities
df["Name"] = df["Name"].str.title()
df["City"] = df["City"].str.title()

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nData cleaning complete! ✅")
print(f"Original rows: {len(pd.read_csv('messy_data.csv'))}")
print(f"Cleaned rows: {len(df)}")
print("Saved as: cleaned_data.csv")