# Import required modules from Biopython
from Bio import Entrez
from Bio import SeqIO

# Step 1: Provide your email for NCBI Entrez access
Entrez.email = "your_email@example.com"

# Step 2: Specify the accession number
accession_number = "NM_001301717"   # Example accession number

# Step 3: Fetch sequence data from the NCBI nucleotide database
handle = Entrez.efetch(
    db="nucleotide",
    id=accession_number,
    rettype="gb",      # Retrieve data in GenBank format
    retmode="text"
)

# Step 4: Parse the GenBank record using SeqIO
seq_record = SeqIO.read(handle, "genbank")

# Close the handle
handle.close()

# Step 5: Print sequence metadata and sequence information
print("Accession Number:", seq_record.id)

print("Description:", seq_record.description)

print("Organism:", seq_record.annotations["organism"])

print("Sequence:")
print(seq_record.seq)

print("Length of Sequence:", len(seq_record.seq))

# Print sequence features
print("\nFeatures:")
for feature in seq_record.features:
    print(feature)
