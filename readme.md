# Bioinformatics Analysis of an Unknown Protein Using Biopython

## Project Objective
The objective of this project is to analyze an unknown protein sequence using
Biopython and predict its possible biological function through sequence analysis
and homology-based similarity search.

---

## Dataset Description
- Protein: Hypothetical protein
- Accession ID: WP_400441890.1
- Length: 201 amino acids
- Source: NCBI RefSeq Protein Database
- Organism: Bacteria

---

## Tools and Resources Used
- Python
- Biopython
- NCBI BLASTp
- NCBI RefSeq Database

---

## Project Workflow
1. Selection of a hypothetical protein sequence from NCBI.
2. Retrieval of the protein sequence in FASTA format.
3. Basic physicochemical analysis using Biopython.
4. Sequence validation to ensure biological correctness.
5. Homology-based similarity analysis using BLASTp.
6. Functional annotation based on BLAST results.
7. Biological interpretation and conclusion.

---

## Sequence Analysis
Biopython was used to calculate basic physicochemical properties such as sequence
length, molecular weight, isoelectric point, and amino acid composition.
The sequence was validated to ensure it contains only standard amino acid residues.

---

## BLAST Analysis
BLASTp analysis was performed against the non-redundant (nr) protein database.
The sequence showed high similarity (>90% identity) with mobilization proteins
from multiple bacterial species, with complete query coverage and extremely low
E-values.

---

## Functional Annotation
Based on BLAST homology, the protein is predicted to be a mobilization-related
protein, possibly involved in plasmid-associated DNA transfer or nucleic acid
binding processes.

---

## Conclusion
This study demonstrates how computational bioinformatics tools can be used to
analyze and functionally annotate an unknown protein sequence. The results
highlight the effectiveness of Biopython and BLAST in predicting protein
function based on sequence similarity.

---

## How to Run the Project
1. Install dependencies:
pip install -r requirements.txt

2. Run the analysis script:
python scripts/basic_analysis.py

---

## Disclaimer
The functional prediction presented in this project is based solely on
computational analysis and has not been experimentally validated.
