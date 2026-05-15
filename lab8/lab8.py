# Import required modules
from Bio import AlignIO
import subprocess

# Step 1: Define DNA sequences
seq1 = """>seq1
ATGCGTACGTA
"""

seq2 = """>seq2
ATGCGTACGTCG
"""

seq3 = """>seq3
ATGCGTACGAG
"""

# Step 2: Save sequences into FASTA file
with open("input_sequences.fasta", "w") as f:
    f.write(seq1)
    f.write(seq2)
    f.write(seq3)

# Step 3: Give full path of MUSCLE executable
muscle_exe = r"C:\Program Files\MUSCLE\muscle.exe"

# Step 4: Create MUSCLE command for MUSCLE v3
muscle_command = [
    muscle_exe,
    "-in",
    "input_sequences.fasta",
    "-out",
    "aligned_sequences.fasta"
]

# Step 5: Run MUSCLE
subprocess.run(muscle_command)

# Step 6: Read aligned sequences
alignment = AlignIO.read("aligned_sequences.fasta", "fasta")

# Step 7: Print alignment
print("Aligned Sequences:")
print(alignment)
