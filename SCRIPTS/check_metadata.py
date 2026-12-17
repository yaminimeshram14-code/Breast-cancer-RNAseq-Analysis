import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
metadata_file = project_folder / "data" / "sample_metadata.csv"

metadata = pd.read_csv(metadata_file)

print("Total samples:", len(metadata))

print("\nSamples by tissue type:")
print(metadata["Tissue_Type"].value_counts())

print("\nSamples per patient:")
patient_counts = metadata.groupby(
    ["Patient_ID", "Tissue_Type"]
).size().unstack(fill_value=0)

print(patient_counts)

# Check whether every patient has one normal and one tumour sample
valid_pairs = (
    (patient_counts["Normal"] == 1) &
    (patient_counts["Tumor"] == 1)
)

print("\nPatients with both samples:", valid_pairs.sum())
print("Patients with incomplete pairs:", (~valid_pairs).sum())

if len(metadata) == 44 and valid_pairs.all():
    print("\nSUCCESS: All 22 patient pairs are present.")
else:
    print("\nCHECK REQUIRED: Metadata needs inspection.")
