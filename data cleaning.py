import pandas as pd

# Load dataset
df = pd.read_csv("customers-100.csv")

print("Original Shape:", df.shape)

# Remove duplicates
df = df.drop_duplicates()

# Remove missing values
df = df.dropna()

# Clean text columns
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip()

# Save cleaned data
df.to_csv("cleaned_customers.csv", index=False)

print("Cleaning completed!")
print("New Shape:", df.shape)