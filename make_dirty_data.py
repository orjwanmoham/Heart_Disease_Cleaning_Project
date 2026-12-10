from pathlib import Path
import numpy as np
import pandas as pd

data_folder = Path("data")
input_file = data_folder / "heart.csv"
output_file = data_folder / "heart_dirty.csv"

df = pd.read_csv(input_file)
dirty = df.copy()

dirty["Patient_Info"] = np.where(
    dirty["sex"] == 1,
    "mALe | Target_" + dirty["target"].astype(str),
    "feMALE | Target_" + dirty["target"].astype(str),
)
dirty.loc[5, "Patient_Info"] = "Male_Only"
dirty.loc[12, "Patient_Info"] = "female_only"

dates = pd.date_range(start="2024-01-01", periods=len(dirty), freq="D")
dirty["Exam_Date"] = "D" + dates.strftime("%Y-%m-%d")
dirty.loc[4, "Exam_Date"] = "D2024-99-13"
dirty.loc[19, "Exam_Date"] = "D2024-02-31"

dirty.loc[2, "chol"] = np.nan
dirty.loc[7, "chol"] = np.nan
dirty.loc[10, "trestbps"] = np.nan
dirty.loc[16, "Patient_Info"] = np.nan

dirty["thalach"] = dirty["thalach"].astype(object)
dirty["age"] = dirty["age"].astype(object)
dirty.loc[14, "thalach"] = "?"
dirty.loc[18, "age"] = "?"
dirty.loc[21, "thalach"] = "N/A"

dirty.loc[3, "age"] = -5
dirty.loc[6, "age"] = 150
dirty.loc[11, "chol"] = 920
dirty.loc[15, "trestbps"] = 340

dups = dirty.iloc[:4].copy()
dirty = pd.concat([dirty, dups], ignore_index=True)

empty = pd.DataFrame(np.nan, index=[0, 1], columns=dirty.columns)
dirty = pd.concat([dirty.iloc[:5], empty, dirty.iloc[5:]], ignore_index=True)

dirty.to_csv(output_file, sep=";", index=False)

print("Done:", output_file)
print("Rows before:", len(df), "Rows after:", len(dirty))