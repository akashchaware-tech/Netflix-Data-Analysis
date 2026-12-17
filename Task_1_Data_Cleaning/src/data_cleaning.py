import pandas as pd

df = pd.read_csv("dataset/netflix_titles.csv")

print(df.head())
print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nColumn Names:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())



df["director"] = df["director"].fillna("Not Available")
df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Not Available")


# Handle missing values
df["director"] = df["director"].fillna("Not Available")
df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Not Available")

# Check missing values after filling
print("\nMissing Values After Filling:")
print(df[["director", "cast", "country"]].isnull().sum())


print("\nRemaining Missing Values:")
print(df[["date_added", "rating", "duration"]].isnull().sum())


# Fill remaining missing values
df["date_added"] = df["date_added"].fillna("Not Available")
df["rating"] = df["rating"].fillna("Not Available")
df["duration"] = df["duration"].fillna("Not Available")

# Check missing values
print("\nFinal Missing Values:")
print(df.isnull().sum())

df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    format="%B %d, %Y",
    errors="coerce"
)


# Check data type
print("\nDate Column Data Type:")
print(df["date_added"].dtype)

# Display sample dates
print(df["date_added"].head(10))


print("\nMissing Dates:")
print(df["date_added"].isnull().sum())


print("\nRating Values:")
print(df["rating"].value_counts())

print("\nDuration Values:")
print(df["duration"].value_counts().head(10))

print("\nIncorrect Rating Records:")
print(df[df["rating"].str.contains("min", na=False)])


# Correct incorrect rating and duration values

incorrect_data = df["rating"].str.contains("min", na=False)

df.loc[incorrect_data, "duration"] = df.loc[incorrect_data, "rating"]

df.loc[incorrect_data, "rating"] = "Not Available"

# Verify correction
print("\nCorrected Records:")
print(df.loc[incorrect_data, ["title", "rating", "duration"]])


print("\nCheck Incorrect Rating Values:")
print(df[df["rating"].str.contains("min", na=False)])



# Save cleaned dataset
df.to_csv("output/cleaned_netflix_data.csv", index=False)

print("\nCleaned dataset saved successfully!")



# Final quality checks
print("\nFinal Dataset Shape:")
print(df.shape)

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nTotal Duplicate Records:")
print(df.duplicated().sum())


df.to_csv("output/cleaned_netflix_data.csv", index=False)