# Import required modules from Biopython
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio import SeqIO

# Step 1: Create a DNA sequence
dna_sequence = Seq("ATGCGTACGTAGCTAGCTAG")

# Step 2: Create a SeqRecord object with annotations
record = SeqRecord(
    dna_sequence,
    id="seq1",
    name="Example_Gene",
    description="Example gene sequence",

    # Add annotations required for GenBank format
    annotations={
        "molecule_type": "DNA",   # Required field for GenBank
        "gene": "ExampleGene",
        "function": "Hypothetical protein"
    }
)

# Step 3: Specify the output GenBank file path
output_file_path = "q4_genbank.gb"

# Write the SeqRecord object into a GenBank file
with open(output_file_path, "w") as output_file:
    SeqIO.write(record, output_file, "genbank")

print("GenBank file written successfully.")

# Step 4: Read the GenBank file
with open(output_file_path, "r") as input_file:
    record_read = SeqIO.read(input_file, "genbank")

# Display the contents of the GenBank file
print("\nContents of the GenBank file:")
print(record_read)
