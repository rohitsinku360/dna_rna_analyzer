from tools_dna import fasta_validate, base_per
import matplotlib.pyplot as plt
try:
    dna ="/storage/emulated/0/Dna_analyzer_tools/Enterobacteria_phage.txt"
    with open(dna, "r") as f:
        data = f.read()
except FileNotFoundError:
    print("File not found!")
else:
    if fasta_validate(data) == True:
        seq = "".join(data.splitlines()[1:]).strip()
        header = data.splitlines()[0]
        base_percentage = base_per(seq)
        bases = base_percentage.keys()
        values = base_percentage.values()
        bars=plt.bar(bases, values,color=["red","blue","green","orange"])
        plt.bar_label(bars, fmt="%.2f%%", padding=3)
        plt.title("BASE COMPOSITION OF Enterobacteria Phage Lambda", fontsize=14)
        plt.xlabel("NITROGENOUS BASES", fontsize=14)
        plt.ylabel("PERCENTAGE (%)", fontsize=14)
        plt.tight_layout()
        plt.savefig("/storage/emulated/0/Graphs/Enterobacteria_Phage_base_graph.png",dpi=300)
        plt.show()
