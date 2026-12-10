from pathlib import Path
import numpy as np
import pandas as pd

data_folder = Path("data")
dirty_file = data_folder / "heart_dirty.csv"
clean_file = data_folder / "heart_cleaned.csv"

df = pd.read_csv(dirty_file, sep=";")

df = df.dropna(how="all").reset_index(drop=True)
df = df.drop_duplicates().reset_index(drop=True)

if "Patient_Info" in df.columns:
    df["Patient_Info"] = df["Patient_Info"].astype(str).str.strip()
    df.loc[df["Patient_Info"].isin(["nan", "None", ""]), "Patient_Info"] = np.nan

    parts = df["Patient_Info"].str.split("|", expand=True)
    df["Patient_Gender_Clean"] = parts[0].str.strip().str.lower()
    if parts.shape[1] > 1:
        df["Patient_Target_Info"] = parts[1].str.strip()

if "Exam_Date" in df.columns:
    clean_dates = df["Exam_Date"].astype(str).str.strip().str.lstrip("D")
    df["Exam_Date_Clean"] = pd.to_datetime(clean_dates, errors="coerce")

num_cols = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal",
    "target",
]

for col in num_cols:
    if col in df.columns:
        df[col] = df[col].replace(["?", "N/A", "na", ""], np.nan)
        df[col] = pd.to_numeric(df[col], errors="coerce")

df.loc[(df["age"] < 1) | (df["age"] > 110), "age"] = np.nan
df.loc[(df["chol"] < 50) | (df["chol"] > 600), "chol"] = np.nan
df.loc[(df["trestbps"] < 50) | (df["trestbps"] > 250), "trestbps"] = np.nan

for col in ["age", "trestbps", "chol", "thalach"]:
    if col in df.columns:
        df[col] = df[col].fillna(df[col].median())

for col in [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "slope",
    "ca",
    "thal",
    "target",
]:
    if col in df.columns:
        df[col] = df[col].round().astype("Int64")

df.to_csv(clean_file, index=False)

print("Saved cleaned file:", clean_file)
print("Final shape:", df.shape)