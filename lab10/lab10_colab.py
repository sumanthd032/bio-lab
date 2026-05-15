# Import required modules
from Bio import PDB
from Bio.PDB import PDBList
from Bio.PDB import PDBParser
import py3Dmol

# Step 1: Define PDB ID
pdb_id = "1TUP"

# Step 2: Download PDB structure file
pdbl = PDBList()

pdbl.retrieve_pdb_file(
    pdb_id,
    pdir=".",
    file_format="pdb"
)

# Step 3: Define downloaded file name
pdb_file = f"pdb{pdb_id.lower()}.ent"

# Step 4: Parse the PDB structure
parser = PDBParser(QUIET=True)

structure = parser.get_structure(
    "protein",
    pdb_file
)

# Step 5: Access first model
model = structure[0]

# Step 6: Select chain A
chain = model["A"]

print(f"\nSelected Chain: {chain.id}")

# Step 7: Print residues
for residue in chain:
    print(residue)

# Step 8: Save structure
io = PDB.PDBIO()

io.set_structure(structure)

io.save("output.pdb")

print("\nPDB structure saved as output.pdb")

# Step 9: Visualize using py3Dmol
view = py3Dmol.view(query=f"pdb:{pdb_id}")

view.setStyle({
    "cartoon": {
        "color": "spectrum"
    }
})

view.zoomTo()

view.show()
