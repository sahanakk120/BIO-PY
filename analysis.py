from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

# Read the FASTA file
record = SeqIO.read("data/unknown_protein.fasta", "fasta")
sequence = str(record.seq)

print("Accession ID:", record.id)
print("Sequence Length:", len(sequence))

# Protein analysis
analysis = ProteinAnalysis(sequence)

print("Molecular Weight:", analysis.molecular_weight())
print("Isoelectric Point (pI):", analysis.isoelectric_point())
print("Amino Acid Composition:")
print(analysis.amino_acids_percent)

# Sequence validation
valid_aa = set("ACDEFGHIKLMNPQRSTVWY")
if set(sequence).issubset(valid_aa):
    print("Sequence validation: PASSED")
else:
    print("Sequence validation: FAILED")
