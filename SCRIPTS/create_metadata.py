

import os
import csv
import re

# Find the main project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Folder containing the extracted files
data_folder = os.path.join(
    BASE_DIR, "data", "GSE227679_Extracted"
)

# Output metadata file
output_file = os.path.join(BASE_DIR, "data", "sample_metadata.csv")

metadata = []

# Read all filenames
for filename in os.listdir(data_folder):

    if filename.lower().endswith(".csv.gz"):

        match = re.match(
            r"(GSM\d+)_(\d+)-(normal|tumor)-tissue\.csv\.gz$",
            filename,
            re.IGNORECASE
        )

        if match:
            gsm_id = match.group(1)
            patient_id = match.group(2)
            tissue_type = match.group(3).capitalize()

            metadata.append([
                gsm_id,
                patient_id,
                tissue_type,
                filename
            ])

# Sort by patient ID
metadata.sort(key=lambda row: (row[1], row[2]))

# Save metadata
with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "GSM_ID",
        "Patient_ID",
        "Tissue_Type",
        "File_Name"
    ])

    writer.writerows(metadata)

print("Metadata created successfully!")
print("Total samples found:", len(metadata))
print("Saved at:", output_file)
