# Breast-cancer-RNAseq-Analysis
Differential gene expression analysis of breast cancer RNA-seq data (GSE227679) using R and DESeq2 to identify upregulated and downregulated genes in tumour and normal tissues.
# Breast Cancer RNA-seq Analysis

## Project Overview

This project analyses a public breast cancer RNA-seq dataset to identify genes that show differences in expression between normal and tumour breast tissue samples.
The analysis uses R and the DESeq2 package to perform differential gene expression analysis.

## Biological Question

Which genes show significant differences in expression between normal and breast tumour tissue samples?

## Dataset Information

- **Database:** Gene Expression Omnibus (GEO)
- **GEO Accession:** GSE227679
- **Total samples:** 44
- **Normal samples:** 22
- **Tumour samples:** 22
- **Study design:** 22 matched patient pairs
- **Total genes in count matrix:** 41,124

## Tools and Packages

- R
- DESeq2
- ggplot2
- pheatmap
- org.Hs.eg.db
- AnnotationDbi

## Project Structure

```text
Breast-Cancer-RNAseq-Analysis/
│
├── data/
│   ├── sample_metadata.csv
│   └── GSE227679_Extracted/
│
├── RESULTS/
│   ├── gene_count_matrix.csv
│   ├── DESeq2_all_results.csv
│   ├── DESeq2_significant_genes.csv
│   ├── Significant_Genes_Annotated.csv
│   ├── Top_10_Upregulated_Genes.csv
│   ├── Top_10_Downregulated_Genes.csv
│   ├── Volcano_Plot.png
│   ├── MA_Plot.png
│   ├── PCA_Plot.png
│   └── Heatmap.png
│
├── SCRIPTS/
│   ├── RNAseq_Analysis.R
│   └── Gene_Annotation.R
│
├── REPORT/
│   └── Final_Interpretation.docx
│
└── README.md
```

## Analysis Workflow

1. Obtained the public RNA-seq dataset from GEO.
2. Organised gene count data and sample metadata.
3. Created a gene count matrix containing 41,124 genes and 44 samples.
4. Performed differential gene expression analysis using DESeq2.
5. Used the design formula `~ Patient_ID + Tissue_Type` to account for matched patient pairs.
6. Identified significantly differentially expressed genes.
7. Annotated genes using the `org.Hs.eg.db` database.
8. Identified the top upregulated and downregulated genes.
9. Generated volcano, MA, PCA and heatmap visualisations.
10. Prepared a written interpretation of the findings.

## Key Results

DESeq2 identified "6,867 significant genes" with an adjusted p-value (padj) below 0.1.

- Upregulated genes: 2,985
- Downregulated genes: 3,882
- Low-count genes: 17,443

Some of the top upregulated genes included MAGEA3, TBX10, UGT3A1 and SOX14.
Some of the top downregulated genes with available symbols included CSN2, STATH, CSN3 and LALBA.

## Statistical Analysis

Differential expression was analysed using DESeq2. Multiple-testing correction was performed using the Benjamini-Hochberg method.
Genes with adjusted p-values below 0.1 were considered significant.

## Limitations

- The analysis is based on a public dataset.
- The study includes 22 matched patient pairs.
- Some gene IDs could not be annotated with gene symbols.
- Very large fold changes may be influenced by low expression levels.
- Other biological and technical confounding factors may remain.
- Experimental validation was not performed.

The results indicate associations in gene expression and do not establish that specific genes cause breast cancer.

## How to Run the Project

1. Install R.
2. Install the required Bioconductor and CRAN packages.
3. Download or clone this repository.
4. Open R and set the project directory.
5. Run the analysis script:

```r
source("SCRIPTS/RNAseq_Analysis.R")
```

6. Run the gene annotation script:

```r
source("SCRIPTS/Gene_Annotation.R")
```

The scripts use the project folder path defined inside them. Update that path if your folder is located somewhere else.

The input count matrix and metadata must be available in the expected `data` and `RESULTS` locations.

## Conclusion

This project demonstrates a basic RNA-seq differential gene expression workflow using a public breast cancer dataset. It identifies genes with different expression patterns between normal and tumour tissue and provides a starting point for further biological investigation.
