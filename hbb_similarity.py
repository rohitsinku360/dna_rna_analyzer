from tools_dna import fetch_protein, similarity_per
import matplotlib.pyplot as plt

species_data = {
    "Chimpanzee": ("XM_508242.4", 171, 614),
    "Mouse": ("NM_001278161.1", 55, 498),
    "Chicken": ("NM_205489.3", 81, 524),
    "Zebrafish": ("NM_001003431.2", 146, 589),
    "Rat": ("NM_033234.1", 48, 491),
    "Dog": ("NM_001270884.1", 69, 512),
    "Rabbit": ("NM_001082260.3", 266, 709),
    "Monkey": ("NM_001164428.1", 10, 453),
    "Horse": ("NM_001164018.1", 1, 444),
    "Pig": ("NM_001144841.1", 53, 496),
}

species = []
sim_per = []

human_seq, human_protein = fetch_protein("NM_000518.5", 51, 494)

for name, (accession, start, stop) in species_data.items():
    seq, protein = fetch_protein(accession, start, stop)
    human_species = similarity_per(human_protein, protein)
    print(f"percent similarity of human and {name}: {human_species}")
    species.append(name)
    sim_per.append(human_species)

# Descending order
data = sorted(zip(sim_per, species), reverse=True)
sim_per, species = zip(*data)

# Graph
plt.figure(figsize=(12, 6))
bars = plt.bar(species, sim_per)
plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.title("HBB protein similarity with human", fontsize=14, fontweight="bold", color="blue")
plt.xlabel("Species", fontsize=14, fontweight="bold")
plt.ylabel("Percentage (%)", fontsize=14, fontweight="bold")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("HBB_similarity_graph.png", dpi=300)

input("press Enter to return back")