# Import required modules
from Bio import PDB
from Bio.PDB import PDBList
from Bio.PDB import PDBParser
from Bio.PDB import PDBIO
import subprocess

# Step 1: Define PDB ID
pdb_id = "1TUP"

# Step 2: Download the PDB structure
pdbl = PDBList()

pdbl.retrieve_pdb_file(
    pdb_id,
    pdir=".",
    file_format="pdb"
)

# Step 3: Define downloaded file
pdb_file = f"pdb{pdb_id.lower()}.ent"

# Step 4: Parse the structure
parser = PDBParser(QUIET=True)

structure = parser.get_structure(
    "protein_structure",
    pdb_file
)

# Step 5: Access first model
model = structure[0]

# Step 6: Select chain A
chain = model["A"]

# Step 7: Print residues
print(f"\nSelected Chain: {chain.id}\n")

for residue in chain:
    print(residue)

# Step 8: Save structure
io = PDBIO()

io.set_structure(structure)

output_file = "output_structure.pdb"

io.save(output_file)

print(f"\nProtein structure saved as: {output_file}")

# Step 9: Open structure directly in PyMOL
subprocess.Popen(["pymol", output_file])

print("\nOpening structure in PyMOL...")
