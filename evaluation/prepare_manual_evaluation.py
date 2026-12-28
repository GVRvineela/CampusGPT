
import pandas as pd
from pathlib import Path

folder = Path(__file__).parent

# Load both CSV files
manual = pd.read_csv(folder / "manual_evaluation.csv")
results = pd.read_csv(folder / "evaluation_results_v3.csv")

# Select actual results from V3
results = results[
    [
        "Category",
        "Question",
        "Answer",
        "Response_Time_Seconds",
        "Memory_Usage_MB",
        "Best_Similarity"
    ]
]

# Rename columns for clarity
results = results.rename(columns={
    "Answer": "Actual_Answer"
})

# Match answers using category and question
manual = manual.merge(
    results,
    on=["Category", "Question"],
    how="left"
)

# Save the updated evaluation sheet
manual.to_csv(
    folder / "manual_evaluation.csv",
    index=False
)

print("Actual answers added successfully!")
print("Total questions:", len(manual))
print("Missing answers:", manual["Actual_Answer"].isna().sum())
print("Manual evaluation sheet updated.")
