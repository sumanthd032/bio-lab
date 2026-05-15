# Import required modules from Biopython
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio.SeqFeature import SeqFeature, FeatureLocation

# Step 1: Create a DNA sequence
dna_sequence = Seq("ATGCGTACGTAGCTAGCTAG")

# Step 2: Create a SeqRecord object
record = SeqRecord(
    dna_sequence,
    id="seq1",
    name="Example_Gene",
    description="An example DNA sequence for gene annotation."
)

# Step 3: Add annotations to the SeqRecord object
record.annotations["gene"] = "ExampleGene"
record.annotations["function"] = "Hypothetical protein"
record.annotations["organism"] = "Synthetic organism"

# Step 4: Create a gene feature with start and end positions
gene_feature = SeqFeature(
    FeatureLocation(0, 21),   # Start position = 0, End position = 21
    type="gene",
    qualifiers={
        "gene": "ExampleGene"
    }
)

# Add the feature to the SeqRecord
record.features.append(gene_feature)

# Step 5: Modify an existing annotation
record.annotations["function"] = "Hypothetical protein with modified function"

# Step 6: Display the SeqRecord details
print("ID:", record.id)
print("Name:", record.name)
print("Description:", record.description)

# Print annotations
print("\nAnnotations:")
print(record.annotations)

# Print features
print("\nFeatures:")
print(record.features)
