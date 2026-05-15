# Import required modules from Biopython
from Bio import SeqIO
from Bio.SeqRecord import SeqRecord

# Function to convert FASTA file to GenBank format
def convert_fasta_to_genbank(fasta_file, genbank_file):

    # Create an empty list to store SeqRecord objects
    records = []

    # Parse the FASTA file and read sequences
    for record in SeqIO.parse(fasta_file, "fasta"):

        # Extract sequence and description from FASTA record
        sequence = record.seq
        description = record.description

        # Create SeqRecord object with annotations
        genbank_record = SeqRecord(
            sequence,
            id=record.id,
            name="Example_Gene",
            description=description,

            # Add annotations required for GenBank format
            annotations={
                "molecule_type": "DNA",   # Required for GenBank format
                "gene": "ExampleGene",
                "function": "Hypothetical protein"
            }
        )

        # Add the SeqRecord object to the list
        records.append(genbank_record)

    # Write all records to a GenBank file
    with open(genbank_file, "w") as output_handle:
        SeqIO.write(records, output_handle, "genbank")

    # Print success message
    print(f"All FASTA sequences converted to GenBank format and saved as {genbank_file}")

# Define input FASTA file path
fasta_file = "lab4.fasta"   # Replace with your FASTA file path

# Define output GenBank file path
genbank_file = "example_output.gb"

# Call the function to perform conversion
convert_fasta_to_genbank(fasta_file, genbank_file)
