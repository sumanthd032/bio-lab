# Import SeqIO module from Biopython
from Bio import SeqIO

# Function to read sequences from a FASTA file
def read_fasta(file_path):

    # Parse the FASTA file record by record
    for record in SeqIO.parse(file_path, "fasta"):

        # Print the sequence description/header
        print("Description:", record.description)

        # Print the biological sequence
        print("Sequence:", record.seq)

        # Print a blank line for better readability
        print()

# Specify the path of the FASTA file
fasta_file = "lab2.fasta"   

# Call the function to read and display the sequence data
read_fasta(fasta_file)
