# Question:
# Construct and visualize a phylogenetic tree
# using aligned DNA sequences in Biopython.

# Import required modules
from Bio import AlignIO
from Bio import Phylo
from Bio.Phylo.TreeConstruction import DistanceCalculator
from Bio.Phylo.TreeConstruction import DistanceTreeConstructor

# Step 1: Read the multiple sequence alignment file
# The alignment file should be in Clustal format
alignment = AlignIO.read("aligned_sequences.aln", "clustal")

# Step 2: Calculate the distance matrix
# Identity model calculates sequence similarity
calculator = DistanceCalculator("identity")
distance_matrix = calculator.get_distance(alignment)

# Print the distance matrix
print("Distance Matrix:")
print(distance_matrix)

# Step 3: Construct the phylogenetic tree using UPGMA
constructor = DistanceTreeConstructor()
tree = constructor.upgma(distance_matrix)

# Step 4: Display the phylogenetic tree
print("\nPhylogenetic Tree:")
Phylo.draw_ascii(tree)

# Step 5: Visualize the tree graphically
Phylo.draw(tree)
