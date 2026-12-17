import os
import pandas as pd

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

data_folder = os.path.join(
    BASE_DIR, "data", "GSE227679_Extracted"
)

files = sorted([
    f for f in os.listdir(data_folder)
    if f.lower().endswith(".csv.gz")
])

print("Total sample files:", len(files))

reference_genes = None
all_match = True

for filename in files:

    file_path = os.path.join(data_folder, filename)

    df = pd.read_csv(file_path, header=0, dtype=str)

    genes = df.iloc[:, 0].dropna().astype(str).str.strip()

    gene_set = set(genes)

    duplicate_count = genes.duplicated().sum()

    print("\nFile:", filename)
    print("Gene entries:", len(genes))
    print("Unique genes:", len(gene_set))
    print("Duplicate gene IDs:", duplicate_count)

    if reference_genes is None:
        reference_genes = gene_set

    else:
        if gene_set != reference_genes:
            all_match = False
            print("Gene IDs differ from reference.")

print("\n----- FINAL QUALITY CHECK -----")

if all_match and reference_genes is not None:
    print("SUCCESS: All files contain the same gene IDs.")

else:
    print("WARNING: Some files have different gene IDs.")

print("Reference unique genes:", len(reference_genes))
