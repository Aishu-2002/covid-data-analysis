import pandas as pd
import matplotlib.pyplot as plt

# ------------------- Load dataset -------------------
df = pd.read_csv("covid_data_long.csv")

# Standardize column names (make lowercase for easy matching)
df.columns = df.columns.str.strip().str.lower()
print("Standardized columns:", df.columns.tolist())


print("Columns in dataset:", list(df.columns))
print(df.head())

# ------------------- Detect cases & deaths columns -------------------
cases_col = None
deaths_col = None

for col in df.columns:
    col_lower = col.lower()
    if "case" in col_lower or "confirm" in col_lower:
        cases_col = col
    if "death" in col_lower:
        deaths_col = col

print(f"Detected cases column: {cases_col}")
print(f"Detected deaths column: {deaths_col}")

# Convert to numeric
if cases_col:
    df[cases_col] = pd.to_numeric(df[cases_col], errors="coerce")
if deaths_col:
    df[deaths_col] = pd.to_numeric(df[deaths_col], errors="coerce")

df = df.fillna(0)

# ------------------- Line chart (Cases vs Deaths) -------------------
if "date" in df.columns and cases_col and deaths_col:
    plt.figure(figsize=(10, 6))
    plt.plot(df["date"], df[cases_col], label="Total Cases", color="blue")
    plt.plot(df["date"], df[deaths_col], label="Total Deaths", color="red")
    plt.xlabel("Date")
    plt.ylabel("Count")
    plt.title("Covid-19 Cases vs Deaths (India)")
    plt.legend()
    plt.xticks(rotation=45)
    plt.gca().xaxis.set_major_locator(plt.MaxNLocator(10))
    plt.tight_layout()
    plt.show()
else:
    print("⚠️ Could not plot Cases vs Deaths (missing columns).")

# ------------------- Daily New Cases -------------------
if cases_col and "date" in df.columns:
    df["new_cases"] = df[cases_col].diff().fillna(0)

    plt.figure(figsize=(10, 6))
    plt.bar(df["date"], df["new_cases"], color="orange")
    plt.xlabel("Date")
    plt.ylabel("New Cases")
    plt.title("Daily New Covid-19 Cases (India)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
else:
    print("⚠️ Could not plot Daily New Cases (missing columns).")

