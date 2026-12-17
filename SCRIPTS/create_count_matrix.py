
import pandas as pd
from pathlib import Path

# Define project folders
project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data" / "GSE227679_Extracted"
results_folder = project_folder / "RESULTS"

# Create RESULTS folder if it does not exist
results_folder.mkdir(exist_ok=True)

# Find all compressed CSV files
files = sorted(data_folder.glob("*.csv.gz"))

print("Total sample files found:", len(files))

if len(files) != 44:
    raise ValueError("Expected 44 sample files. Please check the data folder.")

count_data = {}

# Read each sample file
for file in files:
    print("Reading:", file.name)

    df = pd.read_csv(file, header=0, index_col=0)

    if df.shape[1] != 1:
        raise ValueError(f"Unexpected number of count columns in {file.name}")

    counts = pd.to_numeric(df.iloc[:, 0], errors="raise")

    if counts.isna().any() or (counts < 0).any():
        raise ValueError(f"Invalid count values in {file.name}")

    if not (counts % 1 == 0).all():
        raise ValueError(f"Non-integer counts found in {file.name}")

    if df.index.has_duplicates:
        raise ValueError(f"Duplicate gene IDs found in {file.name}")

    sample_name = file.name.removesuffix(".csv.gz")
    count_data[sample_name] = counts

# Combine samples using gene IDs
count_matrix = pd.DataFrame(count_data)

# Check the final matrix
print("\nCount matrix shape:", count_matrix.shape)
print("Missing values:", count_matrix.isna().sum().sum())

if count_matrix.isna().any().any():
    raise ValueError("Some gene IDs are missing between samples.")

# Save the count matrix
output_file = results_folder / "gene_count_matrix.csv"
count_matrix.to_csv(output_file)

print("\nSUCCESS! Count matrix created.")
print("Saved at:", output_file)
