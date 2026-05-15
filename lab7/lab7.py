# Question:
# Using Bio.pairwise2, perform pairwise sequence alignment
# of two DNA sequences. Print the alignment result and
# the alignment score.

# Import PairwiseAligner from Biopython
from Bio.Align import PairwiseAligner

# Step 1: Define two DNA sequences
seq1 = "AGTACACTGGT"
seq2 = "AGTACGCTGGT"

# Step 2: Create a PairwiseAligner object
aligner = PairwiseAligner()

# Step 3: Perform pairwise sequence alignment
alignment = aligner.align(seq1, seq2)

# Step 4: Print the aligned sequences
print("Aligned Sequences:")
print(alignment[0])

# Step 5: Print the alignment score
print("Alignment Score:", alignment[0].score)
